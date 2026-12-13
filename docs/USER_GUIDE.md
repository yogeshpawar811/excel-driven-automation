# Workbook guide

Generate with `python -m scripts.generate_workbook`. TestCases contains one row per case; TestSteps contains ordered keyword rows. Run=Yes selects a case. Dollar-prefixed cells resolve previously stored variables. URLs must be relative to the configured demo host. DB supports only the named parameterized payment_amount query. No arbitrary code or SQL. UI greeting is synthetic, not authentication. The workbook is generated, not checked in as binary. Run CI to retrieve workbook and reports.
