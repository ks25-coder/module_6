from datetime import date

def test_registration_form(page):
    page.goto("https://demoqa.com/webtables")
    add_button = page.locator('button:has-text("Add")')
    add_button.click()

    assert page.locator('.modal-header .modal-title:has-text("Registration Form")').is_visible()

    page.locator('input[placeholder="First Name"]').fill("Иван")
    page.locator('input[placeholder="Last Name"]').fill("Гоев")
    page.locator('input[placeholder="name@example.com"]').fill("test@example.com")
    page.locator('input[placeholder="Age"]').fill("29")
    page.locator('input[placeholder="Salary"]').fill("350000")
    page.locator('input[placeholder="Department"]').fill("QA")
    page.locator('button:has-text("Submit")').click()


def test_practice_form(page):
    page.goto("https://demoqa.com/automation-practice-form")
    page.fill('#firstName', 'Иван')
    page.type('#lastName', 'Гоев')
    page.fill('#userEmail', 'test@example.com')
    page.fill('#userNumber', '9991234567')
    page.check('#gender-radio-1')
    date_value = page.get_attribute('#dateOfBirthInput', 'value')
    print(date_value)

    today = date.today().strftime('%d %b %Y')
    page.fill('#subjectsInput', 'Maths')
    page.keyboard.press('Enter')
    page.check('#hobbies-checkbox-1')
    page.set_input_files('#uploadPicture', r'C:\Users\Admin\OneDrive\Desktop\Директ\гений.png')
    page.fill('#currentAddress', 'Moscow, Russia')
    page.click('#react-select-3-input')
    page.click('text=NCR')
    page.click('#react-select-4-input')
    page.click('text=Delhi')
    page.click('#submit')
    footer_text = page.locator('footer span').text_content()

    assert date_value == today
    assert footer_text == '© 2013-2026 TOOLSQA.COM | ALL RIGHTS RESERVED.'
    assert page.locator('.modal-header').get_by_text('Thanks for submitting the form').is_visible()