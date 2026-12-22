"""ParfumPage — Page object for the Douglas Parfum listing page."""

import os

from pages.base_page import BasePage


class ParfumPage(BasePage):
    """Handles filter interactions and product listing."""

    PAGE_TITLE = "h1"

    FILTER_BUTTON = "button[data-testid='quick-filter-desktop-button']"
    FILTER_SUB_NAV = "div[data-testid='quick-filter-sub-navigation']"

    PRODUCT_LISTING = "div#productlisting"
    PRODUCT_CARDS = "div#productlisting .product-grid .product-grid-column"
    PRODUCT_BRAND = "div#productlisting .product-info .brand-line"
    PRODUCT_NAME = "div#productlisting .product-info .name"

    def __init__(self, page):
        super().__init__(page)
        self.parfum_url = os.getenv("BASE_URL", "https://www.douglas.de/de") + "/c/parfum/01"

    def apply_filter(self, filter_category: str, filter_value: str):
        """Apply a filter by selecting category and value from the quick-filter bar."""
        self.page.locator(
            "//button[@data-testid='quick-filter-desktop-button']"
        ).click()

        category_btn = self.page.locator(
            f"//button/span[contains(text(),'{filter_category}')]"
        )
        category_btn.click()
        self.page.wait_for_timeout(1000)

        filter_option = self.page.locator(
            f"{self.FILTER_SUB_NAV} a >> div:has-text('{filter_value}')"
        ).first
        filter_option.click()

        self.page.wait_for_timeout(3000)
        self.wait_for_page_load()
        self.wait_for_products()

    def wait_for_products(self):
        """Wait for product cards to load on the page."""
        self.page.locator(self.PRODUCT_CARDS).first.wait_for(
            state="visible", timeout=self.timeout
        )

    def get_product_count(self) -> int:
        """Get the number of product cards currently displayed."""
        self.wait_for_products()
        return self.get_element_count(self.PRODUCT_CARDS)

    def get_product_brands(self) -> list[str]:
        """Get brand names of all visible products."""
        self.wait_for_products()
        return self.get_all_texts(self.PRODUCT_BRAND)

    def has_products(self) -> bool:
        """Check if any products are displayed."""
        return self.get_product_count() > 0
