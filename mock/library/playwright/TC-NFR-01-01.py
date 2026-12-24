from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    password = page.get_by_label("비밀번호")
    password.fill("book1234")
    expect(password).to_have_attribute("type", "password")
