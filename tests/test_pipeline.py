"""브라우저 없이 어댑터, 실행기, 채점을 확인한다."""

import json
import shutil
from pathlib import Path

import pytest

from qa_pipeline import retriage, runner, stages
from qa_pipeline.adapters import triage, web_test
from qa_pipeline.contracts import ExecutionData, Issue, TestCaseData, TriageData
from qa_pipeline.report import score_bugs
from qa_pipeline.stages import Settings, StageError
from qa_pipeline.targets import TARGETS

from agent.models import Outcome as WebOutcome
from agent.models import RunResult
from agent.models import TestCase as WebTestCase
from triage.loader import load_case

EXAMPLES = Path(__file__).parent.parent / "examples"
LIBRARY = TARGETS["library"]
SRS = LIBRARY.srs


def example(name: str) -> dict:
    return json.loads((EXAMPLES / f"{name}.json").read_text(encoding="utf-8"))["data"]


@pytest.fixture
def testcases():
    return TestCaseData.model_validate(example("01_testcases"))


@pytest.fixture
def executions():
    return ExecutionData.model_validate(example("02_execution"))


@pytest.fixture
def triages():
    return TriageData.model_validate(example("03_triage"))


# 어댑터


def test_empty_precondition_is_filled_only_for_web_test_agent(testcases):
    tc = testcases.testcases[0].model_copy(update={"precondition": ""})
    assert WebTestCase.from_dict(web_test.to_web_testcase(tc)).precondition == "없음"
    assert tc.precondition == ""


@pytest.mark.parametrize(
    "outcome, detail, expected",
    [
        (WebOutcome.PASS, "", ("pass", None)),
        (WebOutcome.FAIL, "Locator expected ...", ("fail", "AssertionError")),
        (WebOutcome.EXECUTION_ERROR, "TimeoutError: Locator.click", ("error", "TimeoutError")),
        (WebOutcome.EXECUTION_ERROR, "60초 안에 끝나지 않아 중단했습니다.", ("error", None)),
        (WebOutcome.GENERATION_FAILED, "코드가 없습니다.", ("not_generated", None)),
    ],
)
def test_every_web_outcome_is_converted(outcome, detail, expected):
    run = web_test.to_run(RunResult(outcome, detail))
    assert (run.outcome.value, run.error_type) == expected


def test_triage_agent_reads_the_case_we_write(tmp_path, testcases, executions):
    [(tc_id, app, run)] = triage.failures(executions.executions)
    run = run.model_copy(update={"log": run.log + "\x1b[31m<빨강>"})  # XML에 못 넣는 제어 문자
    [tc] = [tc for tc in testcases.testcases if tc.tc_id == tc_id]
    spec = triage.spec(tc, testcases.requirements)
    triage.write_case(tmp_path / tc_id, tc_id, run, spec, "page.click()")
    case = load_case(tmp_path / tc_id)
    assert (tc_id, app) == ("TC-FR-02-02", "buggy")
    assert case.console == run.log
    assert case.failures[0].type == "AssertionError"
    assert "별을 세는 밤" in case.failures[0].message


# 채점


def scored(executions, triages) -> list[str]:
    execution = type("R", (), {"data": executions})
    triage_result = type("R", (), {"data": triages})
    return [bug.bug_id for bug in score_bugs(execution, triage_result, LIBRARY.bug_list()) if bug.detected]


def test_bug_counts_when_failure_is_triaged_as_defect(executions, triages):
    assert scored(executions, triages) == ["BUG-02"]


def test_bug_does_not_count_when_triage_says_otherwise(executions, triages):
    triages.triages[0].label = "environment"
    assert scored(executions, triages) == []


def test_failure_without_a_matching_bug_does_not_count(executions, triages):
    executions.executions[1].caused_by = []
    assert scored(executions, triages) == []


# 실행기


@pytest.fixture
def fake_stages(monkeypatch, testcases, executions, triages):
    def use(**replaced):
        steps = {
            "generate_testcases": lambda *_: (testcases, [], False),
            "execute_testcases": lambda *_: (executions, [], False),
            "triage_failures": lambda *_: (triages, [], False),
        }
        for name, step in (steps | replaced).items():
            monkeypatch.setattr(stages, name, step)

    return use


def run(tmp_path):
    folder, report = runner.run(SRS, tmp_path, Settings(), log=lambda _: None)
    names = ["01_testcases", "02_execution", "03_triage"]
    files = [json.loads((folder / f"{n}.json").read_text(encoding="utf-8")) for n in names]
    return files, report, (folder / "report.md").read_text(encoding="utf-8")


def test_full_run(tmp_path, fake_stages):
    fake_stages()
    files, report, markdown = run(tmp_path)
    assert [f["status"] for f in files] == ["ok", "ok", "ok"]
    assert report.status == "ok"
    assert "| 심은 버그 중 잡은 수 | 1/5 |" in markdown
    assert "Mock 모드 결과" in markdown


