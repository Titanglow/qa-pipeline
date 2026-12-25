"""02_execution.json -> 2호 test-failure-triage 입력, 2호 결과 -> 03_triage.json"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from ..contracts import DefectReport, Execution, Outcome, Requirement, Run, TestCase, Triage

_NOT_XML = re.compile(r"[^\t\n\r\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]")


def failures(executions: list[Execution]) -> list[tuple[str, str, Run]]:
    """분류할 실행. (TC ID, 앱, 실행 결과)"""
    return [
        (execution.tc_id, app, run)
        for execution in executions
        for app, run in (("normal", execution.normal), ("buggy", execution.buggy))
        if run.outcome in (Outcome.FAIL, Outcome.ERROR)
    ]


def spec(tc: TestCase, requirements: list[Requirement]) -> str:
    """2호가 테스트가 틀렸는지 판단할 기준. 다른 요구사항 때문에 거부된 것일 수도 있어 전부 넘긴다.

    정상 앱에서도 실패했는지는 채점용 정답이므로 넣지 않는다.
    """
    steps = "\n".join(f"{i}. {step}" for i, step in enumerate(tc.steps, 1))
    own = "\n".join(f"- {r.id}: {r.description}" for r in requirements if r.id in tc.req_ids)
    others = "\n".join(f"- {r.id}: {r.description}" for r in requirements if r.id not in tc.req_ids)
    return (
        f"[테스트케이스 {tc.tc_id}] {tc.title}\n사전조건: {tc.precondition or '없음'}\n"
        f"{steps}\n기대결과: {tc.expected}\n\n"
        f"[확인하려는 요구사항]\n{own}\n\n[다른 요구사항]\n{others}\n"
    )


def write_case(folder: Path, tc_id: str, run: Run, spec: str, code: str) -> None:
    """2호가 읽는 케이스 폴더. system.log는 3호가 남기지 않으므로 만들지 않는다."""
    folder.mkdir(parents=True)
    (folder / "console.log").write_text(run.log, encoding="utf-8")
    (folder / "spec.txt").write_text(spec, encoding="utf-8")
    (folder / "test_source.txt").write_text(code, encoding="utf-8")

    suite = ET.Element("testsuite", name="web-test-agent", tests="1")
    case = ET.SubElement(suite, "testcase", classname="playwright", name=tc_id)
    tag = "failure" if run.outcome is Outcome.FAIL else "error"
    ET.SubElement(case, tag, type=run.error_type or "", message=_NOT_XML.sub("", run.log))
    ET.ElementTree(suite).write(folder / "junit.xml", encoding="utf-8", xml_declaration=True)


def to_triage(result: dict, tc_id: str, app: str, classifier: str, mock: bool) -> Triage:
    prediction = result["prediction"]
    report = result["report"]
    if mock or not report or report["error"]:
        report = None  # Mock 리포트는 내용이 의미 없다.
    return Triage(
        tc_id=tc_id,
        app=app,
        label=prediction["label"],
        classifier=classifier,
        reason=prediction.get("error") or prediction["reason"],
        evidence=prediction["evidence"],
        defect_report=report
        and DefectReport(
            title=report["title"],
            cause_summary=report["cause_summary"],
            suspected_location=report["suspected_location"],
        ),
    )
