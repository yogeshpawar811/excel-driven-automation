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
