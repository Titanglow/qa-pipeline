"""세 단계를 차례로 실행하고 결과 폴더를 남긴다."""

from __future__ import annotations

import re
import shutil
import time
from datetime import datetime
from pathlib import Path

from . import external, report, stages
from .contracts import (
    ExecutionResult,
    GenerationResult,
    PipelineReport,
    Stage,
    StageResult,
    Status,
    Tool,
    TriageResult,
)
from .stages import Settings, StageError

RESULT_FILES = {
    Stage.TC_GENERATION: ("01_testcases.json", GenerationResult, "srs-qa-agent"),
    Stage.TEST_EXECUTION: ("02_execution.json", ExecutionResult, "web-test-agent"),
    Stage.FAILURE_TRIAGE: ("03_triage.json", TriageResult, "test-failure-triage"),
}


def run(srs: Path, output: Path, settings: Settings, log=print) -> tuple[Path, PipelineReport]:
    started = time.monotonic()
    run_id = datetime.now().strftime("run_%Y%m%d_%H%M%S")
    folder = output / run_id
    (folder / "input").mkdir(parents=True)
    srs_file = f"input/srs{srs.suffix}"
    shutil.copyfile(srs, folder / srs_file)

    steps = {
        Stage.TC_GENERATION: lambda _: stages.generate_testcases(folder, srs_file, settings),
        Stage.TEST_EXECUTION: lambda data: stages.execute_testcases(folder, data, settings),
        # 2호는 테스트가 틀렸는지도 보므로 1호의 TC와 요구사항이 함께 필요하다.
        Stage.FAILURE_TRIAGE: lambda data: stages.triage_failures(folder, results[0].data, data, settings),
    }
    results: list[StageResult] = []
    data, stopped_at = None, None
    for stage, step in steps.items():
        file_name, model, repo = RESULT_FILES[stage]
        base = {"run_id": run_id, "stage": stage, "tool": _tool(repo, settings)}
        if stopped_at:
            result = model(**base, status=Status.SKIPPED, skipped_because=stopped_at)
        else:
            log(f"[{stage.value}] 실행 중...")
            result = _run_stage(model, base, step, data)
            data = result.data
            if result.status is Status.FAILED:
                stopped_at = stage
        log(f"[{stage.value}] {result.status.value} ({result.elapsed_sec}초) {result.error or ''}")
        (folder / file_name).write_text(result.model_dump_json(indent=2) + "\n", encoding="utf-8")
        results.append(result)

    summary = report.summarize(run_id, settings.app, results, time.monotonic() - started)
    (folder / "report.json").write_text(summary.model_dump_json(indent=2) + "\n", encoding="utf-8")
    (folder / "report.md").write_text(report.render(summary, results), encoding="utf-8")
    return folder, summary


def _run_stage(model, base: dict, step, data) -> StageResult:
    base = base | {"started_at": datetime.now().astimezone()}
    started = time.monotonic()
    try:
        data, issues, partial = step(data)
        outcome = {"status": Status.PARTIAL if partial else Status.OK, "data": data, "issues": issues}
    except StageError as error:
        outcome = {"status": Status.FAILED, "error": str(error), "issues": error.issues}
    except Exception as error:  # 도구 안에서 난 예상 밖 오류도 멈춘 위치를 리포트에 남긴다.
        outcome = {"status": Status.FAILED, "error": f"{type(error).__name__}: {error}"}
    return model(**base, elapsed_sec=round(time.monotonic() - started, 1), **outcome)


def _tool(repo: str, settings: Settings) -> Tool:
    commit = _commit(external.ROOT / "external" / repo)
    return Tool(repo=f"Titanglow/{repo}", commit=commit, mode=settings.mode, model=settings.model)


def _commit(submodule: Path) -> str:
    """Docker 이미지에는 git이 없어서 서브모듈의 HEAD 파일을 직접 읽는다."""
    try:
        git_dir = (submodule / ".git").read_text(encoding="utf-8").removeprefix("gitdir:").strip()
        head = (submodule / git_dir / "HEAD").read_text(encoding="utf-8").strip()
    except OSError:
        return "unknown"
    # 서브모듈에서 브랜치를 직접 체크아웃했으면 커밋 번호 대신 "ref: ..."가 들어 있다.
    return head if re.fullmatch(r"[0-9a-f]{40}", head) else "unknown"
