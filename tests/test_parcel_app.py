"""택배 접수 앱을 브라우저 없이 확인한다."""

import re

import pytest

from qa_pipeline.apps.parcel import ALL_BUGS, create_app
from qa_pipeline.apps.parcel.app import Bug


def client(*bugs, user="send1", password="post1234", app=None):
    client = (app or create_app(bugs)).test_client()
    client.post("/login", data={"user_id": user, "password": password})
    return client


def send(client, recipient="김하나", region="서울", weight=3) -> str:
    form = {"recipient": recipient, "region": region, "weight": weight}
    return client.post("/send", data=form, follow_redirects=True).text


def values(page: str, test_id: str) -> list[str]:
    return re.findall(rf'data-testid="{test_id}">([^<]*)<', page)


def test_login_is_required():
    assert "로그인이 필요합니다." in create_app().test_client().get("/send", follow_redirects=True).text


def test_pages_do_not_reveal_the_buggy_version():
    normal, buggy = client(), client(*ALL_BUGS)
    for path in ("/send", "/parcels"):
        assert normal.get(path).text == buggy.get(path).text


@pytest.mark.parametrize(
    "form, message",
    [
        ({"recipient": " "}, "받는 사람을 입력하세요."),
        ({"region": "달"}, "지역을 선택하세요."),
        ({"weight": 0}, "무게는 1kg부터 20kg까지 접수할 수 있습니다."),
        ({"weight": 21}, "무게는 1kg부터 20kg까지 접수할 수 있습니다."),
        ({"weight": "무거움"}, "무게는 1kg부터 20kg까지 접수할 수 있습니다."),
    ],
)
def test_wrong_parcel_is_rejected(form, message):
    sender = client()
    assert message in send(sender, **form)
    assert "접수 내역이 없습니다." in sender.get("/parcels").text


@pytest.mark.parametrize(
    "region, weight, fee",
    [("서울", 5, "4,000원"), ("부산", 6, "6,000원"), ("서울", 10, "6,000원"), ("서울", 11, "9,000원"),
     ("서울", 20, "9,000원"), ("제주", 1, "7,000원"), ("제주", 20, "12,000원")],
)
def test_fee(region, weight, fee):
    assert values(send(client(), region=region, weight=weight), "fee") == [fee]


def test_every_accepted_weight_has_a_fee_in_the_buggy_version():
    sender = client(*ALL_BUGS)
    for weight in range(1, 21):
        assert "접수했습니다." in send(sender, weight=weight)


def test_newest_parcel_comes_first_and_search_finds_any_part():
    sender = client()
    send(sender, "김하나")
    page = send(sender, "박세찬")
    assert values(page, "recipient") == ["박세찬", "김하나"]
    assert values(sender.get("/parcels?name=하나").text, "recipient") == ["김하나"]


def test_total_leaves_out_cancelled_parcels():
    for bugs, total in ((), "6,000원"), ((Bug.CANCELLED_IN_TOTAL,), "10,000원"):
        sender = client(*bugs)
        send(sender)
        send(sender, weight=8)
        page = sender.post("/parcels/1/cancel", follow_redirects=True).text
        assert values(page, "fee-total") == [total]


def test_only_the_owner_can_cancel():
    app = create_app()
    owner, other = client(app=app), client(app=app, user="send2", password="mail5678")
    send(owner)
    assert "취소할 수 없는 접수입니다." in other.post("/parcels/1/cancel", follow_redirects=True).text
    assert "접수 내역이 없습니다." in other.get("/parcels").text
