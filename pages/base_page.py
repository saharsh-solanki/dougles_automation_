"""BasePage — Parent class for all page objects."""

import os

from playwright.sync_api import Page, expect


class BasePage:
    """Base class providing common page interaction methods."""

    def __init__(self, page: Page):
        self.page = page
        self.timeout = int(os.getenv("DEFAULT_TIMEOUT", "30000"))

    def navigate_to(self, url: str):
        """Go to a URL and wait until DOM is ready."""
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, selector: str):
        """Wait for an element to be visible, then click it."""
        self.page.locator(selector).click(timeout=self.timeout)

    def fill_text(self, selector: str, text: str):
        """Fill a text input field after clearing it."""
        locator = self.page.locator(selector)
        locator.clear()
        locator.fill(text)

    def get_text(self, selector: str) -> str:
        """Get the visible text content of an element."""
        return self.page.locator(selector).inner_text(timeout=self.timeout).strip()

    def get_all_texts(self, selector: str) -> list[str]:
        """Get text from all matching elements as a list."""
        elements = self.page.locator(selector).all()
        return [el.inner_text().strip() for el in elements]

    def wait_for_element(self, selector: str, state: str = "visible"):
        """Wait for an element to reach a certain state."""
        self.page.locator(selector).wait_for(state=state, timeout=self.timeout)

    def is_visible(self, selector: str) -> bool:
        """Check if an element is currently visible on the page."""
        return self.page.locator(selector).is_visible()

    def scroll_to_element(self, selector: str):
        """Scroll the page until the element is in the viewport."""
        self.page.locator(selector).scroll_into_view_if_needed()

    def scroll_to_bottom(self):
        """Scroll to the bottom of the page."""
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    def take_screenshot(self, name: str):
        """Take a full-page screenshot and save to screenshots/ directory."""
        screenshot_dir = os.path.join(os.getcwd(), "screenshots")
        os.makedirs(screenshot_dir, exist_ok=True)
        filepath = os.path.join(screenshot_dir, f"{name}.png")
        self.page.screenshot(path=filepath, full_page=True)

    def get_current_url(self) -> str:
        """Return the current page URL."""
        return self.page.url

    def get_title(self) -> str:
        """Return the page title."""
        return self.page.title()

    def get_element_count(self, selector: str) -> int:
        """Count how many elements match the selector."""
        return self.page.locator(selector).count()

    def wait_for_page_load(self):
        """Wait for the page to finish loading."""
        self.page.wait_for_load_state("load")
