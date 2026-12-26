from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("send1")
    page.get_by_label("비밀번호").fill("post1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_role("link", name="택배 접수").click()
    page.get_by_label("받는 사람").fill("김하나")
    page.get_by_label("지역").select_option(label="서울")
    page.get_by_label("무게(kg)").fill("20")
    page.get_by_role("button", name="접수하기").click()
    expect(page.get_by_role("status")).to_be_visible()
    page.get_by_role("link", name="택배 접수").click()
    page.get_by_label("받는 사람").fill("박세찬")
    page.get_by_label("지역").select_option(label="서울")
    page.get_by_label("무게(kg)").fill("20")
    page.get_by_role("button", name="접수하기").click()
    page.get_by_test_id("parcel-row").filter(has_text="박세찬").get_by_role("button", name="취소").click()
    expect(page.get_by_test_id("parcel-row").filter(has_text="박세찬").get_by_test_id("status")).to_have_text("취소됨")
    expect(page.get_by_test_id("fee-total")).to_have_text("9,000원")
