# Douglas.de Test Automation Framework

Automated test suite for [douglas.de](https://www.douglas.de/de) built with **Playwright + Python** using **Page Object Model** and **BDD (Gherkin)**.

## Tech Stack

- **Language:** Python 3.10+
- **Test Framework:** Pytest + pytest-bdd
- **Browser Automation:** Playwright (Firefox)
- **BDD:** Gherkin feature files
- **Reporting:** Allure + pytest-html + screenshot on failure
- **Containerization:** Docker
- **CI/CD:** GitHub Actions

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

```bash
pip install -r requirements.txt
```

### 4. Install Playwright browsers

```bash
playwright install
```

### 5. Set up environment variables

```bash
cp .env.example .env
```

## Project Structure

```
dougle_automation_framework/
├── pages/                      # Page Object Model classes
│   ├── base_page.py            # Shared helper methods (click, wait, scroll)
│   ├── home_page.py            # Homepage: cookie consent + navigation
│   └── parfum_page.py          # Parfum page: filters + product listing
├── features/                   # BDD Gherkin feature files
│   └── parfum_filters.feature  # Filter test scenarios
├── tests/                      # BDD step definitions
│   └── test_parfum_filters.py  # Step implementations
├── conftest.py                 # Pytest fixtures (browser, pages, screenshots)
├── pyproject.toml              # Project config (dependencies, pytest settings)
├── requirements.txt            # Dependencies
├── Dockerfile                  # Container setup
├── .github/workflows/tests.yml # CI pipeline
├── .env.example                # Environment config template
└── .gitignore                  # Git ignore rules
```

## Running Tests

### Run all tests

```bash
python -m pytest tests/ -v -s
```

### Run a specific scenario

```bash
python -m pytest tests/ -k "Parfum page loads" -v -s
```

### Run in headless mode

```bash
HEADLESS=true python -m pytest tests/ -v
```

## Reports

### pytest-html report

Generated automatically after each run:

```bash
open reports/report.html
```

### Allure report

Install Allure CLI first:

```bash
brew install allure
```

Then after running tests:

```bash
allure serve allure-results
```

### Failure screenshots

Saved automatically to `screenshots/` when a test fails.

## Docker

### Build and run

```bash
docker build -t douglas-tests .
docker run --rm \
  -v $(pwd)/allure-results:/app/allure-results \
  -v $(pwd)/reports:/app/reports \
  -v $(pwd)/screenshots:/app/screenshots \
  -e HEADLESS=true \
  douglas-tests
```

## CI/CD

Tests run automatically on push/PR to `main` via GitHub Actions. Reports and screenshots are uploaded as artifacts.

## Design Decisions

- **Page Object Model (POM):** Separates page interactions from test logic. If a UI element changes, only the page class needs updating.
- **BDD with Gherkin:** Test scenarios are written in plain English in `.feature` files, making them readable by non-technical stakeholders.
- **Firefox browser:** Douglas.de blocks Chromium-based automation (bot detection). Firefox works without issues.
- **No hardcoded values:** All configurable values (URLs, timeouts, viewport) come from `.env`.
- **Screenshot on failure:** Automatic full-page screenshot capture attached to the Allure report for debugging.
