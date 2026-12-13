from openpyxl import Workbook
from pathlib import Path
def generate(path):
    w=Workbook();c=w.active;c.title="TestCases";c.append(["id","name","run"])
    s=w.create_sheet("TestSteps");s.append(["id","order","keyword","target","value"])
    for name,rows in {"TestData":[("greeting","Welcome")],"Locators":[("name","#name"),("go","#go"),("result","#result")],"Endpoints":[("payments","/payments"),("home","/"),("health","/health")],"Environments":[("local","http://127.0.0.1:8000"),("qa","http://127.0.0.1:8000")],"Assertions":[("created",201),("invalid",422)],"Results":[],"Dashboard":[]}.items():
        sh=w.create_sheet(name);sh.append(["Case","Status","Seconds"] if name=="Results" else ["Metric","Value"] if name=="Dashboard" else ["key","value"])
        for row in rows:sh.append(row)
    def add(id,name,steps):
        c.append([id,name,"Yes"])
        for i,(k,t,v) in enumerate(steps,1):s.append([id,i,k,t,v])
    for i in range(1,51):
        add(f"VAR{i}","Integer variable assertion",[("SET","amount",i),("EQUALS","$amount",i)])
    for i in range(1,31):
        add(f"UI{i}","UI greeting",[("OPEN","$Endpoints:home",None),("FILL","$Locators:name",f"Customer {i}"),("CLICK","$Locators:go",None),("TEXT","$Locators:result",f"Welcome Customer {i}")])
    for i in range(1,31):
        add(f"API{i}","Reject invalid amount",[("POST","$Endpoints:payments",'{"id":"invalid","amount":'+str(-i)+'}'),("STATUS",None,"$Assertions:invalid")])
    for i in range(1,21):
        add(f"DB{i}","Persist payment",[("POST","$Endpoints:payments",'{"id":"@unique_id@","amount":'+str(i)+'}'),("STATUS",None,"$Assertions:created"),("JSON","payment_id","id"),("DB","payment_amount","$payment_id"),("EQUALS","$db_amount",i)])
    add("CRUD","Create update read delete",[("POST","$Endpoints:payments",'{"id":"@unique_id@","amount":1}'),("STATUS",None,201),("PUT","/payments/@unique_id@",'{"id":"@unique_id@","amount":2}'),("STATUS",None,200),("PATCH","/payments/@unique_id@",'{"id":"@unique_id@","amount":3}'),("STATUS",None,200),("GET","/payments/@unique_id@",None),("STATUS",None,200),("SCHEMA",None,'{"type":"object","required":["id","amount"],"properties":{"amount":{"const":3}}}'),("DELETE","/payments/@unique_id@",None),("STATUS",None,204),("GET","/payments/@unique_id@",None),("STATUS",None,404)])
    add("VISIBLE","Visible input",[("OPEN","$Endpoints:home",None),("VISIBLE","$Locators:name",None)])
    add("UUID","Generated variable",[("UUID","id",None),("MATCH","$id","[0-9a-f]{32}")])
    Path(path).parent.mkdir(parents=True,exist_ok=True);w.save(path)
if __name__=="__main__":generate("workbooks/Automation_TestCases.xlsx")
