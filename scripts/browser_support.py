"""Normal HTTP operation or explicit in-process test bridge for restricted runners."""
from pathlib import Path
import os,re,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
def open_app(page):
    if not os.environ.get('APP_IN_PROCESS'):
        page.goto(os.environ.get('APP_URL','http://127.0.0.1:8766'));return
    from fastapi.testclient import TestClient
    from app.main import app
    client=TestClient(app)
    def request(source,url,method,body):
        if not url.startswith('/api/'): raise ValueError('Only app API paths allowed')
        r=client.request(method,url,content=body,headers={'Content-Type':'application/json'})
        return {'status':r.status_code,'body':r.text}
    page.expose_binding('localApi',request)
    static=ROOT/'app/static';css='\n'.join((static/f).read_text() for f in ['engine/theme.css','profit.css'])
    js='\n'.join(re.sub(r'^import .*?;\s*','',(static/f).read_text(),flags=re.M).replace('export ','') for f in ['engine/ui.js','engine/compare.js','profit/main.js'])
    page.set_content('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>'+css+'</style></head><body><main id="app"></main></body></html>')
    page.evaluate('''() => {window.fetch=async (url,o={})=>{const r=await window.localApi(url,o.method||'GET',o.body||null);return new Response(r.body,{status:r.status,headers:{'Content-Type':'application/json'}});};}''')
    page.add_script_tag(content=js)
def launch(p):
    exe=os.environ.get('CHROMIUM_PATH');return p.chromium.launch(**({'executable_path':exe} if exe else {}),args=['--no-sandbox'] if exe else [])
def ready(page,profit=None):
    page.wait_for_function('''p=>document.body.dataset.ready==='true'&&(p===null||Number(document.body.dataset.profit)===p)''',arg=profit)
    page.wait_for_timeout(450)
