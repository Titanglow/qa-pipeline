from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("staff1")
    page.get_by_label("비밀번호").fill("meet1234")
    page.get_by_role("button", name="로그인").click()
    expect(page.get_by_role("heading", name="회의실 현황")).to_be_visible()
    expect(page.get_by_test_id("user-name")).to_have_text("정하늘님")
