"""회의실 예약 앱을 브라우저 없이 확인한다."""

import pytest

from qa_pipeline.apps.rooms import ALL_BUGS, create_app
from qa_pipeline.apps.rooms.app import Bug


def client(*bugs, user="staff1", password="meet1234", app=None):
    client = (app or create_app(bugs)).test_client()
    client.post("/login", data={"user_id": user, "password": password})
    return client


def reserve(client, room="숲", start=10, end=12, people=5) -> str:
    form = {"room": room, "start": start, "end": end, "people": people}
    return client.post("/reserve", data=form, follow_redirects=True).text


def test_login_is_required():
    page = create_app().test_client().get("/rooms", follow_redirects=True).text
    assert "로그인이 필요합니다." in page


def test_pages_do_not_reveal_the_buggy_version():
    normal, buggy = client(), client(*ALL_BUGS)
    for path in ("/rooms", "/reserve", "/my"):
        assert normal.get(path).text == buggy.get(path).text


@pytest.mark.parametrize(
    "form, message",
    [
        ({"start": 12, "end": 11}, "종료 시간은 시작 시간보다 늦어야 합니다."),
        ({"start": 12, "end": 12}, "종료 시간은 시작 시간보다 늦어야 합니다."),
        ({"people": 21}, "수용 인원을 초과했습니다."),
        ({"people": 0}, "참석 인원은 1명 이상이어야 합니다."),
        ({"people": "많이"}, "참석 인원은 1명 이상이어야 합니다."),
        ({"room": "없는 방"}, "회의실과 시간을 선택하세요."),
        ({"start": 3}, "회의실과 시간을 선택하세요."),
    ],
)
def test_wrong_reservation_is_rejected(form, message):
    staff = client()
    assert message in reserve(staff, **form)
    assert "예약이 없습니다." in staff.get("/my").text


@pytest.mark.parametrize("start, end, taken", [(9, 10, False), (9, 11, True), (11, 13, True), (9, 14, True), (12, 13, False)])
def test_overlap(start, end, taken):
    staff = client()
    reserve(staff, start=10, end=12)
    assert ("이미 예약된 시간입니다." in reserve(staff, start=start, end=end)) == taken


def test_only_the_owner_can_cancel():
    app = create_app()
    owner, other = client(app=app), client(app=app, user="staff2", password="plan5678")
    reserve(owner)
    assert "취소할 수 없는 예약입니다." in other.post("/my/1/cancel", follow_redirects=True).text
    assert "취소했습니다." in owner.post("/my/1/cancel", follow_redirects=True).text
    assert "10:00~12:00" not in owner.get("/rooms").text


def test_cancelled_time_bug_keeps_the_time():
    staff = client(Bug.CANCELLED_TIME_STILL_TAKEN)
    reserve(staff)
    staff.post("/my/1/cancel")
    assert "예약이 없습니다." in staff.get("/my").text
    assert "10:00~12:00" in staff.get("/rooms").text
