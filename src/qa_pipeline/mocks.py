"""Mock 모드에서 LLM 대신 mock/ 폴더의 답을 돌려준다.

사람이 미리 써 둔 답이라 LLM 성능과 무관하다. 준비한 답이 없으면 지어내지 않고 실패한다.
"""

from __future__ import annotations

import json
import re

from . import external

external.enable()

from agent.generators import GenerationError  # noqa: E402
from srs_qa_agent.llm import MockLLM, rule_based_mock  # noqa: E402

MOCK_DIR = external.ROOT / "mock"


def srs_llm() -> MockLLM:
    """1호용. 요구사항 추출은 1호의 규칙이 SRS를 실제로 읽고, TC만 준비한 답을 쓴다."""
    answers = json.loads((MOCK_DIR / "testcases.json").read_text(encoding="utf-8"))

    def generate(system: str, user: str) -> dict:
        block = re.search(r"<requirement>\s*(\{.*\})\s*</requirement>", user, re.DOTALL)
        requirement = json.loads(block.group(1))
        answer = answers.get(requirement["id"])
        # 번호만 같은 다른 SRS에 도서관 TC를 돌려주면 가짜 결과가 된다.
        if answer is None or answer["description"] != requirement["description"]:
            raise ValueError(f"{requirement['id']}의 설명과 맞는 Mock TC가 없습니다")
        return {"test_cases": answer["test_cases"]}

    llm = rule_based_mock()
    llm.register("generate", generate)
    return llm


class PlaywrightGenerator:
    """3호용. 3호의 Generator 자리에 넣는다."""

    name = "mock"

    def generate(self, tc, previous_code: str, problems: list[str]) -> str:
        path = MOCK_DIR / "playwright" / f"{tc.id}.py"
        if not re.fullmatch(r"[\w-]+", tc.id) or not path.is_file():
            raise GenerationError(f"{tc.id}용 Mock 코드가 없습니다.")
        return path.read_text(encoding="utf-8")

    def explain(self, tc, code: str, result) -> str:
        return ""
