"""01_testcases.json -> 3호 web-test-agent 입력, 3호 결과 -> 02_execution.json"""

from __future__ import annotations

import re

from ..contracts import Outcome, Run, TestCase

NO_PRECONDITION = "없음"
OUTCOMES = {
    "PASS": Outcome.PASS,
    "FAIL": Outcome.FAIL,
    "실행 오류": Outcome.ERROR,
    "생성 실패": Outcome.NOT_GENERATED,
}


def to_web_testcase(tc: TestCase) -> dict:
    return {
        "id": tc.tc_id,
        "title": tc.title,
        "precondition": tc.precondition or NO_PRECONDITION,  # 3호는 빈 값을 거부한다.
        "steps": tc.steps,
        "expected": tc.expected,
    }


def to_run(result) -> Run:
    outcome = OUTCOMES[result.outcome.value]
    error_type = None
    if outcome is Outcome.FAIL:
        error_type = "AssertionError"  # 3호는 AssertionError만 FAIL로 정한다.
    elif outcome is Outcome.ERROR:
        match = re.match(r"(\w*(?:Error|Exception)): ", result.detail)
        error_type = match.group(1) if match else None
    return Run(outcome=outcome, error_type=error_type, log=result.detail)
