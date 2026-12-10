import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__))
ROOT=_os.path.abspath(HERE+"/../..")
import json, pandas as pd
SP=HERE+"/data/"
feed=json.load(open(ROOT+"/docs/patterns/latest.json"))
CH={(c["ticker"],c["tf"]):c for c in json.load(open(SP+"charts.json"))}
led=pd.read_csv(SP+"ledger.csv")
def regime(t):
    ca=CH[(t,"1d")]["candles"]; cl=pd.Series([k[4] for k in ca]); ma=cl.rolling(50).mean()
    d=[pd.Timestamp(k[0],unit="s").strftime("%Y-%m-%d") for k in ca]
    return dict(t=t,close=round(cl.iloc[-1],2),ma=round(ma.iloc[-1],2),gap=round(100*(cl.iloc[-1]/ma.iloc[-1]-1),1),above=bool(cl.iloc[-1]>ma.iloc[-1]),
                wk=round(100*(cl.iloc[-1]/cl.iloc[-6]-1),1),pts=[[d[i],round(cl[i],2),None if pd.isna(ma[i]) else round(ma[i],2)] for i in range(len(ca)-110,len(ca))])
RK={"Confirmed":0,"Promising":1,"Watchlist only":2,"Costs kill it":3,"Faded out-of-sample":4,"No edge":5,"Too few trades":6}
sig=sorted(feed["signals"],key=lambda s:(RK.get(s["verdict"],9),{"1wk":0,"1d":1,"1h":2}[s["tf"]],-(s.get("hist_expectancy_R") or 0)))
vc=pd.Series([s["verdict"] for s in sig]).value_counts().to_dict()
def chart(s):
    c=CH.get((s["ticker"],s["tf"]));
    if not c: return None
    ca=c["candles"]; t=int(pd.Timestamp(s["signal_time"][:19]).timestamp()); idx={k[0]:i for i,k in enumerate(ca)}
    if t not in idx: return None
    i=idx[t]; a=max(0,i-34); entry=ca[i+1][1] if i+1<len(ca) else s["signal_close"]
    return dict(candles=[k[1:5] for k in ca[a:]]+[[None]*4]*6,i=i-a,stop=s["stop"],tgt=s["target"],entry=entry,held=len(ca)-1-i+5)
picks=[]
for s in sig:
    if s["market"]!="stocks" or s["tf"]=="1h": continue
    c=chart(s)
    if c and not any(p["ticker"]==s["ticker"] for p in picks): picks.append({**s,"chart":c})
    if len(picks)==4: break
done=led[led.outcome.isin(["target","stop","timeout"])].copy(); mx=done.signal_time.str[:10].max()
wk=done[done.signal_time.str[:10]>=(pd.Timestamp(mx)-pd.Timedelta(days=7)).strftime("%Y-%m-%d")]
agg=lambda x:dict(n=int(len(x)),win=round(100*(x.outcome=="target").mean()),R=round(x.R.mean(),2),tot=round(x.R.sum(),1))
payload=dict(issue=1,week="Week of 8 December 2026",data=feed["generated_utc"][:10],regime=[regime("SPY"),regime("QQQ")],
  board=[{k:s.get(k) for k in("ticker","tf","pattern","direction","signal_time","stop","target","verdict","hist_expectancy_R","hist_trades","reward_risk","signal_close")} for s in sig],vc=vc,
  picks=picks,wk=dict(all=agg(wk),long=agg(wk[wk.direction=="long"]),short=agg(wk[wk.direction=="short"]),by={k:agg(x) for k,x in wk.groupby("verdict")},
     rows=[dict(t=r.ticker,p=r.pattern,tf=r.tf,d=r.direction,o=r.outcome,R=round(r.R,2),v=r.verdict,dt=r.signal_time[:10]) for r in wk.sort_values("signal_time",ascending=False).head(18).itertuples()],
     frm=wk.signal_time.str[:10].min(),to=mx),
  curve={k:[[d,round(float(x),1)] for d,x in done[done.direction==k].assign(day=done.signal_time.str[:10]).groupby("day").R.sum().cumsum().items()] for k in("long","short")})
t=open(HERE+"/template2.html").read()
css=t[t.index("<style>"):t.index("</style>")+8]; fn=t[t.index("const T=(x,y,s,o={})"):t.index("document.fonts.ready.then")]
html=open(HERE+"/weekly_t.html").read().replace("/*CSS*/",css).replace("/*FN*/",fn).replace("/*__DATA__*/null",json.dumps(payload))
open(HERE+"/weekly.html","w").write(html); print("board",len(sig),vc,"picks",[p["ticker"] for p in picks],"week",payload["wk"]["all"],payload["wk"]["frm"],[ (r["t"],r["above"],r["gap"]) for r in payload["regime"]])
