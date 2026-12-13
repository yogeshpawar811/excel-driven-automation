import os
import psycopg
from fastapi import FastAPI,HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel,StrictInt
app=FastAPI()
class Payment(BaseModel):
    id:str
    amount:StrictInt
@app.get("/health")
def health():return {"status":"ok"}
@app.post("/payments",status_code=201)
def payment(p:Payment):
    if not 0<p.amount<=100000:raise HTTPException(422,"invalid amount")
    with psycopg.connect(os.environ["DATABASE_URL"]) as c:
        c.execute("INSERT INTO excel_payments VALUES (%s,%s)",(p.id,p.amount))
    return p
@app.get("/",response_class=HTMLResponse)
def home():
    return """<input id="name"><button id="go" onclick="document.getElementById('result').textContent='Welcome '+document.getElementById('name').value">Login demo</button><p id="result"></p>"""

@app.get("/payments/{id}")
def get_payment(id:str):
    with psycopg.connect(os.environ["DATABASE_URL"]) as c:
        row=c.execute("SELECT amount FROM excel_payments WHERE id=%s",(id,)).fetchone()
    if row is None:raise HTTPException(404,"not found")
    return {"id":id,"amount":row[0]}
@app.put("/payments/{id}")
@app.patch("/payments/{id}")
def update_payment(id:str,p:Payment):
    if p.id!=id or not 0<p.amount<=100000:raise HTTPException(422,"invalid payment")
    with psycopg.connect(os.environ["DATABASE_URL"]) as c:
        if not c.execute("UPDATE excel_payments SET amount=%s WHERE id=%s",(p.amount,id)).rowcount:raise HTTPException(404,"not found")
    return p
@app.delete("/payments/{id}",status_code=204)
def delete_payment(id:str):
    with psycopg.connect(os.environ["DATABASE_URL"]) as c:
        if not c.execute("DELETE FROM excel_payments WHERE id=%s",(id,)).rowcount:raise HTTPException(404,"not found")
