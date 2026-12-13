import os
import pytest
import requests
import psycopg
from playwright.sync_api import sync_playwright
from framework.engine import read,execute,relative
from scripts.generate_workbook import generate
from pathlib import Path
PATH=Path("workbooks/Automation_TestCases.xlsx")
if not PATH.exists():generate(PATH)
CASES=read(PATH)
@pytest.mark.parametrize("case",CASES,ids=[c["id"] for c in CASES])
def test_excel(case):
    base=os.getenv("BASE_URL","")
    with requests.Session() as session:
        if any(x[1] in {"OPEN","FILL","CLICK","TEXT","VISIBLE","SELECT"} for x in case["steps"]):
            with sync_playwright() as p:
                browser=p.chromium.launch()
                try:
                    page=browser.new_page()
                    try:execute(case,base,session,page)
                    except Exception:
                        Path("reports/screenshots").mkdir(parents=True,exist_ok=True)
                        page.screenshot(path=f"reports/screenshots/{case['id']}.png")
                        raise
                finally:browser.close()
        elif any(x[1]=="DB" for x in case["steps"]):
            with psycopg.connect(os.environ["DATABASE_URL"]) as db:execute(case,base,session,db=db)
        else:execute(case,base,session)
@pytest.mark.parametrize("target",["https://example.com","//example.com","relative","/\\example.com","",None])
def test_url_restriction(target):
    with pytest.raises(ValueError):relative("http://localhost",target)
@pytest.mark.parametrize("keyword",["EXEC","SHELL","EVAL","SQL","UNKNOWN"])
def test_unknown_keyword(tmp_path,keyword):
    from openpyxl import load_workbook
    path=tmp_path/"bad.xlsx";generate(path);w=load_workbook(path);w["TestSteps"]["C2"]=keyword;w.save(path)
    with pytest.raises(ValueError):read(path)
@pytest.mark.parametrize("order",[0,-1,2,99])
def test_bad_order(tmp_path,order):
    from openpyxl import load_workbook
    path=tmp_path/"bad.xlsx";generate(path);w=load_workbook(path);w["TestSteps"]["B2"]=order;w.save(path)
    with pytest.raises(ValueError):read(path)
@pytest.mark.parametrize("value",["=1+1","=SUM(1,2)","=NOW()","=A1","=TRUE()"])
def test_formula(tmp_path,value):
    from openpyxl import load_workbook
    path=tmp_path/"bad.xlsx";generate(path);w=load_workbook(path);w["TestSteps"]["E2"]=value;w.save(path)
    with pytest.raises(ValueError):read(path)
