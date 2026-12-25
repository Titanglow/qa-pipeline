from playwright.sync_api import expect


def run(page, base_url):
    page.goto(f"{base_url}/login")
    page.get_by_label("아이디").fill("buyer1")
    page.get_by_label("비밀번호").fill("shop1234")
    page.get_by_role("button", name="로그인").click()
    page.get_by_label("정렬").select_option(label="낮은 가격순")
    page.get_by_role("button", name="보기").click()
    expect(page.get_by_test_id("product-name")).to_have_text(["볼펜", "공책", "필통", "가방"])
