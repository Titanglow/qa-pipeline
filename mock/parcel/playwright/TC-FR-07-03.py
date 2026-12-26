from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("send1")
    page.get_by_label("비밀번호").fill("post1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_role("link", name="접수 내역").click()
    expect(page.get_by_test_id("fee-total")).to_have_text("0원")
