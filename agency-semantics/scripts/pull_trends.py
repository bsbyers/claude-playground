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
 # Per-item geo: entry = (name, None, [(term, geo), ...]); one request, one shared 0-100 scale. Time window TF2 (weekly).
 ('xc_agentic_loan',None,[('agentic AI',g) for g in ['US','DE','FR','IT','CH']]),
 ('xc_agentic_native',None,[('agentic AI','US'),('agentische KI','DE'),('IA agentique','FR'),('IA agentica','IT'),('KI-Agent','DE')]),
 ('it_terms','IT',['agente IA','agenti AI','IA agentica','sovranità digitale','agentic AI']),
 ('xc_agency_plain',None,[('agency','US'),('Handlungsfähigkeit','DE'),('agentivité','FR'),('agentività','IT'),('high agency','US')]),
 ('xc_gen_loan',None,[('generative AI',g) for g in ['US','DE','FR','IT','CH']]),
 ('xc_gen_native',None,[('generative AI','US'),('generative KI','DE'),('IA générative','FR'),('IA generativa','IT'),('agentic AI','US')]),
 ('xc_llm',None,[('ChatGPT',g) for g in ['US','DE','FR','IT','CH']]),
 # Round 9: bare adjective vs "agentic AI", per country on one scale, and the bare loanword across countries
 ('us_agentic_split','US',['agentic','agentic AI','AI agent','agency','high agency']),
 ('de_agentic_split','DE',['agentic','agentic AI','agentisch','agentische KI','KI-Agent']),
 ('fr_agentic_split','FR',['agentic','agentic AI','agentique','IA agentique','agent IA']),
 ('it_agentic_split','IT',['agentic','agentic AI','agentico','IA agentica','agente IA']),
 ('ch_agentic_split','CH',['agentic','agentic AI','agentisch','agentique','KI-Agent']),
 ('xc_agentic_bare',None,[('agentic',g) for g in ['US','DE','FR','IT','CH']]),
]
TF2 = '2022-01-01 2026-12-14'
TIMES = {n:TF2 for n in ('us_agentic_split','de_agentic_split','fr_agentic_split','it_agentic_split','ch_agentic_split','xc_agentic_bare','xc_agentic_loan','xc_agentic_native','it_terms','xc_agency_plain','xc_gen_loan','xc_gen_native','xc_llm')}
def items(geo, terms):
    """Normalise a payload to [(term, geo)]: legacy entries share one geo; new ones list (term, geo) pairs."""
    return [t if isinstance(t, tuple) else (t, geo) for t in terms]
s = requests.Session()
s.verify = CA
s.headers['User-Agent'] = UA
def strip(t): 
    return json.loads(t[t.index('{'):] if t.lstrip().startswith(")]}'") else t)
def init():
    r = s.get('https://trends.google.com/?geo=US', timeout=30); print('init', r.status_code, list(s.cookies.keys()), flush=True)
    return r.status_code
def fetch(name, geo, terms):
    req = {'comparisonItem':[{'keyword':k,'geo':g,'time':TIMES.get(name,TF)} for k,g in items(geo,terms)],'category':0,'property':''}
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
