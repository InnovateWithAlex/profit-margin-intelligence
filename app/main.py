from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from .model import Scenario, calculate, BASE
app = FastAPI(title='App Studio | Profit & Margin Intelligence',version='2.0.0')
@app.get('/api/baseline')
def baseline(): return BASE.model_dump(mode='json')
@app.post('/api/profit')
def profit(s:Scenario): return calculate(s)
@app.get('/api/sample')
def sample(): return FileResponse(Path(__file__).resolve().parents[1]/'data/baseline.csv',filename='baseline.csv')
app.mount('/', StaticFiles(directory=Path(__file__).resolve().parent/'static',html=True),name='ui')
