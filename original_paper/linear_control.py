"""linear_control.py -- Linearity control (Section 6.5 / Table 3 text).
A simplified, standalone check with NO saturation stage (linear response to
adstocked spend). It is not the paper_engine base cell: it uses its own spend
generator (lognormal, about 40% active days), true daily decay 0.5, a 12-point
decay grid and 60 seeded replications, with weekly and daily-transform arms fitted
against the weekly KPI. With curvature removed, aggregation bias is small
(mean |bias|: weekly 4.3%, daily 2.7%).
Run from original_paper/: python linear_control.py
Output: results_phase4/p4_linear_control.csv"""
import numpy as np, pandas as pd, hashlib
def seed_of(*c): return int(hashlib.md5("|".join(map(str,c)).encode()).hexdigest()[:8],16)
def dadstock(x,d):
    o=np.zeros_like(x,float); c=0.0
    for t in range(len(x)): c=x[t]+d*c; o[t]=c
    return o
def controls(n):
    t=np.arange(n)
    return np.column_stack([np.ones(n),t,np.sin(2*np.pi*t/52),np.cos(2*np.pi*t/52)])
DEC=np.linspace(.05,.95,12); rows=[]
for rep in range(60):
    rng=np.random.default_rng(seed_of("lin",rep)); n=156; nd=n*7
    spend=rng.lognormal(0,1.0,nd)*(rng.random(nd)>.6)*40
    resp=dadstock(spend,0.5)
    wk=resp.reshape(n,7).sum(1); t=np.arange(n)
    base=800+.5*t+30*np.sin(2*np.pi*t/52)
    tr=wk*(base.std()/wk.std()); y=base+tr+rng.normal(0,tr.std()*.42,n)
    C=controls(n); sw=spend.reshape(n,7).sum(1)
    def fit(build):
        best=None
        for d in DEC:
            m=build(d); Z=np.column_stack([C,m])
            b,*_=np.linalg.lstsq(Z,y,rcond=None); s=np.sum((y-Z@b)**2)
            if best is None or s<best[0]: best=(s,(b[-1]*m).sum())
        return best[1]
    for arm,build in [("weekly",lambda d:dadstock(sw,d)),
                      ("dailyT",lambda d:dadstock(spend,d).reshape(n,7).sum(1))]:
        rows.append(dict(arm=arm,bias=100*(fit(build)-tr.sum())/tr.sum()))
df=pd.DataFrame(rows)
df.to_csv("results_phase4/p4_linear_control.csv",index=False)
print(df.assign(a=df.bias.abs()).groupby("arm").a.mean().round(1).to_string())
