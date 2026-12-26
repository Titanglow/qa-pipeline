"""1·3·2호를 불러 각 단계를 실행한다.

각 함수는 (data, issues, 일부 실패 여부)를 돌려준다. 쓸 결과가 하나도 없으면 StageError를 낸다.
"""

from __future__ import annotations

import logging
import os
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from . import external, mocks
from .adapters import srs_qa, triage, web_test
from .contracts import (
    Execution,
    ExecutionData,
    Issue,
    Outcome,
    TestCase,
    TestCaseData,
    TriageData,
)
from .targets import TARGETS, Target

external.enable()

from agent.generators import OllamaGenerator  # noqa: E402
from agent.graph import build_graph as build_web_graph  # noqa: E402
from srs_qa_agent.config import AppConfig  # noqa: E402
from srs_qa_agent.graph import run_pipeline as run_srs_qa  # noqa: E402
from srs_qa_agent.llm import create_llm  # noqa: E402
from triage.llm_classifier import LLMConfig as TriageConfig  # noqa: E402
from triage.llm_classifier import model_capabilities  # noqa: E402
from triage.pipeline import build_graph as build_triage_graph  # noqa: E402
from triage.pipeline import run_case  # noqa: E402

log = logging.getLogger(__name__)

NORMAL, BUGGY = "normal", "buggy"
WORKERS = min(4, os.cpu_count() or 1)
LLM_TIMEOUT_S = 300  # 1호 기본값 120초는 로컬 모델이 바쁠 때 모자랐다. 3호 기본값에 맞춘다.


class StageError(Exception):
    """단계가 쓸 결과를 하나도 내지 못했다."""

    def __init__(self, message: str, issues: list[Issue] = ()):
        super().__init__(message)
        self.issues = list(issues)


@dataclass(frozen=True)
class Settings:
    mode: str = "mock"
    model: str | None = None
    ollama_url: str = "http://localhost:11434"
    app: str = "library"

    @property
    def mock(self) -> bool:
        return self.mode == "mock"

    @property
    def target(self) -> Target:
        return TARGETS[self.app]


def generate_testcases(folder: Path, srs_file: str, settings: Settings):
    config = AppConfig()
    if not settings.mock:
        config.llm.provider = "ollama"
        config.llm.model = settings.model
        config.llm.base_url = settings.ollama_url
        config.llm.timeout_s = LLM_TIMEOUT_S
    llm = mocks.srs_llm(settings.target.mock_dir) if settings.mock else create_llm(config.llm)
    try:
        state = run_srs_qa(config, llm, folder / srs_file)
    finally:
        if hasattr(llm, "close"):
            llm.close()

    issues = srs_qa.to_issues(state)
    if state["status"] == "failed" or not state["test_cases"]:
        reason = issues[0].message if issues else "원인 기록 없음"
        raise StageError(f"TC를 하나도 만들지 못했습니다: {reason}", issues)
    return srs_qa.to_testcase_data(state, srs_file), issues, state["status"] == "partial"


class RequirementAwareGenerator:
    """3호의 Ollama 생성기에 TC마다 근거 요구사항을 화면 안내와 함께 넘긴다."""

    def __init__(self, testcases: TestCaseData, settings: Settings):
        self.name = f"ollama:{settings.model}"
        page_guide = settings.target.page_guide.read_text(encoding="utf-8").strip()
        self._generators = {
            tc.tc_id: OllamaGenerator(
                settings.model,
                settings.ollama_url,
                f"{page_guide}\n\n{web_test.requirement_guide(tc, testcases.requirements)}",
                timeout=LLM_TIMEOUT_S,
            )
            for tc in testcases.testcases
        }

    def generate(self, tc, previous_code: str, problems: list[str]) -> str:
        return self._generators[tc.id].generate(tc, previous_code, problems)

    def explain(self, tc, code: str, result) -> str:
        return ""  # 실패 원인은 2호가 분류한다. 쓰지 않을 설명에 LLM을 부르지 않는다.


