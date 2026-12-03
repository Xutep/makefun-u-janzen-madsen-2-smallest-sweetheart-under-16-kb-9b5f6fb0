import json,os,re,sys
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:w!='I' and w[0].isupper()
Y='happy sad tired anxious angry excited lonely bored'.split()
L='yay wonderful delighted celebrate glad sunshine sorry hug comfort gentle tissues heart rest nap cozy recharge cheer pillow breathe steady safe calm slowly grounded vent unfair fuming rant frustrating steam thrilling buzzing woohoo eager ecstatic hype company together friend beside alone visit game puzzle adventure explore riddle quest'.split()
T=['I am here for you, always.','Tell me more, I am listening.','I am right here with you.']
def A(d):
 n=d['name'];g=d['message'];h=d['history'];k=len(g)+len(h)
 U=[x[6:] for x in h if x[:6]=='user: ']
 m={w.lower() for w in W(g) if len(w)>2}
 R=[]
 for u in U:
  if any(len(w)>2 and w.lower() in m for w in W(u)):
   for w in W(u):
    if N(w) and w not in R:R.append(w)
 r=f"{n}, {L[Y.index(d['mood'])*6+k%6]}!"
 if R:r+=f" I remember {' and '.join(R)}."
 r+=' '+T[k%3]
 return{'reply':r,'remember':[w for w in dict.fromkeys(W(g)) if N(w)][:10]}
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
try:F=sorted(os.listdir(I))
except Exception:F=[]
if F:
 os.makedirs(O,exist_ok=True)
 for f in F:
  if f.endswith('.in'):
   d=json.load(open(os.path.join(I,f),encoding='utf-8'))
   open(os.path.join(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps(A(d),ensure_ascii=False)+'\n')
else:sys.stdout.write(json.dumps(A(json.load(sys.stdin)),ensure_ascii=False)+'\n')
