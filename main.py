import json,os,re
F=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in F(s)if w!='I'and w[0].isupper()]
M='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
g=d['message']
w={x.lower()for x in F(g)if len(x)>2}
R=[]
for h in d['history']:
 t=h[6:]
 if h[:6]=='user: 'and any(len(x)>2 and x.lower()in w for x in F(t)):R+=[n for n in N(t)if n not in R]
n=N(g)
r=' '.join([d['name']+',',M[M.index(d['mood'])+1],'now']+R)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[' '.join(n)]if n else[]})+'\n')
