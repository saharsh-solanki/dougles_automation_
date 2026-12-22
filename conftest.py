"""Pytest configuration and shared fixtures for the test suite."""

import os

import allure
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

from pages.home_page import HomePage
from pages.parfum_page import ParfumPage

load_dotenv()

_current_page = None


@pytest.fixture(scope="session")
def browser_instance():
    """Launch Firefox browser for testing."""
    with sync_playwright() as pw:
        headless = os.getenv("HEADLESS", "false").lower() == "true"
        browser = pw.firefox.launch(headless=headless)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser_instance):
    """Create a fresh page for each test."""
    global _current_page
    context = browser_instance.new_context(
        viewport={"width": 1920, "height": 1080},
        locale="de-DE",
    )
    context.set_default_timeout(int(os.getenv("DEFAULT_TIMEOUT", "30000")))
    pg = context.new_page()
    _current_page = pg
    yield pg
    _current_page = None
    pg.close()
    context.close()


@pytest.fixture(scope="function")
def home_page(page):
    """Provide a HomePage instance."""
    return HomePage(page)


@pytest.fixture(scope="function")
def parfum_page(page):
    """Provide a ParfumPage instance."""
    return ParfumPage(page)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot on test failure to both disk and Allure report."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        if _current_page:
            try:
                screenshot_dir = os.path.join(os.getcwd(), "screenshots")
                os.makedirs(screenshot_dir, exist_ok=True)
                path = os.path.join(screenshot_dir, f"{item.name}_FAILED.png")
                screenshot_bytes = _current_page.screenshot(full_page=True)

                with open(path, "wb") as f:
                    f.write(screenshot_bytes)

                allure.attach(
                    screenshot_bytes,
                    name=f"{item.name}_FAILED",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception:
                pass
