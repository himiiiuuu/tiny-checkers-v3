import json as J,os,urllib.request as u
Y=0xFFFFFFFF;E=0xF0F0F0F;O=~E&Y;F=0xFEFEFEFE;H=F>>1
ne=lambda x:(x&E)<<4|(x&O&H)<<5;nw=lambda x:(x&E&F)<<3|(x&O)<<4
se=lambda x:(x&E)>>4|(x&O&H)>>3;sw=lambda x:(x&E&F)>>5|(x&O)>>4
DS=(ne,nw,se,sw);KP='CJMGITMGKQTLSTTKLTQQMPSHKJLKCBLA';MP='9GNE<A<@?7F:4G:::B6F@AIDNNNN000/'
DR=((0,1),(2,3))
def j(o,p,e,i):return o&i(p)&i(i(e))
def c(B,W,K,s):
 o=B if s==0 else W;p=W if s==0 else B;e=~(B|W)&Y;n=o&~K;k=o&K
 u=j(n,p,e,sw)|j(n,p,e,se)if s==0 else j(n,p,e,ne)|j(n,p,e,nw)
 if k:u|=j(k,p,e,sw)|j(k,p,e,se)|j(k,p,e,ne)|j(k,p,e,nw)
 return u&Y
def d(o,p,k,q,t,s,w,r):
 f=False
 for x in range(4) if w else DR[s]:
  a=DS[x](1<<t)&Y
  if not a or not p&a:continue
  v=DS[x](a)&Y
  if not v or o&v or p&v:continue
  b=a.bit_length()-1;z=v.bit_length()-1;v2=o^1<<t^1<<z;z2=p^1<<b;y=k
  if k>>t&1:y=k^1<<t^1<<z
  if not w and z//4==7-7*s:r.append(q+(z,));f=True;continue
  f=True;d(v2,z2,y,q+(z,),z,s,w,r)
 if not f and len(q)>1:r.append(q)
def g(B,W,K,s):
 o=B if s==0 else W;p=W if s==0 else B;u=c(B,W,K,s)
 if u:
  v=[]
  while u:
   b=u&-u;u^=b;z=b.bit_length()-1;r=[];d(o,p,K,(z,),z,s,(K>>z)&1,r);v+=r
  return [(x,len(x)-1) for x in v]
 m=[]
 while o:
  b=o&-o;z=b.bit_length()-1;o^=b;w=(K>>z)&1
  for x in range(4) if w else DR[s]:
   a=DS[x](1<<z)&Y
   if a and not (B|W)&a:m.append(((z,a.bit_length()-1),0))
 return m
def y(B,W,K,s,q):
 o=B if s==0 else W;p=W if s==0 else B;a,e=q[0],q[-1];o^=1<<a^1<<e;w=(K>>a)&1
 if w:K^=1<<a^1<<e
 for x,z in zip(q,q[1:]):
  if abs(x-z)>4:
   t=(x//4+z//4)//2*4+(x%4*2+x//4%2+z%4*2+z//4%2)//4
   if p>>t&1:p^=1<<t;K&=~(1<<t)
 if not w and e//4==7-7*s:K|=1<<e
 return(o,p,K)if s==0 else(p,o,K)
def v(B,W,K,s):
 t=0
 for m,g in((B,1),(W,-1)):
  while m:
   z=m&-m;i=z.bit_length()-1;j=i if g>0 else i^31;t+=g*(76+ord(KP[j]) if K>>i&1 else 52+ord(MP[j]));m^=z
 if(B|W).bit_count()<9:t+=t//2
 return t if s==0 else-t
TT={};NL=[0,0];MA=100000;KL=[0]*128
def S(B,W,K,s,e,a,b,p):
 NL[0]+=1;NL[0]>NL[1]and 1/0
 q=(B,W,K,s);E=TT.get(q);t=E[3]if E else None
 if E and E[0]>=e and(1,E[2]>=b,E[2]<=a)[E[1]]:return E[2]
 if e<=0 and not c(B,W,K,s):
  n=(B if s==0 else W)&~K;u=~(B|W)&Y;m=n&(0xF<<24 if s==0 else 240);z=((ne(m)|nw(m))if s==0 else(se(m)|sw(m)))&u
  if not z:return v(B,W,K,s)
  M=[q for q in g(B,W,K,s) if ~(K>>q[0][0])&1 and q[0][-1]//4==7-7*s]
 else:
  M=g(B,W,K,s)
  if not M:return -MA+p
 M.sort(key=lambda q:-((200*(q[0]==t)+q[1]*10)+5*(q[0]==KL[p])+5*(q[0]==KL[64+p])))
 be=-MA;bm=M[0][0];aa=a
 for i,(z2,nc) in enumerate(M):
  B2,W2,K2=y(B,W,K,s,z2)
  if i==0:sc=-S(B2,W2,K2,1-s,e-1,-b,-aa,p+1)
  else:
   r=(2 if e>=5 and i>=6 else 1)if nc==0 and e>=3 and i>=3 else 0
   sc=-S(B2,W2,K2,1-s,e-1-r,-aa-1,-aa,p+1)
   if sc>aa:sc=-S(B2,W2,K2,1-s,e-1,-b,-aa,p+1)
  if sc>be:be=sc;bm=z2
  aa=max(aa,sc)
  if aa>=b:
   if nc==0:KL[64+p]=KL[p];KL[p]=z2
   break
 x=2 if be<=a else 1 if be>=b else 0
 TT[q]=(e,x,be,bm);return be
def R(B,W,K,s,lg,lm):
 NL[0]=0;NL[1]=lm;be=lg[0];bs=-MA
 for e in range(1,15):
  try:
   cb=0;cs=-MA;lg.sort(key=lambda q:q!=be)
   for q in lg:
    B2,W2,K2=y(B,W,K,s,q);sc=-S(B2,W2,K2,1-s,e-1,-MA,MA,1)
    if sc>cs:cs=sc;cb=q
   be,bs=cb,cs
  except Exception:break
 return be,bs
def z(t):
 a,b,d=t.split();B=W=K=0
 for i,ch in enumerate(a):
  k=1<<i;B|=k*(ch in'bB');W|=k*(ch in'wW');K|=k*(ch in'BW')
 return B,W,K,0 if b=='b' else 1,int(d)
V=os.environ["MAKEFUN_ENV_URL"]
def P(a,b):
 q=u.Request(V+a,data=J.dumps(b).encode())
 try:
  with u.urlopen(q) as r:return J.load(r)
 except Exception:return None
while True:
 G=P("/game",{})
 if not G or G["status"]<"o":break
 while G["status"]=="your_move":
  B,W,K,s,ncp=z(G["position"]);lg=G["legal_moves"];ps=[tuple((int(m[i+1])-1)*4+(ord(m[i])-97)//2 for i in range(0,len(m),2)) for m in lg]
  if len(ps)==1:mv=lg[0];sc=0
  else:
   D=dict(zip(ps,lg));lm=3000 if ncp>=30 else 10000 if(B|W).bit_count()>=20 else 16000
   be,sc=R(B,W,K,s,ps,lm);mv=D[be]
   if sc<-320 and G["plies"]>10:
    G=P("/resign",{"game":G["game"]});break
  G2=P("/move",{"game":G["game"],"move":mv})
  if G2 is None:G=P("/resign",{"game":G["game"]});break
  G=G2