@pytest.mark.parametrize(
    "broken, expected",
    [
        ("generate_testcases", ["failed", "skipped", "skipped"]),
        ("execute_testcases", ["ok", "failed", "skipped"]),
        ("triage_failures", ["ok", "ok", "failed"]),
    ],
)
@pytest.mark.parametrize("error", [StageError("고장", [Issue(kind="x", message="m")]), OSError("고장")])
def test_stopped_stage_skips_the_rest(tmp_path, fake_stages, broken, expected, error):
    def fail(*_):
        raise error

    fake_stages(**{broken: fail})
    files, report, markdown = run(tmp_path)
    assert [f["status"] for f in files] == expected
    assert all(f["data"] is None for f in files if f["status"] != "ok")
    assert report.stopped_at.value == files[expected.index("failed")]["stage"]
    assert report.bugs is None
    assert "측정하지 못함" in markdown and "고장" in markdown


def test_partial_stage_continues(tmp_path, fake_stages, executions):
    fake_stages(execute_testcases=lambda *_: (executions, [Issue(target="TC-1", kind="x", message="m")], True))
    files, report, markdown = run(tmp_path)
    assert [f["status"] for f in files] == ["ok", "partial", "ok"]
    assert report.status == "partial"
    assert "확인이 필요한 일" in markdown


def test_no_verdict_at_all_stops_the_execution_stage(tmp_path, monkeypatch, testcases):
    """브라우저가 없으면 3호는 멈추지 않고 전부 실행 오류로 돌려준다."""

    class Graph:
        def invoke(self, state):
            broken = {n: RunResult(WebOutcome.EXECUTION_ERROR, "브라우저 없음") for n in ("normal", "buggy")}
            return {"result": type("R", (), {"code": "x", "attempts": 1, "runs": broken})}

    monkeypatch.setattr(stages, "build_web_graph", lambda *_, **__: Graph())
    with pytest.raises(StageError, match="브라우저 없음"):
        stages.execute_testcases(tmp_path, testcases, Settings())


def test_real_first_stage_output_fits_the_contract(tmp_path):
    (tmp_path / "input").mkdir()
    shutil.copyfile(SRS, tmp_path / "input" / "srs.md")
    data, issues, partial = stages.generate_testcases(tmp_path, "input/srs.md", Settings())
    assert (len(data.requirements), len(data.testcases), issues, partial) == (7, 17, [], False)


def test_commit_is_read_without_git(tmp_path):
    submodule, git_dir = tmp_path / "external" / "tool", tmp_path / "modules" / "tool"
    submodule.mkdir(parents=True)
    git_dir.mkdir(parents=True)
    assert runner._commit(submodule) == "unknown"
    (submodule / ".git").write_text("gitdir: ../../modules/tool\n", encoding="utf-8")
    (git_dir / "HEAD").write_text("a" * 40 + "\n", encoding="utf-8")
    assert runner._commit(submodule) == "a" * 40
    (git_dir / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
    assert runner._commit(submodule) == "unknown"


# Ollama 모드에서 3호로 넘기는 내용


def test_code_prompt_has_only_the_requirements_the_testcase_is_based_on(testcases, monkeypatch):
    prompts = []

    def chat(self, prompt):
        prompts.append(prompt)
        return "```python\npass\n```"

    monkeypatch.setattr(stages.OllamaGenerator, "_chat", chat)
    tc = testcases.testcases[0]
    used = [r.description for r in testcases.requirements if r.id in tc.req_ids]
    unused = [r.description for r in testcases.requirements if r.id not in tc.req_ids]
    generator = stages.RequirementAwareGenerator(testcases, Settings("ollama", "m"))
    generator.generate(WebTestCase.from_dict(web_test.to_web_testcase(tc)), "", [])

    assert used and all(text in prompts[0] for text in used)
    assert not any(text in prompts[0] for text in unused)
    assert "[화면 안내]" in prompts[0]


def test_requirement_guide_is_empty_without_a_matching_requirement(testcases):
    assert web_test.requirement_guide(testcases.testcases[0], []) == ""


# 다시 분류


def test_retriage_scores_only_failures_with_a_known_answer(tmp_path, monkeypatch, testcases, executions, triages, capsys):
    source = tmp_path / "old" / "run_1"
    (source / "02_generated").mkdir(parents=True)
    for name in ("01_testcases", "02_execution"):
        shutil.copyfile(EXAMPLES / f"{name}.json", source / f"{name}.json")
    seen = []
    monkeypatch.setattr(stages, "triage_failures", lambda *args: (seen.append(args), (triages, [], False))[1])
    assert retriage.main([str(tmp_path / "old"), "--output", str(tmp_path / "new")]) == 0
    printed = capsys.readouterr().out
    assert "진짜 버그를 드러낸 FAIL 1건: 결함 1" in printed
    assert "결함으로 남은 버그: 1/1" in printed
    assert seen[0][1:3] == (testcases, executions)


def test_retriage_counts_a_filtered_bug_as_lost(executions, triages):
    triages.triages[0].label = "test_defect"
    assert retriage.score(executions, triages)["bug"] == {"test_defect": 1}
    assert retriage.bugs_kept(executions, triages) == (set(), {"BUG-02"})
