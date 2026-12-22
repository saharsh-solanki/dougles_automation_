# Douglas.de Test Automation Framework

Automated test suite for [douglas.de](https://www.douglas.de/de) built with **Playwright + Python** using the **Page Object Model** pattern.

## Tech Stack

- **Language:** Python 3.10+
- **Test Framework:** Pytest
- **Browser Automation:** Playwright
- **Reporting:** Allure + Playwright HTML Reports
- **Containerization:** Docker
- **CI/CD:** GitHub Actions

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/saharsh-solanki/dougle_automation_framework.git
cd dougle_automation_framework
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows
```

### 3. Install dependencies

**Option A** — using requirements.txt (simple):

```bash
pip install -r requirements.txt
```

**Option B** — using pyproject.toml (modern, also installs the project as a package):

```bash
pip install -e .
```

> Both install the same packages. Option B additionally registers the project itself,
> which makes imports cleaner. Use whichever you prefer.

### 4. Install Playwright browsers

```bash
playwright install
```

This downloads Chromium, Firefox, and WebKit browsers that Playwright uses for testing.

### 5. Set up environment variables

```bash
cp .env.example .env
```

Edit `.env` if you need to change any default values (base URL, timeouts, etc.).

## Project Structure

```
dougle_automation_framework/
├── pages/                  # Page Object Model classes
│   ├── __init__.py
│   ├── base_page.py        # Shared helper methods (click, wait, scroll)
│   ├── home_page.py        # Homepage: cookie consent + navigation
│   └── parfum_page.py      # Parfum page: filters + product listing
├── tests/                  # Test cases
│   ├── __init__.py
│   └── test_parfum_filters.py  # Data-driven filter validation tests
├── test_data/              # Test data for data-driven testing
│   ├── __init__.py
│   └── filter_scenarios.json   # Filter combinations (positive + negative)
├── conftest.py             # Pytest fixtures (browser setup, screenshots)
├── pyproject.toml          # Project config (dependencies, pytest, formatters)
├── requirements.txt        # Dependencies (for pip / Docker compatibility)
├── .env.example            # Environment config template
├── .gitignore              # Git ignore rules
├── Dockerfile              # Container setup
└── docker-compose.yml      # Run tests in Docker
```

## Running Tests

### Run all tests

```bash
pytest
```

### Run with a specific browser

```bash
pytest --browser chromium
pytest --browser firefox
pytest --browser webkit
```

### Run only positive or negative tests

```bash
pytest -m positive
pytest -m negative
```

### Run with Allure reporting

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

### Run in headed mode (see the browser)

Set `HEADLESS=false` in your `.env` file, then run normally.

## Design Decisions

- **Page Object Model (POM):** Separates page interactions from test logic. If a UI element changes, only the page class needs updating — not every test.
- **Data-driven testing:** Test scenarios live in JSON files, not hardcoded in test code. Adding a new scenario requires zero code changes.
- **No hardcoded values:** All configurable values (URLs, timeouts, viewport) come from `.env`.
- **Cross-browser support:** Same tests run on Chromium, Firefox, and WebKit via a single CLI flag.
- **Screenshot on failure:** Automatic screenshot capture when a test fails, attached to the Allure report for debugging.
