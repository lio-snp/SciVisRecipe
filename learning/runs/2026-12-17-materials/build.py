import numpy as np,json
from pathlib import Path
D=Path(__file__).parent
def save(f,**kw):
 def cv(x):return x.round(8).tolist()
 (D/(f+'.json')).write_text(json.dumps(dict(synthetic=True,**kw),default=cv,indent=1)+'\n')
p=np.arange(144); w=p*2*np.pi/12
g=np.repeat([.22,.29,.34,.40,.43,.43,.55,.63,.70,.78,.85,.85],12);g[:24]=.22
z0=np.repeat([-.32,-.32,-.23,-.18,-.07,-.07,.04,.10,.16,.21,.30,.30],12)
x=z0+g*np.sin(w)
starts=[0,48,120]
weights={k:[] for k in ['raw','standardized','conditioned']}
for s in starts:
 v=x[s:s+24];mu=v.mean();sd=v.std();z=(v-mu)/sd
 u=np.arange(len(z));osc=np.cos(2*np.pi*(u[:,None]-u[None,:])/12)
 for k,a in [('raw',v),('standardized',z),('conditioned',(.6+sd)*z+1.2*mu)]:
  q=1.3*np.outer(a,a)+.38*osc+.35*np.sin(u[None,:]*.42)
  b=np.exp(q-q.max(1,keepdims=True));weights[k].append(b/b.sum(1,keepdims=True))
save('n',x=x,starts=starts,weights=weights)
p=np.arange(480)
y=.42*np.sin(.047*p)+2.3*np.maximum(0,np.cos(2*np.pi*(p-28)/68))**7-.63+.24*np.sin(p*.27)+.16*np.cos(.51*p)+.1*np.sin(.83*p)
def interp(vals):return np.interp(np.arange(192),np.linspace(0,191,len(vals)),vals)
u=np.linspace(0,191,33)
parts=[interp([.27,.61,.28]),interp(1.65*np.maximum(0,np.cos(2*np.pi*(u-12)/60))**5-.60+.12*np.cos(.26*u)),.17*np.sin(.54*p[:192])+.23*np.cos(.29*p[:192])+.11*np.sin(.88*p[:192])]
save('h',origin=288,signal=y,contributions=parts,pool_widths=[8,4,1],knot_counts=[3,33,192],blocks=3)
