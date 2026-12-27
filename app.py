from pathlib import Path
from functools import lru_cache
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from growthledger.model import generate,summarize,experiment
from growthledger.risk import risk_demo
from growthledger.ledger import Ledger
import uuid

app=FastAPI(title='GrowthLedger | fictional banking lab',version='0.1.0')
ROOT=Path(__file__).parent
@lru_cache(maxsize=1)
def dataset(): return generate()
@lru_cache(maxsize=32)
def dashboard(channel='All',region='All'):
    c,t=dataset()
    if channel!='All': c=c[c.channel==channel]
    if region!='All': c=c[c.region==region]
    if c.empty: raise HTTPException(400,'No matching customers')
    t=t[t.id.isin(c.id)]
    return summarize(c,t)
@app.get('/')
def home(): return FileResponse(ROOT/'web'/'index.html')
@app.get('/api/dashboard')
def get_dashboard(channel:str='All',region:str='All'): return dashboard(channel,region)
@lru_cache(maxsize=1)
def risk(): return risk_demo(*dataset())
@app.get('/api/risk')
def get_risk(): return risk()
@app.get('/api/experiment')
def get_experiment(n_a:int=2400,n_b:int=2400,a:int=840,b:int=960):
    try: return experiment(n_a,n_b,a,b)
    except ValueError as e: raise HTTPException(400,str(e))
ledgers={}
@app.post('/api/sandbox')
def create_ledger():
    if len(ledgers)>=1000: raise HTTPException(503,'Sandbox capacity reached; restart demo server')
    ident=uuid.uuid4().hex; ledgers[ident]=Ledger(); return {'session':ident,**ledgers[ident].state()}
class Move(BaseModel):
    source:str='wallet-a'; destination:str='wallet-b'; minor:int=Field(gt=0,le=10000000); kind:str='transfer'
@app.post('/api/sandbox/{session}')
def move(session:str,body:Move):
    ledger=ledgers.get(session)
    if ledger is None: raise HTTPException(404,'Unknown demo session')
    try:
        if body.kind=='deposit': ledger.deposit(body.destination,body.minor)
        elif body.kind=='transfer': ledger.transfer(body.source,body.destination,body.minor)
        else: raise ValueError('Unknown action')
    except ValueError as e: raise HTTPException(400,str(e))
    return ledger.state()
