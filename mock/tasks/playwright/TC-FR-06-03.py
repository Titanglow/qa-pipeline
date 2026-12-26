from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("plan1")
    page.get_by_label("비밀번호").fill("todo1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_role("link", name="할 일 등록").click()
    page.get_by_label("제목").fill("회의록 정리")
    page.get_by_label("담당자").select_option(label="문가람")
    page.get_by_label("중요도").select_option(label="보통")
    page.get_by_label("예상 시간").fill("1")
    page.get_by_role("button", name="등록하기").click()
    expect(page.get_by_role("status")).to_be_visible()
    page.get_by_label("담당자별 보기").select_option(label="서단비")
    page.get_by_role("button", name="보기").click()
    expect(page.get_by_test_id("no-task")).to_have_text("할 일이 없습니다.")
