from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("plan1")
    page.get_by_label("비밀번호").fill("todo1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_role("link", name="할 일 목록").click()
    expect(page.get_by_test_id("progress")).to_have_text("0%")
