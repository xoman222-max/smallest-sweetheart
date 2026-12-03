import json as j,os,re
F=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in F(s)if w!='I'and w[0].isupper()]
M='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
f=os.listdir('/input')[0]
d=j.load(open('/input/'+f))
g=d['message']
w={x.lower()for x in F(g)if 2<len(x)}
R=[]
for h in d['history']:
 if h[:5]=='user:'and any(2<len(x)and x.lower()in w for x in F(h[6:])):R+=[n for n in N(h[6:])]
n=N(g)
r=' '.join([d['name']+',',M[M.index(d['mood'])+1],'a']+R)
open('/output/'+f[:-3]+'.out','w').write(j.dumps({'reply':r,'remember':[' '.join(n)]if n else[]}))
