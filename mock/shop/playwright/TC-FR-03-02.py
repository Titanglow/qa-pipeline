from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("buyer1")
    page.get_by_label("비밀번호").fill("shop1234")
    page.get_by_role("button", name="로그인").click()
    row = page.get_by_test_id("product-row").filter(has_text="공책")
    row.get_by_label("수량").fill("2")
    row.get_by_role("button", name="담기").click()
    expect(page.get_by_role("status")).to_be_visible()
    row = page.get_by_test_id("product-row").filter(has_text="공책")
    row.get_by_label("수량").fill("3")
    row.get_by_role("button", name="담기").click()
    expect(page.get_by_role("status")).to_be_visible()
    page.get_by_role("link", name="장바구니").click()
    expect(page.get_by_test_id("cart-row")).to_contain_text("공책")
    expect(page.get_by_test_id("cart-quantity")).to_have_text("5개")
