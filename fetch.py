import random
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth


def fetch_html(url: str) -> str:
    """
    Fetch the HTML content of a webpage.

    This function uses a headless browser to open the given URL and
    retrieve its HTML content. It performs some basic actions to mimic
    human behavior, such as waiting for a random time, moving the mouse,
    and scrolling down a bit.
    """
    with Stealth().use_sync(sync_playwright()) as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_timeout(1000 + random.randint(0, 1000))
        page.mouse.move(100, 100)
        page.evaluate("window.scrollTo(0, 100)")
        html = page.content()
        browser.close()
        return html