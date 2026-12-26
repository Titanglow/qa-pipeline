"""할 일 관리 앱을 브라우저 없이 확인한다."""

import re

import pytest

from qa_pipeline.apps.tasks import ALL_BUGS, create_app
from qa_pipeline.apps.tasks.app import Bug

HOURS = "예상 시간은 1시간부터 8시간까지 입력할 수 있습니다."


def client(*bugs):
    client = create_app(bugs).test_client()
    client.post("/login", data={"user_id": "plan1", "password": "todo1234"})
    return client


def add(client, title="회의록 정리", assignee="문가람", priority="보통", hours=1) -> str:
    form = {"title": title, "assignee": assignee, "priority": priority, "hours": hours}
    return client.post("/new", data=form, follow_redirects=True).text


def advance(client, *numbers) -> str:
    return [client.post(f"/tasks/{n}/advance", follow_redirects=True).text for n in numbers][-1]


def values(page: str, test_id: str) -> list[str]:
    return re.findall(rf'data-testid="{test_id}">([^<]*)<', page)


def test_login_is_required():
    assert "로그인이 필요합니다." in create_app().test_client().get("/tasks", follow_redirects=True).text


def test_pages_do_not_reveal_the_buggy_version():
    normal, buggy = client(), client(*ALL_BUGS)
    for path in ("/new", "/tasks"):
        assert normal.get(path).text == buggy.get(path).text


@pytest.mark.parametrize(
    "form, message",
    [
        ({"title": " "}, "제목을 입력하세요."),
        ({"assignee": ""}, "담당자를 선택하세요."),
        ({"priority": "아주 높음"}, "중요도를 선택하세요."),
        ({"hours": 0}, HOURS),
        ({"hours": 9}, HOURS),
        ({"hours": ""}, HOURS),
    ],
)
def test_wrong_task_is_rejected(form, message):
    member = client()
    assert message in add(member, **form)
    assert "할 일이 없습니다." in member.get("/tasks").text


def test_longest_task_is_accepted():
    assert values(add(client(), hours=8), "task-status") == ["대기"]
    assert HOURS in add(client(Bug.MAX_HOURS_REJECTED), hours=8)


def test_each_assignee_can_do_two_tasks_at_once():
    member = client()
    for title, assignee in (("가", "문가람"), ("나", "문가람"), ("다", "문가람"), ("라", "배온유")):
        add(member, title, assignee)
    assert "담당자마다 2개까지입니다." in advance(member, 1, 2, 3)
    assert values(advance(member, 4), "task-status") == ["진행 중", "진행 중", "대기", "진행 중"]
    assert values(advance(member, 1, 3), "task-status") == ["완료", "진행 중", "진행 중", "진행 중"]
    assert "상태를 바꿀 수 없는 할 일입니다." in advance(member, 1)


def test_tasks_are_sorted_by_priority_then_by_registration():
    member = client()
    for title, priority in (("가", "낮음"), ("나", "보통"), ("다", "높음"), ("라", "보통")):
        page = add(member, title, priority=priority)
    assert values(page, "task-title") == ["다", "나", "라", "가"]


@pytest.mark.parametrize("bugs, titles", [((), ["가"]), ((Bug.FILTER_HIDES_DONE,), [])])
def test_filter_keeps_done_tasks(bugs, titles):
    member = client(*bugs)
    add(member, "가")
    add(member, "나", "배온유")
    advance(member, 1, 1)
    assert values(member.get("/tasks?member=문가람").text, "task-title") == titles


@pytest.mark.parametrize("bugs, progress", [((), "66%"), ((Bug.PROGRESS_ROUNDED,), "67%")])
def test_progress_drops_decimals(bugs, progress):
    member = client(*bugs)
    assert values(member.get("/tasks").text, "progress") == ["0%"]
    for title in "가나다":
        add(member, title)
    assert values(advance(member, 1, 1, 2, 2), "progress") == [progress]
