import os,json,urllib.request as u
N=[]
for i in range(32):
 r=i>>2;f=2*(i&3)+(r&1);q=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  n,m=r+a,f+b;q.append(n*4+m//2 if 0<=n<8 and 0<=m<8 else -1)
 N.append(tuple(q))
O=(0,0,0,1,1)
W=[]
for i in range(32):
 W.append(tuple((N[i][d],N[N[i][d]][d]) if N[i][d]>=0 else (-1,-1) for d in range(4)))
M=tuple(100+8*(i>>2)+(8 if i<4 else 0) for i in range(32))
K=tuple(300+2*((i>>2) if (i>>2)<4 else 7-(i>>2)) for i in range(32))
B=[16000];D=[0];T={};Y={};J=[0]*1024
class C(Exception):pass
def c(b,s,i,w,p,o):
 x=b[i];f=0
 for d in w:
  m,j=W[i][d]
  if m<0 or not b[m] or O[b[m]]==s:continue
  if j<0 or b[j]:continue
  f=1;q=b[m];b[i]=0;b[m]=0;b[j]=x
  if x%2 and (j>>2)==7-7*s:b[j]=x+1;o.append(p+(j,))
  else:c(b,s,j,w,p+(j,),o)
  b[j]=0;b[m]=q;b[i]=x
 if not f and len(p)>1:o.append(p)
def G(b,s):
 z=[];m=[]
 for i,p in enumerate(b):
  if p and O[p]==s:
   w=(0,1,2,3) if p%2<1 else (0,1) if s<1 else (2,3);c(b,s,i,w,(i,),z)
   for d in w:
    j=N[i][d]
    if j>=0 and not b[j]:m.append((i,j))
 return(z,1) if z else(m,0)
def d(b,s,m):
 p=b[m[0]];b[m[0]]=0;z=[]
 for x,y in zip(m,m[1:]):
  for t in range(4):
   n,j=W[x][t]
   if j==y:z.append((n,b[n]));b[n]=0;break
 e=m[-1];b[e]=p+1 if p%2 and (e>>2)==7-7*s else p;return p,z
def U(b,m,p,z):
 b[m[-1]]=0;b[m[0]]=p
 for n,q in z:b[n]=q
def E(b,s):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=M[i]
  elif p==2:v+=K[i]
  elif p==3:v-=M[31-i]
  elif p==4:v-=K[31-i]
 return v if s<1 else -v
def q(m):return len(m)>2 or abs((m[0]>>2)-(m[1]>>2))==2
def S(b,s,e,a,f,g):
 D[0]+=1
 if D[0]>B[0]:raise C
 k=(bytes(b),s);y=T.get(k);t=None
 if y and y[0]>=e:
  if y[1]==0:return y[2]
  if y[1]==1 and y[2]>=f:return y[2]
  if y[1]==-1 and y[2]<=a:return y[2]
  t=y[3]
 m,z=G(b,s)
 if not m:return -9999+g
 if e<=0 and not z:return E(b,s)
 if not z:m.sort(key=lambda n:-J[n[0]*32+n[1]])
 if t in m:m.remove(t);m.insert(0,t)
 y=Y.get(g)
 if y and y in m:m.remove(y);m.insert(1 if t else 0,y)
 o=a;v=-100000;h=m[0]
 for n in m:
  p,w=d(b,s,n);v2=-S(b,1-s,e-1,-f,-a,g+1);U(b,n,p,w)
  if v2>v:v=v2;h=n
  if v2>a:a=v2
  if a>=f:
   if not q(n):Y[g]=n;J[n[0]*32+n[1]]+=e*e
   break
 T[k]=(e,-1 if v<=o else 1 if v>=f else 0,v,h);return v
def A(b,s):
 m,_=G(b,s)
 if len(m)==1:return m[0]
 o=b[:];D[0]=0;h=m[0]
 if len(T)>200000:T.clear()
 try:
  for e in range(1,15):
   if h in m:m.remove(h);m.insert(0,h)
   a=-100000;r=None
   for n in m:
    p,w=d(b,s,n);v=-S(b,1-s,e-1,-100000,-a,1);U(b,n,p,w)
    if v>a:a=v;r=n
   if r is not None:h=r
 except C:pass
 b[:]=o
 return h
def P(i):
 r=i>>2;return chr(97+2*(i&3)+(r&1))+str(r+1)
def R(t):
 p,s,_=t.split(" ");mp={"b":1,"B":2,"w":3,"W":4};return[mp.get(x,0) for x in p],(0 if s=="b" else 1)
V=os.environ.get("MAKEFUN_ENV_URL","")
def H(r,o):
 j=u.Request(V+r,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with u.urlopen(j) as x:return json.load(x)
def main():
 while 1:
  g=H("/game",{})
  if g.get("status")=="done":return
  while g.get("status")=="your_move":
   b,s=R(g["position"])
   try:mv="".join(P(i) for i in A(b,s))
   except Exception:mv=(g.get("legal_moves") or [""])[0]
   if not mv:return
   try:g=H("/move",{"game":g["game"],"move":mv})
   except Exception as e:
    if getattr(e,"code",0)!=400:g=H("/game",{});continue
    for v in g.get("legal_moves") or []:
     try:g=H("/move",{"game":g["game"],"move":v});break
     except Exception:pass
    else:return
if __name__=="__main__":main()
