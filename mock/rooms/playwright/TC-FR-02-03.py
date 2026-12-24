from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("staff1")
    page.get_by_label("비밀번호").fill("meet1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_label("최소 수용 인원").fill("21")
    page.get_by_role("button", name="찾기").click()
    expect(page.get_by_test_id("no-room")).to_have_text("조건에 맞는 회의실이 없습니다.")
