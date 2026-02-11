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

    # Wait for dashboard after login (NO TIME LIMIT)
    page.wait_for_load_state("networkidle")

    # Or wait for some element of dashboard (Better)
    page.wait_for_selector("h1")   # example dashboard element

    browser.close()