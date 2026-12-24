from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("staff1")
    page.get_by_label("비밀번호").fill("meet1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_role("link", name="회의실 예약").click()
    page.get_by_label("회의실").select_option(label="노을")
    page.get_by_label("시작 시간").select_option(label="16:00")
    page.get_by_label("종료 시간").select_option(label="17:00")
    page.get_by_label("참석 인원").fill("2")
    page.get_by_role("button", name="예약하기").click()
    expect(page.get_by_role("status")).to_contain_text("노을")
    page.get_by_test_id("reservation-row").filter(has_text="노을").get_by_role("button", name="취소").click()
    expect(page.get_by_test_id("no-reservation")).to_have_text("예약이 없습니다.")
