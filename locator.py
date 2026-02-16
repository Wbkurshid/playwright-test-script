from playwright.sync_api import sync_playwright  # Playwright ka sync version import

# Playwright start
with sync_playwright() as p:
    
    # Chromium browser launch karo (headless=False = browser visible hoga)
    page = p.chromium.launch(headless=False).new_page()

    # Login page open karo
    page.goto("https://dev.deventiatech.com/admin/login")

    # Email input field mein email enter karo
    page.fill('input[placeholder="Enter your email"]', "admin@gmail.com")

    # Password input field mein password enter karo
    page.fill('input[placeholder="Enter your password"]', "admin123")

    # Login button par click karo
    page.click('button[type="submit"]')

    # Dashboard load hone ka wait (h1 normally dashboard ka heading hota hai)
    page.wait_for_selector("h1")