def execute_testcases(folder: Path, testcases: TestCaseData, settings: Settings):
    target = settings.target
    if settings.mock:
        generator = mocks.PlaywrightGenerator(target.mock_dir)
    else:
        generator = RequirementAwareGenerator(testcases, settings)
    graph = build_web_graph(
        generator,
        {NORMAL: frozenset(), BUGGY: target.bugs},
        target.execute,
        page_guide=target.page_guide.read_text(encoding="utf-8"),
    )
    (folder / "02_generated").mkdir()

    def execute(tc: TestCase) -> Execution:
        result = graph.invoke({"raw": web_test.to_web_testcase(tc)})["result"]
        code_file = None
        if result.code:
            code_file = f"02_generated/{tc.tc_id}.py"
            (folder / code_file).write_text(result.code, encoding="utf-8")
        runs = {name: web_test.to_run(run) for name, run in result.runs.items()}
        caused_by = []
        if runs[NORMAL].outcome is Outcome.PASS and runs[BUGGY].outcome is Outcome.FAIL:
            caused_by = [
                bug.value
                for bug in sorted(target.bugs)
                if web_test.to_run(target.execute(result.code, [bug])).outcome is Outcome.FAIL
            ]
        log.info("%s 정상 앱 %s, 버그 앱 %s", tc.tc_id, runs[NORMAL].outcome.value, runs[BUGGY].outcome.value)
        return Execution(
            tc_id=tc.tc_id,
            code_file=code_file,
            attempts=result.attempts,
            normal=runs[NORMAL],
            buggy=runs[BUGGY],
            caused_by=caused_by,
        )

    with ThreadPoolExecutor(WORKERS if settings.mock else 1) as pool:
        executions = list(pool.map(execute, testcases.testcases))

    issues = [
        Issue(target=tc.tc_id, kind="precondition_filled", message="사전조건이 비어 '없음'으로 넘겼습니다")
        for tc in testcases.testcases
        if not tc.precondition
    ]
    unjudged = [
        Issue(target=e.tc_id, kind=f"{app}/{run.outcome.value}", message=run.log)
        for e in executions
        for app, run in ((NORMAL, e.normal), (BUGGY, e.buggy))
        if run.outcome in (Outcome.ERROR, Outcome.NOT_GENERATED)
    ]
    issues += unjudged
    if len(unjudged) == 2 * len(executions):
        raise StageError(f"PASS·FAIL이 나온 TC가 하나도 없습니다: {unjudged[0].message}", issues)
    return ExecutionData(executions=executions), issues, bool(unjudged)


def triage_failures(
    folder: Path, testcases: TestCaseData, executions: ExecutionData, settings: Settings
):
    """folder에는 executions의 code_file이 있어야 한다."""
    config = TriageConfig.load(
        mode=settings.mode, model=settings.model, base_url=settings.ollama_url
    )
    if not settings.mock:
        config.supports_thinking = "thinking" in model_capabilities(config)
    # 2호의 LLM Mock은 무엇이든 결함이라고 답한다. Mock 모드에서는 규칙으로 실제 로그를 판정한다.
    classifier = "rule" if settings.mock else "llm"
    graph = build_triage_graph(config)

    specs = {tc.tc_id: triage.spec(tc, testcases.requirements) for tc in testcases.testcases}
    code_files = {e.tc_id: e.code_file for e in executions.executions}
    triages = []
    for tc_id, app, run in triage.failures(executions.executions):
        case = folder / "03_cases" / app / tc_id
        code = (folder / code_files[tc_id]).read_text(encoding="utf-8")
        triage.write_case(case, tc_id, run, specs[tc_id], code)
        result = run_case(graph, case, classifier)
        triages.append(triage.to_triage(result, tc_id, app, classifier, settings.mock))
        log.info("%s %s", tc_id, triages[-1].label)

    issues = [
        Issue(target=t.tc_id, kind=f"{t.app}/llm_error", message=t.reason)
        for t in triages
        if t.label == "llm_error"
    ]
    if issues and len(issues) == len(triages):
        raise StageError(f"실패 로그를 하나도 분류하지 못했습니다: {issues[0].message}", issues)
    return TriageData(triages=triages), issues, bool(issues)
