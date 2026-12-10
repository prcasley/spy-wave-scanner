import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__))
ROOT=_os.path.abspath(HERE+"/../..")
import subprocess, json, re, sys, collections, datetime as dt
import pandas as pd
SP=HERE+'/data/'
# 1. stitch candles from every published cockpit
revs=subprocess.check_output(['git','log','--reverse','--format=%H','origin/main','--','docs/patterns/index.html'],text=True).split()
bars=collections.defaultdict(dict)
for h in revs:
    s=subprocess.run(['git','show',f'{h}:docs/patterns/index.html'],capture_output=True,text=True).stdout
    m=re.search(r'(?:const|var|let)\s+D\s*=\s*(\{"[^\n]{1000,})',s)
    if not m: continue
    try: d,_=json.JSONDecoder().raw_decode(m.group(1))
    except Exception: continue
    for c in d.get('charts',[]):
        b=bars[(c['ticker'],c['tf'])]
        last=c['candles'][-1][0]
        for k in c['candles']:
            # the final bar of a snapshot may be incomplete: let later snapshots overwrite it
            b[k[0]]=k[1:5]
print('commits',len(revs),'series',len(bars))
sig=json.load(open(SP+'signals_all.json'))
HOLD={'1h':14,'1d':20,'1wk':26}
rows=[];nomatch=0
for s in sig:
    b=bars.get((s['ticker'],s['tf']))
    if not b: nomatch+=1; continue
    ts=sorted(b)
    t=int(pd.Timestamp(s['signal_time'][:19]).timestamp()) if s['market']=='stocks' else None
    if t is None:
        t=int(pd.Timestamp(s['signal_time']).tz_convert('UTC').timestamp()) if pd.Timestamp(s['signal_time']).tzinfo else int(pd.Timestamp(s['signal_time']).timestamp())
    if t not in b:
        nomatch+=1; continue
    i=ts.index(t); d=1 if s['direction']=='long' else -1
    out='pending'; R=None; exitp=None; held=0
    if i+1<len(ts):
        entry=b[ts[i+1]][0]; risk=abs(entry-s['stop'])
        ok = risk>0 and ((d==1 and s['stop']<entry<s['target']) or (d==-1 and s['target']<entry<s['stop']))
        if not ok: out='invalid'
        else:
            end=min(len(ts)-1,i+HOLD[s['tf']])
            for j in range(i+1,end+1):
                o,hh,ll,c=b[ts[j]]; held=j-i
                hs = ll<=s['stop'] if d==1 else hh>=s['stop']
                ht = hh>=s['target'] if d==1 else ll<=s['target']
                if hs: out,exitp='stop',s['stop']; break
                if ht: out,exitp='target',s['target']; break
            else:
                exitp=b[ts[end]][3]; out='timeout' if end==i+HOLD[s['tf']] else 'open'
            R=d*(exitp-entry)/risk
        rows.append({**{k:s[k] for k in('id','ticker','market','tf','pattern','direction','signal_time','stop','target','verdict','grade','published','commit','hist_expectancy_R')},'entry':entry,'exit':exitp,'outcome':out,'R':R,'bars':held})
    else:
        rows.append({**{k:s[k] for k in('id','ticker','market','tf','pattern','direction','signal_time','stop','target','verdict','grade','published','commit','hist_expectancy_R')},'entry':None,'exit':None,'outcome':'pending','R':None,'bars':0})
df=pd.DataFrame(rows); df.to_csv(SP+'ledger.csv',index=False)
print('scored',len(df),'nomatch',nomatch); print(df.outcome.value_counts().to_dict())
done=df[df.outcome.isin(['target','stop','timeout'])]
def agg(g): return pd.Series(dict(n=len(g),win=round(100*(g.outcome=='target').mean(),1),pos=round(100*(g.R>0).mean(),1),avgR=round(g.R.mean(),3),totR=round(g.R.sum(),1)))
print(done.groupby('verdict').apply(agg)); print(done.groupby(['tf','verdict']).apply(agg)); print(done.groupby(['market','direction']).apply(agg))
print(done.groupby('grade').apply(agg))
