import pytest
from playwright.sync_api import sync_playwright
from framework.engine import execute
from framework.evidence import execute_with_evidence

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser=p.chromium.launch()
        try:yield browser.new_page()
        finally:browser.close()

@pytest.mark.parametrize("value",["fps","chaps","bacs"])
def test_select(page,value):
    page.set_content('<select id="scheme"><option value="fps">FPS</option><option value="chaps">CHAPS</option><option value="bacs">Bacs</option></select>')
    execute({"steps":[(1,"SELECT","#scheme",value)]},page=page)
    assert page.locator("#scheme").input_value()==value

def test_failure_screenshot(page,tmp_path):
    page.set_content("<p id='result'>Actual</p>")
    case={"id":"failure","steps":[(1,"TEXT","#result","Expected")]}
    with pytest.raises(AssertionError):
        execute_with_evidence(case,"",None,page,None,tmp_path)
    assert (tmp_path/"failure.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")

def test_success_no_screenshot(page,tmp_path):
    page.set_content("<p id='result'>Actual</p>")
    execute_with_evidence({"id":"success","steps":[(1,"TEXT","#result","Actual")]},"",None,page,None,tmp_path)
    assert not list(tmp_path.iterdir())
