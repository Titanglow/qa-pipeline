"""02_execution.json -> 2호 test-failure-triage 입력, 2호 결과 -> 03_triage.json"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from ..contracts import DefectReport, Execution, Outcome, Run, Triage

_NOT_XML = re.compile(r"[^\t\n\r\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]")


def failures(executions: list[Execution]) -> list[tuple[str, str, Run]]:
    """분류할 실행. (TC ID, 앱, 실행 결과)"""
    return [
        (execution.tc_id, app, run)
        for execution in executions
        for app, run in (("normal", execution.normal), ("buggy", execution.buggy))
        if run.outcome in (Outcome.FAIL, Outcome.ERROR)
    ]


def write_case(folder: Path, tc_id: str, run: Run) -> None:
    """2호가 읽는 케이스 폴더. system.log는 3호가 남기지 않으므로 만들지 않는다."""
    folder.mkdir(parents=True)
    (folder / "console.log").write_text(run.log, encoding="utf-8")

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
