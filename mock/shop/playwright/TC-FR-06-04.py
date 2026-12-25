from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("buyer1")
    page.get_by_label("비밀번호").fill("shop1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_role("link", name="장바구니").click()
    expect(page.get_by_test_id("empty-cart")).to_have_text("장바구니가 비어 있습니다.")
    expect(page.get_by_role("button", name="주문하기")).to_have_count(0)
