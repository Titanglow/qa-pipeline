from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("reader1")
    page.get_by_label("비밀번호").fill("book1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_role("button", name="로그아웃").click()
    expect(page.get_by_role("heading", name="로그인")).to_be_visible()
    page.goto(f"{base_url}/books")
    expect(page.get_by_role("heading", name="로그인")).to_be_visible()
    expect(page.get_by_role("alert")).to_have_text("로그인이 필요합니다.")
