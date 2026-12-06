import json,os,sys,urllib.request,urllib.error
E=os.environ["MAKEFUN_ENV_URL"]
def h(P,B):
 try:
  r=urllib.request.Request(E+P,data=json.dumps(B).encode(),headers={"content-type":"application/json"})
  with urllib.request.urlopen(r) as s:return json.load(s)
 except urllib.error.HTTPError as e:sys.exit(f"{P}:{e.code}")
S="abcdefgh"
Q={s:i for i,s in enumerate("a1 c1 e1 g1 b2 d2 f2 h2 a3 c3 e3 g3 b4 d4 f4 h4 a5 c5 e5 g5 b6 d6 f6 h6 a7 c7 e7 g7 b8 d8 f8 h8".split())}
N=[[4],[4,5],[5,6],[6,7],[8,9],[9,10],[10,11],[11],[12],[12,13],[13,14],[14,15],[16,17],[17,18],[18,19],[19],[20],[20,21],[21,22],[22,23],[24,25],[25,26],[26,27],[27],[28],[28,29],[29,30],[30,31],[],[],[],[],[]]
Bd=[[],[],[],[],[0,1],[1,2],[2,3],[3],[4],[4,5],[5,6],[6,7],[8,9],[9,10],[10,11],[11],[12,13],[13,14],[14,15],[15],[16,17],[17,18],[18,19],[19],[20,21],[21,22],[22,23],[23],[24,25],[25,26],[26,27],[27],[24,25],[25,26],[26,27],[27]]
J={0:{4:9},1:{4:8,5:10},2:{5:9,6:11},3:{6:10},4:{9:13},5:{9:12,10:14},6:{10:13,11:15},7:{11:14},8:{12:17},9:{12:16,13:18},10:{13:17,14:19},11:{14:18},12:{17:21},13:{17:20,18:22},14:{18:21,19:23},15:{19:22},16:{20:25},17:{20:24,21:26},18:{21:25,22:27},19:{22:26},20:{25:29},21:{25:28,26:30},22:{26:29,27:31},23:{27:30}}
K={}
for i,d in J.items():
 for t,u in d.items():K.setdefault(u,{})[t]=i
V={c:100 for c in"bB"};V.update((c,-100) for c in"wW");V["B"]=130;V["W"]=-130
def z(P):return sum(V.get(c,0) for c in P.split()[0])
def g(P,c):
 b=P.split()[0];o="bB" if c=="b" else "wW";n=N if c=="b" else Bd;j=J if c=="b" else K
 r=[];c=[]
 for i in range(32):
  if b[i] in o:
   for t in n[i]:
    if b[t]==46:r.append(S[i]+S[t])
   for t,k in j[i].items():
    if b[t] not in". "+o and b[k]==46:c.append(S[i]+S[t]+S[k])
 return (c or r),bool(c)
def ap(P,mv):
 p=P.split();b=list(p[0]);s=p[1];n=int(p[2] or 0);pa=[mv[i:i+2] for i in range(0,len(mv),2)]
 i=Q[pa[0]];pc=b[i];b[i]=".";jt=J if s=="b" else K
 for x in range(1,len(pa)):
  t=Q[pa[x]];pi=Q[pa[x-1]]
  jd=None
  for jj,kk in jt[pi].items():
   if kk==t:jd=jj;break
  if jd is not None:b[jd]=".";n=0
  else:n+=1
  b[t]=pc
  if pc=="b" and t>27:b[t]="B";break
  if pc=="w" and t<4:b[t]="W";break
  pi=t
 return "".join(b)+" "+("w" if s=="b" else "b")+" "+str(n)
def sj(P,i,c):
 b=P.split()[0];o="bB" if c=="b" else "wW";j=J if c=="b" else K;r=[]
 def rec(bi,ti,path):
  bb=list(bi);bb[ti]="."
  f=False
  for t,k2 in j[ti].items():
   if bb[t] not in". "+o and bb[k2]==46:
    f=True;bb2=list(bb);bb2[t]=".";rec("".join(bb2),k2,path+[S[t]+S[k2]])
  if not f:r.append(path)
 rec(P,i,[S[i]])
 return ["".join(x) for x in r]
def mv_list(P,c):
 (ms,cap)=g(P,c)
 if cap:
  x=[]
  for m in ms:
   if len(m)>4:
    for jj in sj(P,Q[m[:2]],c):
     if jj.startswith(m[:4]):x.append(jj)
   else:x.append(m)
  return x
 return ms
def sr(P,d,c,al,be):
 (ms,cap)=g(P,c)
 if not ms or d<=0:return z(P),None
 bv=-99999;bm=None
 for m in ms:
  v2=ap(P,m)
  (m2,c2)=g(v2,"w" if c=="b" else "b")
  if not m2:v=-z(v2)
  else:
   (v3,_)=sr(v2,d-1,"w" if c=="b" else "b",-be,-al);v=-v3
  if v>bv:bv=v;bm=m
  if bv>=be:break
  al=max(al,bv)
 return bv,bm
while True:
 g=h("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  c=g["position"].split()[1];ml=mv_list(g["position"],c)
  (_,bm)=sr(g["position"],2,c,-99999,99999)
  if bm is None:bm=ml[0]
  g=h("/move",{"game":g["game"],"move":bm})
 print(f"game {g['game']}: {g['outcome']}",file=sys.stderr)
print(f"done: {g.get('wins')}w {g.get('draws')}d {g.get('losses')}l",file=sys.stderr)