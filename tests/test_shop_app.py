"""온라인 문구점 앱을 브라우저 없이 확인한다."""

import pytest

from qa_pipeline.apps.shop import ALL_BUGS, create_app
from qa_pipeline.apps.shop.app import Bug


def client(*bugs, user="buyer1", password="shop1234", app=None):
    client = (app or create_app(bugs)).test_client()
    client.post("/login", data={"user_id": user, "password": password})
    return client


def add(client, name="필통", quantity=1) -> str:
    return client.post("/cart/add", data={"name": name, "quantity": quantity}, follow_redirects=True).text


def coupon(client, code="SAVE10") -> str:
    return client.post("/cart/coupon", data={"code": code}, follow_redirects=True).text


def order(client) -> str:
    return client.post("/cart/order", follow_redirects=True).text


def test_login_is_required():
    assert "로그인이 필요합니다." in create_app().test_client().get("/cart", follow_redirects=True).text


def test_pages_do_not_reveal_the_buggy_version():
    normal, buggy = client(), client(*ALL_BUGS)
    for path in ("/products", "/cart", "/orders"):
        assert normal.get(path).text == buggy.get(path).text


@pytest.mark.parametrize(
    "name, quantity, message",
    [
        ("필통", 4, "재고가 부족합니다."),
        ("필통", 0, "수량은 1개 이상이어야 합니다."),
        ("필통", "많이", "수량은 1개 이상이어야 합니다."),
        ("없는 상품", 1, "없는 상품입니다."),
    ],
)
def test_wrong_item_is_not_added(name, quantity, message):
    buyer = client()
    assert message in add(buyer, name, quantity)
    assert "장바구니가 비어 있습니다." in buyer.get("/cart").text


def test_stock_counts_what_is_already_in_the_cart():
    buyer = client()
    add(buyer, quantity=2)
    assert "재고가 부족합니다." in add(buyer, quantity=2)
    assert "담았습니다." in add(buyer, quantity=1)


@pytest.mark.parametrize("quantity, shipping, total", [(9, "3,000원", "30,000원"), (10, "0원", "30,000원")])
def test_shipping_boundary(quantity, shipping, total):
    buyer = client()
    add(buyer, "공책", quantity)
    page = buyer.get("/cart").text
    assert f'data-testid="shipping">{shipping}<' in page
    assert f'data-testid="total">{total}<' in page


def test_shipping_is_decided_before_the_discount():
    buyer = client()
    add(buyer, "공책", 10)
    page = coupon(buyer)
    assert 'data-testid="shipping">0원<' in page
    assert 'data-testid="total">27,000원<' in page


def test_coupon_is_gone_after_the_order():
    buyer = client()
    add(buyer)
    coupon(buyer)
    assert "13,800원" in order(buyer)
    add(buyer)
    assert 'data-testid="discount">0원<' in buyer.get("/cart").text


def test_order_fails_when_someone_else_took_the_stock():
    app = create_app()
    first, second = client(app=app), client(app=app, user="buyer2", password="cart5678")
    add(first, quantity=3)
    add(second, quantity=1)
    order(first)
    assert "재고가 부족합니다." in order(second)


def test_only_the_owner_can_cancel():
    app = create_app()
    owner, other = client(app=app), client(app=app, user="buyer2", password="cart5678")
    add(owner)
    order(owner)
    assert "취소할 수 없는 주문입니다." in other.post("/orders/1/cancel", follow_redirects=True).text
    assert "취소됨" in owner.post("/orders/1/cancel", follow_redirects=True).text
    assert "3개" in owner.get("/products").text


def test_cancel_bug_keeps_the_stock():
    buyer = client(Bug.CANCEL_KEEPS_STOCK)
    add(buyer)
    order(buyer)
    assert "취소됨" in buyer.post("/orders/1/cancel", follow_redirects=True).text
    assert "3개" not in buyer.get("/products").text
