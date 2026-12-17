import numpy as np, json
rng=np.random.default_rng(417)
def put(name,**obj):
 open(name+'.json','w').write(json.dumps(dict(status="Synthetic teaching data. No fitted model or empirical result.",seed=417,**obj),indent=1)+'\n')
pts=[]
def box(x,y,z,a,b,c,n,tag):
 for _ in range(n):
  s=rng.random(3)-.5
  s[rng.choice([0,1,2],p=np.array([b*c,a*c,a*b])/sum([b*c,a*c,a*b]))]=rng.choice([-.5,.5])
  pts.append([*((np.array([x,y,z])+s*[a,b,c]).round(4)),tag])
box(0,0,1.06,1.52,1.35,.16,310,1)
for x in [-.64,.64]:
 for y in [-.54,.54]:box(x,y,.49,.13,.13,.98,95,0)
box(0,.57,1.8,1.50,.13,1.32,290,2)
rng.shuffle(pts)
put('p',columns=['x','y','z','part_index'],parts=['leg','seat','back'],points=pts,example_class='chair',m=3,k=5)
x=np.arange(0,551,4)/10
out={}
for mode in ['direct','shortcut']:
 for d in [18,34]:
  i= (mode=='shortcut')*2+(d==34)
  # Prescribed late order in each condition. No measurements.
  end=[31.4,33.5,30.9,27.7][i]
  b=end+6.2*np.exp(-x/11)+23*np.exp(-x/2.4)+9.3/(1+np.exp((x-15)/.27))+4/(1+np.exp((x-30)/.34))
  smooth=np.convolve(rng.normal(0,.22,len(x)+4),np.ones(5)/5,mode='valid')
  v=b+smooth
  tr=b + 1.5 + .10*np.cos(x*1.2) + rng.normal(0,.48,len(x)) - [1.1,1.8,2.4,5.1][i]/(1+np.exp(-(x-30)/3))
  out[mode+str(d)]={'training':tr.round(3).tolist(),'validation':v.round(3).tolist()}
put('r',iteration_10000=x.round(2).tolist(),error_percent=out)
