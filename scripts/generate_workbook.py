from openpyxl import Workbook
from pathlib import Path
def generate(path):
    w=Workbook();c=w.active;c.title="TestCases";c.append(["id","name","run"])
    s=w.create_sheet("TestSteps");s.append(["id","order","keyword","target","value"])
    def add(id,name,steps):
        c.append([id,name,"Yes"])
        for i,(k,t,v) in enumerate(steps,1):s.append([id,i,k,t,v])
    for i in range(1,51):
        add(f"VAR{i}","Integer variable assertion",[("SET","amount",i),("EQUALS","$amount",i)])
    for i in range(1,31):
        add(f"UI{i}","UI greeting",[("OPEN","/",None),("FILL","#name",f"Customer {i}"),("CLICK","#go",None),("TEXT","#result",f"Welcome Customer {i}")])
    for i in range(1,31):
        add(f"API{i}","Reject invalid amount",[("POST","/payments",'{"id":"invalid","amount":'+str(-i)+'}'),("STATUS",None,422)])
    for i in range(1,21):
        add(f"DB{i}","Persist payment",[("POST","/payments",'{"id":"excel-'+str(i)+'","amount":'+str(i)+'}'),("STATUS",None,201),("JSON","payment_id","id"),("DB","payment_amount","$payment_id"),("EQUALS","$db_amount",i)])
    Path(path).parent.mkdir(parents=True,exist_ok=True);w.save(path)
if __name__=="__main__":generate("workbooks/Automation_TestCases.xlsx")
