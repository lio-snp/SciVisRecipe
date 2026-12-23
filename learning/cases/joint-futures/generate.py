import json,math
def xy(t,amp):
 x=-2+t
 y=amp*math.sin(math.pi*t/5)**2 if t>0 else 0.
 return [round(x,5),round(y,5)]
def seq(lo,hi,a=0):
 return [dict(t=i/4,P=xy(i/4,a),Q=[-v for v in xy(i/4,a)]) for i in range(lo,hi+1)]
d=dict(status='invented coordinates for design only',history=seq(-7,0),futures={k:seq(0,20,v) for k,v in zip(['I','II','III'],[.58,1.12,1.66])})
json.dump(d,open('data.json','w'),indent=2)
