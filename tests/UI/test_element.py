from playwright.sync_api import expect


def test_radio_buttons_enabled(page):
    page.goto("https://demoqa.com/radio-button")

    yes_enabled = page.is_enabled('#yesRadio')
    print(yes_enabled)
    assert yes_enabled is True

    impressive_enabled = page.is_enabled('#impressiveRadio')
    print(impressive_enabled)
    assert impressive_enabled is True

    no_enabled = page.is_enabled('#noRadio')
    print(no_enabled)
    assert no_enabled is False

def test_elements_visibility(page):
    page.goto("https://demoqa.com/checkbox")

    home_visible = page.is_visible('text=Home')
    print(home_visible)
    assert home_visible is True

    desktop_visible = page.is_visible('text=Desktop')
    print(desktop_visible)
    assert desktop_visible is False

    page.click('.rc-tree-switcher_close')

    desktop_visible = page.is_visible('text=Desktop')
    print(desktop_visible)
    assert desktop_visible is True

def test_wait_for_element(page):
    page.goto("https://demoqa.com/dynamic-properties")

    is_visible = page.is_visible('#visibleAfter')
    assert is_visible is False
    page.wait_for_selector('#visibleAfter', state='visible', timeout=10000)
    assert page.is_visible('#visibleAfter')


def test_radio_buttons_expect(page):
    page.goto("https://demoqa.com/radio-button")

    yes_radio = page.get_by_role("radio", name="Yes")
    impressive_radio = page.get_by_role("radio", name="Impressive")
    no_radio = page.get_by_role("radio", name="No")

    expect(no_radio).to_be_disabled()
    expect(yes_radio).to_be_enabled()
    expect(impressive_radio).to_be_enabled()

    page.locator('[for="yesRadio"]').click()

    expect(yes_radio).to_be_checked()
    expect(impressive_radio).not_to_be_checked()