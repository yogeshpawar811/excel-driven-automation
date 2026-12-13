# Excel-driven hybrid automation

One enabled TestCases row maps to one PyTest case. Nine workbook sheets, allowlisted keywords, synthetic FastAPI, Chromium, HTTP and PostgreSQL. See [user guide](docs/USER_GUIDE.md) and [interview questions](docs/INTERVIEW.md).

## Run locally
Install Python 3.12 dependencies with `pip install -r requirements.lock`, then `playwright install chromium`. Set DATABASE_URL to a disposable PostgreSQL database, run `python -m scripts.init_db`, and start `uvicorn demo_app:app`. In another terminal run:
```sh
python -m scripts.generate_workbook
mkdir -p reports
pytest -n 2 --junitxml=reports/junit.xml --alluredir=reports/allure
python -m scripts.export_results
```
Alternatively run `docker compose run --rm tests`. Compose is provided but not independently executed. CI exports actual XLSX input and results, HTML, JUnit, raw Allure, coverage and failure screenshots when present.

Verified baseline run #7: 150 passed, 98% framework statement coverage, no known dependency vulnerabilities. Later upgrades require separate verification. Unique IDs prevent repeated-run collisions but records accumulate. Use disposable databases. No production authentication, full workbook sandbox, or hash-verified dependency lock. Chromium only.
