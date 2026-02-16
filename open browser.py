# Playwright library import kar rahe hain
from playwright.sync_api import sync_playwright

# Playwright start kar rahe hain
with sync_playwright() as p:
    
    # Chrome browser open kar rahe hain (headless=False = browser dikhe ga)
    browser = p.chromium.launch(headless=False)
    
    # Naya tab (page) open kar rahe hain
    page = browser.new_page()
    
    # YouTube link open kar rahe hain
    page.goto("https://www.youtube.com/watch?v=nglP8Pa4GQw")
    
    # Console par message print kar rahe hain
    print("Chrome successfully opened")
    
    # Page ka title print kar rahe hain
    print(page.title())
    
    # 30 second wait kar rahe hain (30000 ms = 30 sec)
    page.wait_for_timeout(30000)
