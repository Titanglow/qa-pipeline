from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("buyer1")
    page.get_by_label("비밀번호").fill("shop1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_role("link", name="주문 내역").click()
    expect(page.get_by_test_id("no-order")).to_have_text("주문 내역이 없습니다.")
