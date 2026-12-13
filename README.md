# Excel-driven hybrid automation

One enabled TestCases row maps to one PyTest case. TestSteps defines ordered allowlisted keywords. Synthetic FastAPI application, Chromium UI, HTTP and PostgreSQL tests. CI generates an actual XLSX workbook and exports JUnit, Allure raw results, coverage and Excel results. See [user guide](docs/USER_GUIDE.md) and [100 interview questions](docs/INTERVIEW.md).

Generate workbook: `python -m scripts.generate_workbook`. Install dependencies and Chromium, configure DATABASE_URL, create table `excel_payments(id text primary key, amount integer not null)`, start `uvicorn demo_app:app`, then run `pytest -n 2`. Use a fresh database per run. Dockerfile provided; local Docker execution not verified. No production authentication, arbitrary SQL, official contract testing or full workbook sandbox. Workbook has two input sheets, not the proposed nine-sheet design.
