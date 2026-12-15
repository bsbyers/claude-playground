"""Raw Trends JSON (data/raw/trends) → data/clean/trends.csv (source, file, term, geo, period, interest). Offline."""
import json, glob, csv, os, datetime as dt
B=str(__import__('pathlib').Path(__file__).resolve().parents[1])
import importlib.util
spec=importlib.util.spec_from_file_location('p',B+'/scripts/pull_trends.py'); p=importlib.util.module_from_spec(spec); spec.loader.exec_module(p)
rows=[]; summ=[]
for name,geo,terms in p.P:
    f=f'{B}/data/raw/trends/{name}.json'
    if not os.path.exists(f): continue
    t=open(f).read(); d=json.loads(t[t.index('{'):])['default']['timelineData']
    dates=[dt.datetime.fromtimestamp(int(x['time']),dt.timezone.utc).date() for x in d]
    gap=(dates[1]-dates[0]).days
    gran='monthly' if gap>=28 else 'weekly'
    stats={}; its=p.items(geo,terms)
    for x,day in zip(d,dates):
        for i,(term,g) in enumerate(its):
            fv=x['formattedValue'][i]
            v=0.5 if fv=='<1' else int(fv)
            rows.append(['google_trends',name,term,g or 'WW',day.isoformat(),v])
            stats.setdefault((term,g or 'WW'),[]).append((day,v))
    for (term,g),l in stats.items():
        pk=max(l,key=lambda z:z[1]); y=[v for dd,v in l if dd.year==2026]
        summ.append((name,gran,term,g or 'WW',pk[0].strftime('%Y-%m'),pk[1],round(sum(y)/len(y),1)))
with open(B+'/data/clean/trends.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['source','file','term','geo','period','interest']); w.writerows(rows)
for s in summ: print(*s,sep=' | ')
