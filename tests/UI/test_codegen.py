from playwright.sync_api import expect, Page

def test_codegen(page: Page):
    page.goto("https://demoqa.com/")
    page.get_by_role("link", name="Elements").click()
    page.get_by_role("link", name="Text Box").click()
    page.get_by_role("textbox", name="Full Name").fill("123")
    page.get_by_role("textbox", name="name@example.com").fill("kff@ya.ru")
    page.get_by_role("textbox", name="Current Address").fill("123")
    page.locator("#permanentAddress").fill("124")

    page.get_by_role("button", name="Submit").click()

    expect(page.locator("#name")).to_contain_text("123")
    expect(page.locator("#email")).to_contain_text("kff@ya.ru")
    expect(page.locator("#output")).to_contain_text("Current Address :123")
    expect(page.locator("#output")).to_contain_text("Permananet Address :124")