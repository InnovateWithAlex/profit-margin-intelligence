import itertools
from decimal import Decimal
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.model import calculate, Scenario, BASE
client=TestClient(app)
@pytest.mark.parametrize('p,v,c,f',itertools.product([0,5999,6000,6001,9000,10000,12345],[0,1000,1334],[6000,5500],[0,2500000]))
def test_integer_oracle(p,v,c,f):
    s=Scenario(price=Decimal(p)/100,volume=v,variable_cost=Decimal(c)/100,fixed_cost=Decimal(f)/100)
    d=calculate(s); a=d['active']; unit=p-c; profit=unit*v-f
    assert a['revenue']*100==p*v and a['variable']*100==c*v
    assert a['contribution']*100==unit*v and a['profit']*100==profit
    assert a['margin']==(None if p*v==0 else Decimal(profit)/Decimal(p*v)*100)
    if unit<=0: assert d['required_volume'] is None and d['additional_units'] is None
    else:
        target=1500000+f; expected=(target+unit-1)//unit
        assert d['required_volume']==expected and d['additional_units']==max(0,expected-v)
        assert unit*expected-f>=1500000 and unit*(expected-1)-f<1500000
        assert d['volume_change_pct']==Decimal(expected-1000)/1000*100
@pytest.mark.parametrize('patch',[{'price':-1},{'volume':-1},{'volume':1.1},{'volume':True},{'price':'NaN'},{'price':'1.001'},{'fixed_cost':-1},{'variable_cost':-1},{'volume':1000001},{'price':10001},{'extra':1}])
def test_invalid(patch):
    r=client.post('/api/profit',json=BASE.model_dump(mode='json')|patch); assert r.status_code==422

def test_baseline_and_discount():
    assert calculate(BASE)['active']['profit']==15000
    r=client.post('/api/profit',json=BASE.model_dump(mode='json')|{'price':90}).json()
    assert Decimal(str(r['active']['profit']))==5000 and r['required_volume']==1334
    r=client.post('/api/profit',json=BASE.model_dump(mode='json')|{'price':90,'volume':1334}).json()
    assert Decimal(str(r['active']['profit']))==15020

def test_static():
    assert client.get('/').status_code==200 and client.get('/profit/main.js').status_code==200
    assert client.get('/api/sample').status_code==200
