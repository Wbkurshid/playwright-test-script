from playwright.sync_api import sync_playwright

with sync_playwright() as play:
    browser = play.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto('https://www.youtube.com/watch?v=nglP8Pa4GQw&list=PLHT5rv7PEE4N74ExDDORNHUWJLef1CF1u&index=1')
    print('Chrome Successfully Opend')
    print (page.title())
    page.wait_for_timeout(30000)