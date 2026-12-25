"""단계 결과를 모아 통합 리포트를 만든다."""

from __future__ import annotations

from .contracts import (
    BugResult,
    ExecutionResult,
    Outcome,
    PipelineReport,
    StageResult,
    StageSummary,
    Status,
    TriageResult,
)
from .targets import TARGETS

STAGE_NAMES = {
    "tc_generation": "TC 생성 (1호)",
    "test_execution": "Playwright 실행 (3호)",
    "failure_triage": "실패 분류 (2호)",
}
STATUS_NAMES = {"ok": "성공", "partial": "일부 실패", "failed": "실패", "skipped": "건너뜀"}
LABEL_NAMES = {
    "product_defect": "결함",
    "test_defect": "테스트 코드 문제",
    "environment": "환경 문제",
    "flaky": "플래키",
    "unknown": "알 수 없음",
    "llm_error": "분류 실패",
}
APP_NAMES = {"normal": "정상 앱", "buggy": "버그 앱"}
MOCK_NOTICE = (
    "> **Mock 모드 결과입니다.** TC와 Playwright 코드는 사람이 미리 써 둔 것이라 LLM 성능이 아닙니다. "
    "테스트 실행과 실패 분류는 실제로 돌린 결과입니다."
)


def score_bugs(execution: ExecutionResult, triage: TriageResult, bug_list: list[dict]) -> list[BugResult]:
    """정상 앱 pass, 버그 앱 fail, 결함으로 분류됨을 모두 만족한 TC만 버그를 잡은 것으로 센다."""
    defects = {
        t.tc_id for t in triage.data.triages if t.app == "buggy" and t.label == "product_defect"
    }
    # caused_by는 정상 앱 pass, 버그 앱 fail인 TC에만 들어 있다.
    caught = [e for e in execution.data.executions if e.tc_id in defects]
    results = []
    for bug in bug_list:
        tc_ids = [e.tc_id for e in caught if bug["bug_id"] in e.caused_by]
        results.append(
            BugResult(
                bug_id=bug["bug_id"],
                description=bug["description"],
                detected=bool(tc_ids),
                detected_by=tc_ids,
            )
        )
    return results


def summarize(run_id: str, app: str, results: list[StageResult], elapsed_sec: float) -> PipelineReport:
    stopped_at = next((r.stage for r in results if r.status is Status.FAILED), None)
    if stopped_at:
        status = "failed"
    else:
        status = "partial" if any(r.status is Status.PARTIAL for r in results) else "ok"
    return PipelineReport(
        run_id=run_id,
        app=app,
        status=status,
        stopped_at=stopped_at,
        elapsed_sec=round(elapsed_sec, 1),
        stages=[
            StageSummary(
                stage=r.stage,
                status=r.status,
                elapsed_sec=r.elapsed_sec,
                mode=r.tool.mode,
                message=r.error or (f"{r.skipped_because.value} 단계가 멈춤" if r.skipped_because else ""),
            )
            for r in results
        ],
        bugs=None if stopped_at else score_bugs(results[1], results[2], TARGETS[app].bug_list()),
    )


def _cell(text: str) -> str:
    """표 한 칸에 들어갈 첫 줄."""
    line = (text.strip().splitlines() or [""])[0]
    return (line[:117] + "..." if len(line) > 120 else line).replace("|", "\\|")


