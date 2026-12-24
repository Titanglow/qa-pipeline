from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/loans")
    expect(page.get_by_role("heading", name="로그인")).to_be_visible()
    expect(page.get_by_role("alert")).to_have_text("로그인이 필요합니다.")
