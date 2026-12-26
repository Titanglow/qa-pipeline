"""테스트 대상 앱. 앱마다 SRS, 화면 안내, 심은 버그, Mock 답이 한 벌씩 있다."""

from __future__ import annotations

import json
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path

from . import external
from .apps import parcel, rooms, shop, tasks

external.enable()

import library_app  # noqa: E402
from agent.executor import execute_at  # noqa: E402
from agent.models import RunResult  # noqa: E402
from agent.pipeline import TESTCASE_DIR  # noqa: E402
from library_app.server import running_app as running_library  # noqa: E402


@dataclass(frozen=True)
class Target:
    name: str
    title: str
    srs: Path
    page_guide: Path
    running_app: Callable
    bugs: frozenset

    @property
    def mock_dir(self) -> Path:
        return external.ROOT / "mock" / self.name

    def bug_list(self) -> list[dict]:
        return json.loads((self.mock_dir / "answer_key.json").read_text(encoding="utf-8"))

    def execute(self, code: str, bugs: Iterable) -> RunResult:
        """새로 띄운 앱에서 실행한다. 앱의 상태가 다른 TC와 섞이지 않는다."""
        with self.running_app(bugs) as base_url:
            return execute_at(code, base_url)


TARGETS = {
    target.name: target
    for target in (
        Target(
            name="library",
            title="도서관",
            srs=external.ROOT / "srs" / "library_app_srs.md",
            page_guide=TESTCASE_DIR / "page_guide.md",
            running_app=running_library,
            bugs=library_app.ALL_BUGS,
        ),
        Target(
            name="rooms",
            title="회의실 예약",
            srs=external.ROOT / "srs" / "room_app_srs.md",
            page_guide=Path(rooms.__file__).parent / "page_guide.md",
            running_app=rooms.running_app,
            bugs=rooms.ALL_BUGS,
        ),
        Target(
            name="shop",
            title="온라인 문구점",
            srs=external.ROOT / "srs" / "shop_app_srs.md",
            page_guide=Path(shop.__file__).parent / "page_guide.md",
            running_app=shop.running_app,
            bugs=shop.ALL_BUGS,
        ),
        Target(
            name="parcel",
            title="택배 접수",
            srs=external.ROOT / "srs" / "parcel_app_srs.md",
            page_guide=Path(parcel.__file__).parent / "page_guide.md",
            running_app=parcel.running_app,
            bugs=parcel.ALL_BUGS,
        ),
        Target(
            name="tasks",
            title="할 일 관리",
            srs=external.ROOT / "srs" / "task_app_srs.md",
            page_guide=Path(tasks.__file__).parent / "page_guide.md",
            running_app=tasks.running_app,
            bugs=tasks.ALL_BUGS,
        ),
    )
}