def render(report: PipelineReport, results: list[StageResult]) -> str:
    generation, execution, triage = results
    lines = [f"# QA 파이프라인 리포트 {report.run_id}", ""]
    if generation.tool.mode == "mock":
        lines += [MOCK_NOTICE, ""]
    lines += ["## 요약", "", "| 항목 | 값 |", "|---|---|", f"| 결과 | {STATUS_NAMES[report.status]} |"]
    lines.append(f"| 모드 | {generation.tool.model or 'mock'} |")
    lines.append(f"| 테스트 대상 | {TARGETS[report.app].title} 앱 |")
    if report.stopped_at:
        lines.append(f"| 멈춘 단계 | {STAGE_NAMES[report.stopped_at.value]} |")
    lines.append(f"| 전체 소요 시간 | {report.elapsed_sec}초 |")
    if report.bugs is None:
        lines.append("| 심은 버그 중 잡은 수 | 측정하지 못함 (끝까지 돌지 못함) |")
    else:
        found = sum(bug.detected for bug in report.bugs)
        lines.append(f"| 심은 버그 중 잡은 수 | {found}/{len(report.bugs)} |")

    lines += ["", "## 단계", "", "| 단계 | 상태 | 시간 | 내용 |", "|---|---|---|---|"]
    for stage, result in zip(report.stages, results):
        seconds = "-" if stage.status is Status.SKIPPED else f"{stage.elapsed_sec}초"
        lines.append(
            f"| {STAGE_NAMES[stage.stage.value]} | {STATUS_NAMES[stage.status.value]} "
            f"| {seconds} | {_cell(stage.message or _count(result))} |"
        )

    for result in results:
        if result.error:
            lines += ["", "### 멈춘 이유", "", "````text", result.error.strip(), "````"]

    if report.bugs is not None:
        lines += ["", "## 심은 버그", "", "| 버그 | 내용 | 결과 | 잡은 TC |", "|---|---|---|---|"]
        for bug in report.bugs:
            lines.append(
                f"| {bug.bug_id} | {_cell(bug.description)} | {'잡음' if bug.detected else '놓침'} "
                f"| {', '.join(bug.detected_by) or '-'} |"
            )

    if triage.data and triage.data.triages:
        titles = {tc.tc_id: tc.title for tc in generation.data.testcases}
        runs = {
            (e.tc_id, app): run
            for e in execution.data.executions
            for app, run in (("normal", e.normal), ("buggy", e.buggy))
        }
        lines += ["", "## 실패한 테스트", ""]
        lines += ["| TC | 제목 | 앱 | 실행 결과 | 분류 | 로그 첫 줄 |", "|---|---|---|---|---|---|"]
        for t in triage.data.triages:
            run = runs[t.tc_id, t.app]
            outcome = "FAIL" if run.outcome is Outcome.FAIL else "실행 오류"
            lines.append(
                f"| {t.tc_id} | {_cell(titles[t.tc_id])} | {APP_NAMES[t.app]} | {outcome} "
                f"| {LABEL_NAMES[t.label]} | {_cell(run.log)} |"
            )
        for t in triage.data.triages:
            if t.defect_report:
                d = t.defect_report
                lines += ["", f"### {t.tc_id} 결함 리포트 초안 (LLM, 참고용): {_cell(d.title)}", ""]
                lines += [d.cause_summary, "", f"의심 위치: {_cell(d.suspected_location)}"]

    issues: dict[tuple, list[str]] = {}  # 같은 내용은 한 줄로 묶는다.
    for r in results:
        for issue in r.issues:
            issues.setdefault((r.stage, issue.kind, _cell(issue.message)), []).append(issue.target)
    if issues:
        lines += ["", "## 확인이 필요한 일", "", "| 단계 | 대상 | 종류 | 내용 |", "|---|---|---|---|"]
        for (stage, kind, message), targets in issues.items():
            more = f" 외 {len(targets) - 1}개" if len(targets) > 1 else ""
            lines.append(f"| {STAGE_NAMES[stage.value]} | {_cell(targets[0])}{more} | {kind} | {message} |")
    return "\n".join(lines) + "\n"


def _count(result: StageResult) -> str:
    data = result.data
    if result.stage.value == "tc_generation":
        return f"요구사항 {len(data.requirements)}개, TC {len(data.testcases)}개"
    if result.stage.value == "test_execution":
        normal = sum(e.normal.outcome is Outcome.PASS for e in data.executions)
        failed = sum(e.buggy.outcome is Outcome.FAIL for e in data.executions)
        return f"정상 앱 PASS {normal}/{len(data.executions)}, 버그 앱 FAIL {failed}/{len(data.executions)}"
    defects = sum(t.label == "product_defect" for t in data.triages)
    return f"실패 {len(data.triages)}건 중 결함 {defects}건"
