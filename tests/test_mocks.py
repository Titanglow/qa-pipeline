import re

import pytest

from qa_pipeline.mocks import PlaywrightGenerator, srs_llm
from qa_pipeline.targets import TARGETS

from agent.checker import check_code
from agent.generators import GenerationError
from agent.models import TestCase as WebTestCase
from srs_qa_agent.config import AppConfig
from srs_qa_agent.graph import run_pipeline

LIBRARY = TARGETS["library"].mock_dir


@pytest.fixture(scope="module", params=TARGETS.values(), ids=lambda target: target.name)
def target(request):
    return request.param


@pytest.fixture(scope="module")
def generated(target):
    return run_pipeline(AppConfig(), srs_llm(target.mock_dir), target.srs)


def to_web(tc) -> WebTestCase:
    return WebTestCase(tc.tc_id, tc.title, tc.preconditions, tuple(tc.steps), tc.expected_result)


def test_srs_passes_every_check_of_srs_qa_agent(generated):
    assert generated["status"] == "ok"
    assert generated["issues"] == []
    assert generated["regen_round"] == 0


def test_every_testcase_has_code_that_web_test_agent_accepts(target, generated):
    testcases = [to_web(tc) for tc in generated["test_cases"]]
    files = {path.stem for path in (target.mock_dir / "playwright").glob("*.py")}
    assert {tc.id for tc in testcases} == files
    generator = PlaywrightGenerator(target.mock_dir)
    guide = target.page_guide.read_text(encoding="utf-8")
    problems = {tc.id: check_code(generator.generate(tc, "", []), tc, guide) for tc in testcases}
    assert problems == dict.fromkeys(files, [])


def test_answer_key_covers_every_planted_bug(target, generated):
    key = target.bug_list()
    assert {row["bug_id"] for row in key} == {bug.value for bug in target.bugs}
    tc_ids = {tc.tc_id for tc in generated["test_cases"]}
    assert all(row["caught_by"] and set(row["caught_by"]) <= tc_ids for row in key)


def test_page_guide_does_not_leak_answers(target):
    """화면 안내에 버그 정보나 SRS의 메시지가 있으면 측정이 무의미해진다."""
    guide = target.page_guide.read_text(encoding="utf-8")
    messages = re.findall(r'"([^"]+\.)"', target.srs.read_text(encoding="utf-8"))
    assert messages and not [text for text in messages if text in guide]
    assert "BUG" not in guide


def test_other_srs_gets_no_borrowed_answers(tmp_path):
    other = tmp_path / "other.md"
    other.write_text("#### FR-01 로그인\n- 설명: 회원은 지문으로 로그인할 수 있다.\n", encoding="utf-8")
    state = run_pipeline(AppConfig(), srs_llm(LIBRARY), other)
    assert state["test_cases"] == []
    assert state["status"] == "partial"


def test_missing_code_is_a_generation_error():
    tc = WebTestCase("TC-FR-99-01", "제목", "없음", ("절차",), "기대")
    with pytest.raises(GenerationError):
        PlaywrightGenerator(LIBRARY).generate(tc, "", [])
