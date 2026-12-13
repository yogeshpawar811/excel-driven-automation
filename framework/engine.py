import json
import re
from openpyxl import load_workbook
from urllib.parse import urlsplit

HEADERS={"TestCases":("id","name","run"),"TestSteps":("id","order","keyword","target","value")}
KEYWORDS={"SET","EQUALS","CONTAINS","GET","POST","STATUS","JSON","OPEN","FILL","CLICK","TEXT","DB"}
def read(path):
    w=load_workbook(path,read_only=True,data_only=False)
    try:
        data={}
        for sheet,headers in HEADERS.items():
            rows=iter(w[sheet].values)
            if tuple(next(rows))!=headers: raise ValueError("invalid headers")
            data[sheet]=list(rows)
        cases={}
        for id,name,run in data["TestCases"]:
            if not isinstance(id,str) or not re.fullmatch(r"[A-Za-z0-9_-]+",id) or id in cases or not name or run not in ("Yes","No"):raise ValueError("invalid case")
            cases[id]={"id":id,"name":name,"run":run,"steps":[]}
        for id,order,keyword,target,value in data["TestSteps"]:
            if id not in cases or type(order)!=int or order<1 or keyword not in KEYWORDS:raise ValueError("invalid step")
            if any(isinstance(x,str) and x.startswith("=") for x in (target,value)):raise ValueError("formula forbidden")
            cases[id]["steps"].append((order,keyword,target,value))
        for c in cases.values():
            c["steps"].sort(key=lambda x:x[0])
            if not c["steps"] or [s[0] for s in c["steps"]]!=list(range(1,len(c["steps"])+1)):raise ValueError("invalid order")
        return [c for c in cases.values() if c["run"]=="Yes"]
    finally:w.close()
def resolve(value,variables):
    if isinstance(value,str) and value.startswith("$"):
        return variables[value[1:]]
    return value
def relative(base,target):
    if not isinstance(target,str) or not target.startswith("/") or target.startswith("//") or "\\" in target or urlsplit(target).netloc:raise ValueError("invalid relative URL")
    return base+target
def execute(case,base="",session=None,page=None,db=None):
    variables={};response=None
    for _,k,t,v in case["steps"]:
        t=resolve(t,variables);v=resolve(v,variables)
        if k=="SET":variables[t]=v
        elif k=="EQUALS":assert t==v
        elif k=="CONTAINS":assert v in t
        elif k in ("GET","POST"):
            response=session.request(k,relative(base,t),json=json.loads(v) if k=="POST" else None,timeout=5,allow_redirects=False)
        elif k=="STATUS":assert response.status_code==v
        elif k=="JSON":variables[t]=response.json()[v]
        elif k=="OPEN":page.goto(relative(base,t))
        elif k=="FILL":page.locator(t).fill(str(v))
        elif k=="CLICK":page.locator(t).click()
        elif k=="TEXT":assert v in page.locator(t).inner_text()
        elif k=="DB":
            if t!="payment_amount":raise ValueError("unknown query")
            variables["db_amount"]=db.execute("SELECT amount FROM excel_payments WHERE id=%s",(v,)).fetchone()[0]
        else:raise ValueError("unknown keyword")
    return variables
