"""Google Trends (web endpoints; pytrends was refused with HTTP 429): one request per comparison, monthly 2018-01 → 2026-12.
Raw JSON → data/raw/trends/<name>.json; clean with clean_trends.py → data/clean/trends.csv. Generic User-Agent, no personal data."""
import sys, os, json, time, csv, re
import requests
BASE = str(__import__('pathlib').Path(__file__).resolve().parents[1])
RAW = BASE + '/data/raw/trends'
CA = '/root/.ccr/ca-bundle.crt'
UA = 'Mozilla/5.0 (X11; Linux x86_64) research-client/0.1'
TF = '2018-01-01 2026-12-14'
P = [
 ('us_agent_vs_sov','US',['agentic AI','AI agent','sovereign AI','digital sovereignty','high agency']),
 ('ww_agent_vs_sov','',['agentic AI','AI agent','sovereign AI','digital sovereignty','self-sovereign']),
 ('de_terms','DE',['KI-Agent','agentische KI','digitale Souveränität','souveräne KI','Selbstbestimmung']),
 ('fr_terms','FR',['agent IA','IA agentique','souveraineté numérique','IA souveraine','autodétermination']),
 ('ch_terms','CH',['digitale Souveränität','souveraineté numérique','KI-Agent','agent IA','Selbstbestimmung']),
 ('us_crypto_vs_ai','US',['sovereign individual','self-sovereign identity','sovereign AI','sovereign cloud']),
 ('ww_sov_senses','',['food sovereignty','energy sovereignty','sovereign debt','sovereign citizen','digital sovereignty']),
 ('ww_agency_senses','',['human agency','sense of agency','agentic AI','bodily autonomy','strategic autonomy']),
 ('de_sov_senses','DE',['Ernährungssouveränität','Energiesouveränität','digitale Souveränität','Souveränität','Selbstbestimmung']),
 ('fr_sov_senses','FR',['souveraineté alimentaire','souveraineté énergétique','souveraineté numérique','souveraineté','autonomie stratégique']),
 ('ww_plain','',['sovereignty','agency','autonomy','agentic','sovereign']),
]
s = requests.Session()
s.verify = CA
s.headers['User-Agent'] = UA
def strip(t): 
    return json.loads(t[t.index('{'):] if t.lstrip().startswith(")]}'") else t)
def init():
    r = s.get('https://trends.google.com/?geo=US', timeout=30); print('init', r.status_code, list(s.cookies.keys()), flush=True)
    return r.status_code
def fetch(name, geo, terms):
    req = {'comparisonItem':[{'keyword':k,'geo':geo,'time':TF} for k in terms],'category':0,'property':''}
    r = s.get('https://trends.google.com/trends/api/explore', params={'hl':'en-US','tz':0,'req':json.dumps(req,separators=(',',':'))}, timeout=30)
    if r.status_code != 200: raise RuntimeError('explore HTTP %d'%r.status_code)
    ex = strip(r.text)
    w = [w for w in ex['widgets'] if w['id']=='TIMESERIES'][0]
    time.sleep(3)
    r = s.get('https://trends.google.com/trends/api/widgetdata/multiline', params={'hl':'en-US','tz':0,'req':json.dumps(w['request'],separators=(',',':')),'token':w['token']}, timeout=30)
    if r.status_code != 200: raise RuntimeError('multiline HTTP %d'%r.status_code)
    open(f'{RAW}/{name}.json','w').write(r.text)
    return r.text
if __name__=='__main__':
    only = sys.argv[1:]
    delays=[60,120,300,600]
    init()
    for name,geo,terms in P:
        if only and name not in only: continue
        if os.path.exists(f'{RAW}/{name}.json'): continue
        for a in range(5):
            try:
                fetch(name,geo,terms); print('OK',name,flush=True); break
            except Exception as e:
                print('FAIL',name,a,e,flush=True)
                if a==4: break
                time.sleep(delays[a]); init()
        time.sleep(25)
