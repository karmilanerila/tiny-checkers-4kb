import os,json,urllib.request as u
r=[i//4 for i in range(32)];f=[2*(i%4)+(i//4&1) for i in range(32)]
W=[];U=[]
for i in range(32):
 a=[];b=[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=r[i]+dr,f[i]+df
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   a.append(x*4+y//2);X,Y=r[i]+2*dr,f[i]+2*df
   if 0<=X<8 and 0<=Y<8:b.append((X*4+Y//2,x*4+y//2))
 W.append(a);U.append(b)
M=[5*r[i]+(f[i] in(3,4))*2 for i in range(32)]
T={};H={};L={};B=[48000];n=[0];N=[0];D=[0];V=[None]
class X(Exception):pass
def P(i):return chr(97+f[i])+str(r[i]+1)
def R(t):
 b=[0]*32
 for i,c in enumerate(t[:32]):b[i]='.bBwW'.find(c)
 N[0]=int(t[35:]);return b,0 if t[33]=='b' else 1
def C(b,s,i):
 p=b[i];o=[]
 for z,m in U[i]:
  q=b[m]
  if q and(q-1)>>1!=s and not b[z] and(p%2==0 or r[z]-r[i]==2-4*s):
   if p&1 and r[z]==7-7*s:o.append((i,z));continue
   t=b[:];t[m]=0;t[i]=0;t[z]=p;x=C(t,s,z)
   o+=[(i,)+y for y in x]if x else[(i,z)]
 return o
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and(p-1)>>1==s:c+=C(b,s,i)
 if c:return c,1
 m=[]
 for i,p in enumerate(b):
  if p and(p-1)>>1==s:
   for t in W[i]:
    if not b[t] and(p%2==0 or r[t]-r[i]==1-2*s):m.append((i,t))
 return m,0
def d(b,s,m):
 p=b[m[0]];b[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(r[z]-r[a])==2:b[h(a,z)]=0
  b[a]=0;b[z]=p
 if p&1 and r[m[-1]]==7-7*s:b[m[-1]]=p+1
def h(a,z):return((r[a]+r[z])//2)*4+((f[a]+f[z])//2)//2
def j(m):return len(m)>2 or abs(r[m[1]]-r[m[0]])==2
def E(b,s):
 v=0;t=0
 for i,p in enumerate(b):
  if p==1:v+=100+M[i];t+=1
  elif p==2:v+=300;t+=1
  elif p==3:v-=100+M[31-i];t+=1
  elif p==4:v-=300;t+=1
 if v:v+=(24-t)*(v//100)*2
 return v if s==0 else -v
def O(b,s,m,tm,pl):
 if m==tm:return 99999
 v=0
 if j(m):
  q=b[h(m[0],m[1])];v=9000+10*(100 if q&1 else 300)
 if m in L.get(pl,()):v+=5000
 v+=H.get((m[0],m[-1]),0)
 if b[m[0]]&1 and r[m[-1]]==7-7*s:v+=3000
 return v
def Y(b,s,a,be,pl,q):
 n[0]+=1
 if n[0]>=B[0]:raise X
 if q>=40:return 0
 v=E(b,s)
 if v>=be:return v
 if v>a:a=v
 if pl>40:return a
 ms,cp=G(b,s)
 if not ms:return -9999+pl
 if not cp:return a
 for m in ms:
  o=b[:];d(o,s,m);v=-Y(o,1-s,-be,-a,pl+1,0)
  if v>a:a=v
  if a>=be:break
 return a
def Z(b,s,dp,a,be,pl,q):
 n[0]+=1
 if n[0]>=B[0]:raise X
 if q>=40:return 0
 k=(tuple(b),s,q);e=T.get(k);tm=None
 if e:
  if e[0]>=dp and(e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=a):return e[1]
  tm=e[3]
 if dp<=0:return Y(b,s,a,be,pl,q)
 ms,cp=G(b,s)
 if not ms:return -9999+pl
 ms.sort(key=lambda m:-O(b,s,m,tm,pl))
 ao=a;bs=-9999;bm=None
 for x,m in enumerate(ms):
  o=b[:];d(o,s,m);c=1 if j(m) else 0
  if x:
   v=-Z(o,1-s,dp-1,-a-1,-a,pl+1,0 if c else q+1)
   if a<v<be:v=-Z(o,1-s,dp-1,-be,-a,pl+1,0 if c else q+1)
  else:v=-Z(o,1-s,dp-1,-be,-a,pl+1,0 if c else q+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if not c:
    L[pl]=[m]+L.get(pl,[])[:1];H[(m[0],m[-1])]=H.get((m[0],m[-1]),0)+dp*dp
   break
 fl=2 if bs<=ao else 1 if bs>=be else 0
 if len(T)>150000:T.clear()
 T[k]=(dp,bs,fl,bm)
 if pl==0:V[0]=bm
 return bs
def A(b,s):
 ms,cp=G(b,s)
 if len(ms)==1:return ms[0]
 n[0]=0;w=ms[0]
 for dp in range(2,13,2):
  D[0]=dp;V[0]=None
  try:Z(b,s,dp,-9999,9999,0,N[0])
  except X:break
  if V[0]:w=V[0]
 return w
U0=os.environ.get('MAKEFUN_ENV_URL','')
def post(p,o):
 try:
  q=u.Request(U0+p,json.dumps(o).encode(),{'Content-Type':'application/json'})
  with u.urlopen(q,timeout=9)as h:return json.load(h)
 except Exception:return None
def main():
 g=post('/game',{})or post('/game',{})or post('/game',{})
 while g:
  st=g.get('status')
  if st=='done':return
  if st=='your_move':
   b,s=R(g['position']);lm=g.get('legal_moves')or[]
   try:m=A(b,s)
   except Exception:m=None
   ms=''.join(P(i)for i in m)if m else''
   if ms not in lm:ms=lm[0]if lm else''
   if not ms:return
   r=post('/move',{'game':g['game'],'move':ms})
   if r is None:
    if lm and lm[0]!=ms:r=post('/move',{'game':g['game'],'move':lm[0]})
    if r is None:post('/resign',{'game':g['game']});g=post('/game',{});continue
   g=r
  else:g=post('/game',{})
if __name__=='__main__':main()
