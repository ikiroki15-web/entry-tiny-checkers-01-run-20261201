import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
G=range(32)
A=[i//4 for i in G]
B=[(i%4)*2+i//4%2 for i in G]
N=[chr(97+B[i])+str(A[i]+1)for i in G]
S=[[-1]*4 for _ in G];J=[[-1]*4 for _ in G]
for s in G:
 for d,(r,f) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a=A[s]+r;c=B[s]+f
  if 0<=a<8 and 0<=c<8:S[s][d]=a*4+c//2
  a+=r;c+=f
  if 0<=a<8 and 0<=c<8:J[s][d]=a*4+c//2
PT=[[0]*32 for _ in range(5)]
for s in G:
 r=A[s];f=B[s];m=(0,0,2,4,7,11,16,0)[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=(0,8,4,8)[s]
 PT[1][s]=m;PT[3][31-s]=-m
 k=3*(min(f,7-f)+min(r,7-r))-6;PT[2][s]=k;PT[4][31-s]=-k
TT={};KL=[0]*256;HI=[0]*2048;ND=[0];LM=20000;MT=10**5
class X(Exception):pass
def jp(s,pa,ca,ot,b,sd,k):
 a=0
 for d in(0,1,2,3)if k else(0,1)if sd>0 else(2,3):
  l=J[s][d]
  if l<0 or b[l]:continue
  m=S[s][d];v=b[m]
  if not v or(v<3)==(sd>0):continue
  a=1;b[m]=0
  if not k and(l>=28 if sd>0 else l<4):ot.append((pa+(l,),ca+(m,),1))
  else:jp(l,pa+(l,),ca+(m,),ot,b,sd,k)
  b[m]=v
 if not a and ca:ot.append((pa,ca,0))
def gn(b,sd):
 c=[]
 for s in G:
  p=b[s]
  if p and(p<3)==(sd>0):
   k=p in(2,4);b[s]=0;jp(s,(s,),(),c,b,sd,k);b[s]=p
 if c:return c
 m=[]
 for s in G:
  p=b[s]
  if p and(p<3)==(sd>0):
   k=p in(2,4)
   for d in(0,1,2,3)if k else(0,1)if sd>0 else(2,3):
    t=S[s][d]
    if t>=0 and not b[t]:m.append(((s,t),(),1 if not k and(t>=28 if sd>0 else t<4)else 0))
 return m
def ap(b,m):
 f=m[0][0];t=m[0][-1];p=b[f];b[f]=0;z=[]
 for c in m[1]:z.append(b[c]);b[c]=0
 b[t]=p+1 if m[2]else p
 return(f,t,p,tuple(z))
def un(b,m,u):
 f,t,p,z=u;b[t]=0;b[f]=p
 for c,v in zip(m[1],z):b[c]=v
def ev(b,sd):
 m=0;p=0;n=0
 for s,v in enumerate(b):
  if v:m+=(0,100,130,-100,-130)[v];p+=PT[v][s];n+=1
 s=m+p+m*(24-n)//96
 return s if sd>0 else-s
def od(mv,b,sd,pl,tm):
 def k(m):
  q=m[0][0]*32+m[0][-1];v=100000*(q==tm)+30*m[2]+50*(q==KL[pl])
  for c in m[1]:v+=130 if b[c]in(2,4)else 100
  return v+HI[(0 if sd>0 else 1024)+q]
 mv.sort(key=k,reverse=True)
def qs(b,sd,a,be,pl,q):
 ND[0]+=1
 if ND[0]>LM:raise X
 if pl>80:return ev(b,sd)
 g=gn(b,sd)
 if not g:return-MT+pl
 st=ev(b,sd)
 if st>=be:return be
 if st>a:a=st
 mv=[m for m in g if m[1]]
 if not mv:return st
 od(mv,b,sd,pl,-1)
 for m in mv:
  u=ap(b,m);s=-qs(b,-sd,-be,-a,pl+1,0);un(b,m,u)
  if s>=be:return be
  if s>a:a=s
 return a
def sc(b,sd,d,a,be,pl,q):
 ND[0]+=1
 if ND[0]>LM:raise X
 if d<=0:return qs(b,sd,a,be,pl,q)
 ky=(bytes(b),sd,q)
 e=TT.get(ky)
 if e and e[0]>=d:
  if e[2]==1:return e[1]
  if e[2]==2 and e[1]>=be:return e[1]
  if e[2]==3 and e[1]<=a:return e[1]
 g=gn(b,sd)
 if not g:return-MT+pl
 od(g,b,sd,pl,e[3]if e else-1)
 oa=a;bs=-MT;bm=-1
 for m in g:
  u=ap(b,m);nq=0 if m[1]else q+1
  s=0 if nq>=40 else-sc(b,-sd,d-1,-be,-a,pl+1,nq)
  un(b,m,u)
  if s>bs:bs=s;bm=m[0][0]*32+m[0][-1]
  if bs>=be:
   if not m[1]:KL[pl]=bm;HI[(0 if sd>0 else 1024)+bm]+=d*d
   TT[ky]=(d,bs,2,bm);return bs
  if bs>a:a=bs
 TT[ky]=(d,bs,1 if bs>oa else 3,bm);return bs
def rt(b,sd,q):
 if len(TT)>300000:TT.clear()
 g=gn(b,sd)
 if len(g)==1:return g[0]
 ND[0]=0;bs=g[0]
 for d in range(1,64):
  try:
   od(g,b,sd,0,bs[0][0]*32+bs[0][-1])
   a=-MT;s=-MT;bm=None
   for m in g:
    u=ap(b,m);nq=0 if m[1]else q+1
    v=0 if nq>=40 else-sc(b,-sd,d-1,-MT,-a,1,nq)
    un(b,m,u)
    if v>s:s=v;bm=m
    if v>a:a=v
   bs=bm
   if ND[0]>LM:break
  except X:break
 return bs
def post(p,y):
 q=R.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q)as r:return json.load(r)
 except Exception:return{"e":1}
def ch(pos,leg,q):
 w=pos.split();b=bytearray(map(".bBwW".index,w[0]));sd=1 if w[1]=="b"else-1
 if len(leg)==1:return leg[0]
 m=rt(b,sd,q);t="".join(N[x]for x in m[0])
 return t if t in leg else leg[0]
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  mv=ch(g["position"],g["legal_moves"],g.get("no_capture_plies",0))
  h=post("/move",{"game":g["game"],"move":mv})
  if "e" in h:h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  g=h
