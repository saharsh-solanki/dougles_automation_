"""BDD step definitions for Douglas Parfum filter tests."""

from pytest_bdd import given, when, then, scenarios, parsers

scenarios("../features/parfum_filters.feature")


@given("the user opens the Douglas website", target_fixture="opened_page")
def open_website(home_page):
    """Navigate to the Douglas homepage."""
    home_page.open()
    return home_page


@given("the user accepts cookies", target_fixture="cookies_handled")
def accept_cookies(opened_page):
    """Handle the GDPR cookie consent popup."""
    opened_page.accept_cookies()
    return opened_page


@given(
    parsers.parse('the user navigates to the "{category}" page'),
    target_fixture="category_page",
)
def navigate_to_category(cookies_handled, parfum_page, category):
    """Navigate to a product category page."""
    cookies_handled.navigate_to_parfum()
    return parfum_page


@when(
    parsers.parse('the user applies the "{filter_category}" filter with value "{filter_value}"'),
    target_fixture="filtered_page",
)
def apply_filter(category_page, filter_category, filter_value):
    """Apply a specific filter on the category page."""
    category_page.apply_filter(filter_category, filter_value)
    return category_page


@then("products should be displayed")
def verify_products_displayed(category_page):
    """Verify that products are visible on the page."""
    assert category_page.has_products(), "No products are displayed on the page"


@then(parsers.parse('a product with brand "{expected_brand}" should exist'))
def verify_brand_exists(category_page, expected_brand):
    """Verify at least one product with the expected brand is in the results."""
    brands = category_page.get_product_brands()
    assert any(
        expected_brand.lower() in brand.lower() for brand in brands
    ), f"No product found with brand: {expected_brand}"
