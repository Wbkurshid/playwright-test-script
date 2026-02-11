from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://dev.deventiatech.com/admin/login")

    # Email field
    emailtxtbox = page.wait_for_selector('input[placeholder="Enter your email"]')
    emailtxtbox.fill("admin@gmail.com")

    # Password field
    password = page.wait_for_selector('input[placeholder="Enter your password"]')
    password.fill("admin123")

    # Login button
    loginbutton = page.wait_for_selector('button[type="submit"]')
    loginbutton.click()


    print("Browser is now open. Close it manually when done.")
    
    # Prevent the script from closing automatically
    page.wait_for_selector("body")  # this will keep script running
    input("Press Enter to exit and close browser...")  # optional way to exit manually

    browser.close()