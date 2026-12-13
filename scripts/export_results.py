from xml.etree import ElementTree as ET
from openpyxl import load_workbook
from pathlib import Path
from html import escape
from collections import Counter
p=Path("reports/junit.xml")
if p.exists():
    w=load_workbook("workbooks/Automation_TestCases.xlsx");s=w["Results"];counts=Counter();rows=[]
    for t in ET.parse(p).iter("testcase"):
        status="Failed" if t.find("failure") is not None or t.find("error") is not None else "Skipped" if t.find("skipped") is not None else "Passed"
        name=t.get("name","");duration=float(t.get("time","0"));counts[status]+=1
        s.append(["'"+name if name.startswith(("=","+","-","@")) else name,status,duration])
        rows.append(f"<tr><td>{escape(name)}</td><td>{status}</td><td>{duration:.3f}</td></tr>")
    for key in ("Passed","Failed","Skipped"):w["Dashboard"].append([key,counts[key]])
    w.save("reports/Results.xlsx")
    Path("reports/index.html").write_text("<!doctype html><meta charset=utf-8><title>Excel results</title><h1>Regression results</h1><p>"+escape(str(dict(counts)))+"</p><table border=1><tr><th>Case</th><th>Status</th><th>Seconds</th></tr>"+"".join(rows)+"</table>",encoding="utf-8")
