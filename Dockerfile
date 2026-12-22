FROM mcr.microsoft.com/playwright/python:v1.66.1-jammy

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-m", "pytest", "tests/", "--browser", "firefox"]
