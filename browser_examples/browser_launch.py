from playwright.sync_api import sync_playwright
import time

# Создаем экземпляр Playwright и запускаем его
playwright = sync_playwright().start()

# Далее, используя объект browser_examples, можно запускать браузер и работать с ним
browser = playwright.chromium.launch(headless=False)
page = browser.new_page()
page.goto('https://demoqa.com/')
time.sleep(10)  # Сделаем sleep иначе браузер сразу закроектся перейдя к следующим строкам

# После выполнения необходимых действий, следует явно закрыть браузер
browser.close()

# И остановить Playwright, чтобы освободить ресурсы
playwright.stop()

def test_multiple_browsers():
    with sync_playwright() as p:
        chromium_browser = p.chromium.launch(headless=False)
        firefox_browser = p.firefox.launch(headless=False)

        chromium_page = chromium_browser.new_page()
        firefox_page = firefox_browser.new_page()

        chromium_page.goto("https://www.example.com")
        firefox_page.goto("https://www.google.com")

        time.sleep(10)

        chromium_browser.close()
        firefox_browser.close()