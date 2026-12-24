"""1호 srs-qa-agent 결과 -> 01_testcases.json"""

from __future__ import annotations

from ..contracts import Issue, Requirement, TestCase, TestCaseData


def to_testcase_data(state: dict, srs_file: str) -> TestCaseData:
    return TestCaseData(
        srs_file=srs_file,
        requirements=[
            Requirement(
                id=req.id,
                title=req.title,
                description=req.description,
                type=req.type.value,
                priority=req.priority.value,
                testable=req.testable,
            )
            for req in state["requirements"]
        ],
        testcases=[
            TestCase(
                tc_id=tc.tc_id,
                req_ids=tc.req_ids,
                title=tc.title,
                precondition=tc.preconditions,
                steps=tc.steps,
                expected=tc.expected_result,
                priority=tc.priority.value,
                test_type=tc.test_type.value,
            )
            for tc in state["test_cases"]
        ],
    )


def to_issues(state: dict) -> list[Issue]:
    return [
        Issue(target=issue.target, kind=f"{issue.stage}/{issue.kind}", message=issue.message)
        for issue in state["issues"]
    ]
