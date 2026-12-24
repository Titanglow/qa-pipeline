import json

import pytest

from qa_pipeline.external import ROOT
from qa_pipeline.mocks import MOCK_DIR, PlaywrightGenerator, srs_llm

from agent.checker import check_code
from agent.generators import GenerationError
from agent.models import TestCase as WebTestCase
from library_app import ALL_BUGS
from srs_qa_agent.config import AppConfig
from srs_qa_agent.graph import run_pipeline

SRS = ROOT / "srs" / "library_app_srs.md"


@pytest.fixture(scope="module")
def generated():
    return run_pipeline(AppConfig(), srs_llm(), SRS)


def to_web(tc) -> WebTestCase:
    return WebTestCase(tc.tc_id, tc.title, tc.preconditions, tuple(tc.steps), tc.expected_result)


def test_srs_passes_every_check_of_srs_qa_agent(generated):
    assert generated["status"] == "ok"
    assert generated["issues"] == []
    assert generated["regen_round"] == 0


def test_every_testcase_has_code_that_web_test_agent_accepts(generated):
    testcases = [to_web(tc) for tc in generated["test_cases"]]
    files = {path.stem for path in (MOCK_DIR / "playwright").glob("*.py")}
    assert {tc.id for tc in testcases} == files
    problems = {tc.id: check_code(PlaywrightGenerator().generate(tc, "", []), tc) for tc in testcases}
    assert problems == dict.fromkeys(files, [])


def test_answer_key_covers_every_planted_bug(generated):
    key = json.loads((MOCK_DIR / "answer_key.json").read_text(encoding="utf-8"))
    assert {row["bug_id"] for row in key} == {bug.value for bug in ALL_BUGS}
    tc_ids = {tc.tc_id for tc in generated["test_cases"]}
    assert all(row["caught_by"] and set(row["caught_by"]) <= tc_ids for row in key)


def test_other_srs_gets_no_borrowed_answers(tmp_path):
    other = tmp_path / "other.md"
    other.write_text("#### FR-01 로그인\n- 설명: 회원은 지문으로 로그인할 수 있다.\n", encoding="utf-8")
    state = run_pipeline(AppConfig(), srs_llm(), other)
    assert state["test_cases"] == []
    assert state["status"] == "partial"


def test_missing_code_is_a_generation_error():
    tc = WebTestCase("TC-FR-99-01", "제목", "없음", ("절차",), "기대")
    with pytest.raises(GenerationError):
        PlaywrightGenerator().generate(tc, "", [])
