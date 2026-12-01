import json,os,sys,urllib.request as u
F="abcdefgh";D=((-1,-1),(-1,1),(1,-1),(1,1))
def q(r,f):
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
def fl(i):return (i%4)*2+(i//4&1)
N=[[q(i//4+a,fl(i)+b) for a,b in D] for i in range(32)]
J=[[(N[i][d],N[N[i][d]][d]) if N[i][d]>=0 else (-1,-1) for d in range(4)] for i in range(32)]
M=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
K=tuple(3*(min(fl(i),7-fl(i))+min(i//4,7-i//4))-6 for i in range(32))
T={};V=[0];L=26000;G=[[None,None] for _ in range(128)]
P=((2,3),(0,1,2,3),(0,1),(0,1,2,3))
class A(Exception):pass
def cf(b,i,p,pa,ca,o):
 a=0
 for d in P[p-1]:
  m,l=J[i][d]
  if l<0 or b[l]:continue
  x=b[m]
  if not x or (x<3)==(p<3):continue
  a=1;b[m]=0;b[i]=0;b[l]=p
  if p==1 and l>=28 or p==3 and l<4:o.append((pa+(l,),ca+((m,x),)))
  else:cf(b,l,p,pa+(l,),ca+((m,x),),o)
  b[m]=x;b[i]=p;b[l]=0
 if not a and len(pa)>1:o.append((pa,ca))
def gn(b,w):
 c=[];t=[]
 for i,p in enumerate(b):
  if p and (p<3)==(w==0):
   cf(b,i,p,(i,),(),c)
   for d in P[p-1]:
    j=N[i][d]
    if j>=0 and not b[j]:t.append(((i,j),()))
 return (c,1) if c else (t,0)
def mk(b,m):
 f=m[0];p=b[f[0]];b[f[0]]=0
 for c,_ in m[1]:b[c]=0
 z=p
 if p==1 and f[-1]>=28:z=2
 elif p==3 and f[-1]<4:z=4
 b[f[-1]]=z;return p
def um(b,m,p):
 f=m[0];b[f[-1]]=0
 for c,x in m[1]:b[c]=x
 b[f[0]]=p
def ev(b):
 s=0;m=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=M[i];m+=100;n+=1
  elif p==2:s+=K[i];m+=130;n+=1
  elif p==3:s-=M[31-i];m-=100;n+=1
  elif p==4:s-=K[31-i];m-=130;n+=1
 return m+s+m*(24-n)//96
def s(b,w,d,a,be,pl,nc):
 V[0]+=1
 if V[0]>L:raise A
 if nc>=40:return 0
 k=None;t=None
 if d>=1 and nc<20:
  k=(bytes(b),w);e=T.get(k)
  if e and e[0]>=d:
   v,g,t=e[1],e[2],e[3]
   if g==0:return v
   if g==1 and v>=be:return v
   if g==2 and v<=a:return v
 m,c=gn(b,w)
 if not m:return -100000+pl
 if d<=0 and not c:
  v=ev(b);return v if w==0 else -v
 def o(x):
  v=0
  if t is not None and x==t:v+=100000
  if x[1]:v+=1000+100*len(x[1])
  elif G[pl][0]==x:v+=500
  elif G[pl][1]==x:v+=400
  return -v
 m.sort(key=o);r=-100001;bm=m[0];x=a
 for mv in m:
  p=mk(b,mv)
  try:v=-s(b,1-w,d-1,-be,-x,pl+1,0 if mv[1] else nc+1)
  finally:um(b,mv,p)
  if v>r:r=v;bm=mv
  if v>x:
   x=v
   if x>=be:
    if not mv[1] and pl<128:
     if G[pl][0]!=mv:G[pl][1]=G[pl][0];G[pl][0]=mv
    break
 if d>=1 and k is not None:
  g=2 if r<=a else 1 if r>=be else 0;T[k]=(d,g,r,bm)
  if len(T)>600000:T.clear()
 return r
def bm(b,w,nc):
 m,_=gn(b,w)
 if len(m)==1:return m[0]
 V[0]=0;m.sort(key=lambda x:-len(x[1]));r=m[0]
 for d in range(2,21):
  m.sort(key=lambda x:x!=r)
  try:
   cu=None;cv=-100001;x=-100001
   for mv in m:
    p=mk(b,mv)
    try:v=-s(b,1-w,d-1,-100000,-x,1,0 if mv[1] else nc+1)
    finally:um(b,mv,p)
    if v>cv:cv=v;cu=mv
    if v>x:x=v
   r=cu
  except A:break
 return r
E=None
def po(p,y):
 global E
 if E is None:E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
 q=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
def sn(i):return F[fl(i)]+str(i//4+1)
def ms(m):return "".join(sn(i) for i in m[0])
def bo(t):
 b=[0]*32;z={".":0,"b":1,"B":2,"w":3,"W":4}
 for i,c in enumerate(t.split()[0]):b[i]=z[c]
 return b
def ch(g):
 b=bo(g["position"]);w=0 if g["position"].split()[1]=="b" else 1
 nc=int(g["position"].split()[2]);lg=g["legal_moves"];m,_=gn(b,w)
 d={ms(x):x for x in m}
 if set(d)!=set(lg):
  print("GEN MISMATCH",g["position"],file=sys.stderr);return lg[0]
 if len(m)==1:return ms(m[0])
 s=ms(bm(b,w,nc))
 return s if s in lg else lg[0]
if __name__=="__main__":
 while True:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=po("/move",{"game":g["game"],"move":ch(g)})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
