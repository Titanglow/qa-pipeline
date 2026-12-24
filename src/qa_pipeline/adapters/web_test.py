"""01_testcases.json -> 3호 web-test-agent 입력, 3호 결과 -> 02_execution.json"""

from __future__ import annotations

import re

from ..contracts import Outcome, Requirement, Run, TestCase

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


def requirement_guide(tc: TestCase, requirements: list[Requirement]) -> str:
    """TC의 근거 요구사항. TC에는 계정이나 도서 이름이 빠질 수 있고, 그러면 LLM이 지어낸다."""
    listed = "\n".join(f"- {r.id}: {r.description}" for r in requirements if r.id in tc.req_ids)
    if not listed:
        return ""
    return (
        f"[이 테스트케이스의 근거 요구사항]\n{listed}\n"
        "- 테스트케이스에 계정, 비밀번호, 데이터 이름이 없으면 지어내지 않고 여기 적힌 값을 쓴다. "
        "무엇을 확인할지는 테스트케이스의 기대결과만 따른다."
    )


def to_run(result) -> Run:
    outcome = OUTCOMES[result.outcome.value]
    error_type = None
    if outcome is Outcome.FAIL:
        error_type = "AssertionError"  # 3호는 AssertionError만 FAIL로 정한다.
    elif outcome is Outcome.ERROR:
        match = re.match(r"(\w*(?:Error|Exception)): ", result.detail)
        error_type = match.group(1) if match else None
    return Run(outcome=outcome, error_type=error_type, log=result.detail)
