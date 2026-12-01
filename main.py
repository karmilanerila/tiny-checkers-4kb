import os,json,urllib.request as u
B=[12000];Z=[0];T={};Y={};K={};H=100000
W=[(1,-1),(1,1),(-1,-1),(-1,1)]
U=os.environ.get('MAKEFUN_ENV_URL')
PT=lambda p,o:json.load(u.urlopen(u.Request(U+p,json.dumps(o).encode(),{'Content-Type':'application/json'})))
X=Exception
def P(i):return chr(97+(i&3)*2+(i>>2&1))+str(i//4+1)
def R(p):
 c=p.split(' ');return['.bBwW'.index(ch)for ch in c[0]],0 if c[1]=='b' else 1
def N(r,f,a,d):r+=a;f+=d;return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
def J(b,s,i,r,f,ds,pa,ou):
 for a,d in ds:
  m=N(r,f,a,d);q=b[m] if m>=0 else 0
  if not q or (q<3)==(s==0):continue
  l=N(r+a,f+d,a,d)
  if l<0 or b[l]:continue
  pc=b[i];b[m]=0;b[i]=0;b[l]=pc;cr=0
  if pc&1 and(l>>2)==(7 if pc==1 else 0):b[l]=pc+1;cr=1
  n=len(ou)
  if not cr:J(b,s,l,l>>2,(l&3)*2+((l>>2)&1),ds,pa+[l],ou)
  if len(ou)==n:ou.append(tuple(pa+[l]))
  b[m]=q;b[l]=0;b[i]=pc
def G(b,s):
 cp=[];qm=[]
 for i,p in enumerate(b):
  if not p or (p<3)==(s==1):continue
  r=i>>2;f=(i&3)*2+(r&1);ds=W[2*(p==3):4-2*(p==1)]
  J(b,s,i,r,f,ds,[i],cp)
  for a,d in ds:
   j=N(r,f,a,d)
   if j>=0 and not b[j]:qm.append((i,j))
 return (cp,1)if cp else(qm,0)
def ap(b,s,m):
 c=[];pc=b[m[0]]
 for k in range(len(m)-1):
  a=m[k];e=m[k+1];ra=a>>2;re=e>>2
  if abs(re-ra)==2:
   mi=(ra+re)//2*4+((a&3)+(e&3)+(ra&1))//2;c.append((mi,b[mi]));b[mi]=0
  b[a]=0
 b[m[-1]]=pc
 if pc&1 and(m[-1]>>2)==(7 if pc==1 else 0):b[m[-1]]=pc+1
 return (m[0],m[-1],pc,c)
def un(b,v):
 a,e,pc,c=v;b[e]=0;b[a]=pc
 for mi,q in c:b[mi]=q
d=ap
def C(m):return len(m)>2 or abs(m[0]-m[1])in(7,9)
def E(b,s):
 v=0
 for i,p in enumerate(b):
  if not p:continue
  r=i>>2;f=(i&3)*2+(r&1)
  if p&1:
   sg=2-p;ad=r if sg>0 else 7-r
   v+=sg*(100+6*ad)
   a=N(r,f,sg,-1);c=N(r,f,sg,1)
   if a>=0 and not b[a]:v+=2*sg
   if c>=0 and not b[c]:v+=2*sg
   if ad>=5 and (a<0 or not 2+sg<=b[a]<=3+sg) and (c<0 or not 2+sg<=b[c]<=3+sg):v+=20*sg
  else:
   w=7-((abs(2*r-7)+abs(2*f-7))//2);sg=3-p;v+=sg*(300+3*w)
 return v if s==0 else -v
def O(ms,tm,pl,b):
 def k(m):
  if m==tm:return 10*H
  if C(m):return 900+40*len(m)
  if m==K.get(pl):return 500
  return Y.get((m[0],m[1]),0)
 ms.sort(key=k,reverse=True)
def Q(b,s,a,be,q,pl,qd):
 Z[0]+=1
 if Z[0]>B[0]:raise X
 if q>=40:return 0
 e=E(b,s);e+=q*2*((e<-150)-(e>150))
 if e>=be:return e
 a=max(a,e)
 ms,cp=G(b,s)
 if not cp:return a
 O(ms,0,pl,b)
 for m in ms:
  v=ap(b,s,m);w=-Q(b,1-s,-be,-a,0,pl+1,qd+1);un(b,v)
  if w>a:a=w
  if a>=be:return a
 return a
def S(b,s,dp,a,be,q,pl):
 Z[0]+=1
 if Z[0]>B[0]:raise X
 if q>=40:return 0
 ms=G(b,s)[0]
 if not ms:return -H+pl
 if dp<=0:return Q(b,s,a,be,q,pl,0)
 ky=(tuple(b),s,q);e=T.get(ky);tm=0;a0=a;be0=be;ct=0
 if e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>a:a=e[1]
  elif e[2]==-1 and e[1]<be:be=e[1]
  if a>=be:return e[1]
  tm=e[3]
 O(ms,tm,pl,b);bv=-H-1;bm=ms[0]
 for m in ms:
  v=ap(b,s,m);nq=0 if C(m) else q+1
  w=-S(b,1-s,dp-1,-be,-a,nq,pl+1);un(b,v)
  if w>bv:bv=w;bm=m
  if w>a:a=w
  if a>=be:ct=1;break
  if len(T)>200000:T.clear()
  T[ky]=(dp,bv,(bv>=be0)-(bv<=a0),bm)
 if ct and not C(bm):K[pl]=bm;Y[(bm[0],bm[1])]=Y.get((bm[0],bm[1]),0)+dp*dp
 return bv
def A(b,s,q=0):
 o=b[:]
 try:
  ms=G(b,s)[0]
  if not ms:return ()
  if len(ms)==1:return ms[0]
  Z[0]=0;best=ms[0]
  for dp in range(1,41):
   e=T.get((tuple(b),s,q));tm=e[3]if e else 0
   O(ms,tm,0,b);a=-H-1;be=H+1;bv=-H-1;bm=ms[0]
   for m in ms:
    v=ap(b,s,m);nq=0 if C(m) else q+1
    w=-S(b,1-s,dp-1,-be,-a,nq,1);un(b,v)
    if w>bv:bv=w;bm=m
    if w>a:a=w
    if a>=be:break
   best=bm
   if Z[0]>=B[0]:break
  return best
 except X:return best
 finally:b[:]=o
def main():
 if not U:return
 while 1:
  try:g=PT('/game',{})
  except Exception:continue
  st=g.get('status')
  if st=='done':return
  if st!='your_move':continue
  ps=g['position'];b,s=R(ps);ms=G(b,s)[0]
  if not ms:continue
  lm=g.get('legal_moves')
  try:mv=A(b,s,int(ps.split()[2]))
  except Exception:mv=ms[0]
  vs=''.join(P(i)for i in mv)
  for cd in [vs]+lm[:1]:
   try:PT('/move',{'game':g['game'],'move':cd});break
   except Exception as e:
    if getattr(e,'code',0)-400:break
main()
