from xml.etree import ElementTree as ET
from openpyxl import Workbook
from pathlib import Path
p=Path("reports/junit.xml")
if p.exists():
    w=Workbook();s=w.active;s.title="Results";s.append(["Case","Status","Seconds"])
    for t in ET.parse(p).iter("testcase"):
        status="Failed" if t.find("failure") is not None or t.find("error") is not None else "Skipped" if t.find("skipped") is not None else "Passed"
        s.append([t.get("name"),status,float(t.get("time","0"))])
    w.save("reports/Results.xlsx")
