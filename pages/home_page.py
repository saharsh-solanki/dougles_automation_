"""HomePage — Page object for the Douglas.de landing page."""

import os

from pages.base_page import BasePage


class HomePage(BasePage):
    """Handles cookie consent and main navigation."""

    # Locators
    COOKIE_ACCEPT_BTN = "button[data-testid='uc-accept-all-button']"
    COOKIE_DENY_BTN = "button[data-testid='uc-deny-all-button']"
    COOKIE_BANNER = "[data-testid='uc-default-wall']"
    PARFUM_NAV_LINK = "a[href='/de/c/parfum/01']"
    NAV_MENU = "nav"

    def __init__(self, page):
        super().__init__(page)
        self.base_url = os.getenv("BASE_URL", "https://www.douglas.de/de")

    def open(self):
        """Navigate to the Douglas homepage."""
        self.navigate_to(self.base_url)
        self.wait_for_page_load()

    def accept_cookies(self):
        """Handle the GDPR cookie consent popup if it appears."""
        try:
            privacy_heading = self.page.get_by_role("heading", name="Privatsphäre-Einstellungen", level=1)
            privacy_heading.wait_for(state="visible", timeout=10000)

            cookie_btn = self.page.locator(self.COOKIE_ACCEPT_BTN)
            cookie_btn.click()
            privacy_heading.wait_for(state="hidden", timeout=5000)
        except Exception:
            pass

    def navigate_to_parfum(self):
        """Click on 'Parfum' in the main navigation."""
        parfum_link = self.page.get_by_role("link", name="Parfum").first
        parfum_link.click()
        self.wait_for_page_load()

    def go_to_parfum(self):
        """Complete flow: open homepage -> accept cookies -> navigate to Parfum."""
        self.open()
        self.accept_cookies()
        self.navigate_to_parfum()
