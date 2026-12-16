import numpy as np, json
from pathlib import Path
r=np.random.default_rng(317); t=np.arange(400); phase=2*np.pi*(t-11)/24
base=1.28+.37*np.cos(phase)+.14*np.sin(2*phase+.7)+.08*np.sin(.18*t)+.05*r.normal(size=t.size)
y=base.copy(); y[168:192]*=3.05
a=y+.08*np.sin(t*.21)+.064*r.normal(size=t.size)
b=y+.065*np.cos(.31*t)+.06*r.normal(size=t.size)
a[168:192]*=.98;b[168:192]*=.95
b[206:293]+=np.interp(t[206:293],[206,230,275,292],[0,.56,.84,0]);a[312:336]-=.38
Path(__file__).with_name('t.json').write_text(json.dumps(dict(synthetic=True,seed=317,start=168,stop=192,observed=y.round(6).tolist(),full=a.round(6).tolist(),ablated=b.round(6).tolist()),indent=1)+'\n')
