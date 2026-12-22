Feature: Douglas Parfum Page Filters
  Background:
    Given the user opens the Douglas website
    And the user accepts cookies
    And the user navigates to the "Parfum" page

  Scenario: Parfum page loads with products
    Then products should be displayed

  Scenario Outline: Filter by category shows products with matching brand
    When the user applies the "<filter_category>" filter with value "<filter_value>"
    Then products should be displayed
    And a product with brand "<expected_brand>" should exist

    Examples:
      | filter_category | filter_value        | expected_brand |
      | Produktart      | Eau de Parfum       | Miss Dior      |
      | Marke           | Abercrombie & Fitch | Fierce         |
