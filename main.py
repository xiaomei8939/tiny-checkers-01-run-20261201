import json,os,urllib.request as w
E=os.environ["MAKEFUN_ENV_URL"]
M=10**5
S=[x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1 for q in range(32)for d,e in((1,-1),(1,1),(-1,-1),(-1,1))for x,y in[[(q>>2)+d,(q&3)*2+((q>>2)&1)+e]]]
C=(15<<28,15)
V=[99,108,104,108,100,100,100,99,101,105,105,102,104,107,107,103,106,110,110,107,111,114,114,110,115,116,116,116,100,100,100,99]
W=[144,150,153,147,150,156,153,147,150,156,159,153,156,162,159,153,153,159,162,156,153,159,156,150,147,153,156,150,147,153,150,144]
TT={};KL=[0]*256;HI=[0]*2048;CN=[0];LM=[24000];TO=[0]
class X(Exception):pass
def J(q,a,k,oc,th,cp,v,pc,n,s,K,z):
 d=0
 for e in(range(4)if k else(range(2)if s==0 else range(2,4))):
  m=S[q*4+e]
  if m<0:continue
  l=S[m*4+e]
  if l<0 or(oc>>l)&1 or not(th>>m)&1:continue
  d=1;w=v+(150 if(K>>m)&1 else 100);nc=cp|1<<m
  if not k and(C[s]>>l)&1:z.append((100000+w*10+500,a|l<<5|1<<10|nc<<11|(n+1)<<43|(pc*32+l)<<48))
  else:J(l,a,k,oc&~(1<<m),th&~(1<<m),nc,w,pc*32+l,n+1,s,K,z)
 if not d and cp:z.append((100000+v*10,a|q<<5|cp<<11|n<<43|pc<<48))
def G(B,W2,K,s):
 u=B if s==0 else W2;t=W2 if s==0 else B;o=B|W2;z=[];y=[]
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=(K>>q)&1
  J(q,q,k,o^l,t,0,0,0,0,s,K,z)
  for e in(range(4)if k else(range(2)if s==0 else range(2,4))):
   t2=S[q*4+e]
   if t2>=0 and not(o>>t2)&1:
    c=(C[s]>>t2)&1 if not k else 0;y.append((50000 if c else 0,q|t2<<5|c<<10|1<<43|t2<<48))
 return z if z else y
def Y(B,W2,K,s,mv):
 f=mv&31;t=(mv>>5)&31;cp=(mv>>11)&0xFFFFFFFF
 if s:B,W2=B&~cp,W2^1<<f|1<<t
 else:B,W2=B^1<<f|1<<t,W2&~cp
 K&=~cp
 K=K^1<<f|1<<t if(K>>f)&1 else(K|1<<t if(mv>>10)&1 else K)
 return B,W2,K
def F(B,W2,K,s):
 x=0;m=B
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;x+=W[q] if(K>>q)&1 else V[q]
 m=W2
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;x-=W[31-q] if(K>>q)&1 else V[31-q]
 a=B&~K;b=B&K;c=W2&~K;d=W2&K
 n=100*(a.bit_count()-c.bit_count())+150*(b.bit_count()-d.bit_count())
 x+=n*(24-(B|W2).bit_count())//96
 return x if s==0 else-x
def N(B,W2,K,s,q,d,al,be,p):
 CN[0]+=1
 if CN[0]>LM[0]:raise X
 if q>=40:return 0
 v=G(B,W2,K,s)
 if not v:return-M+p
 if d<=0 and v[0][0]<100000:return F(B,W2,K,s)
 k=B|W2<<32|K<<64|s<<96|q<<97;e=TT.get(k);t=-1
 if e:
  t=e[3]
  if e[0]>=d:
   z,f=e[1],e[2]
   if f==0 or f==1 and z>=be or f==2 and z<=al:return z
 h=s*1024;o=[]
 for c,mv in v:
  if mv==t:c+=1000000
  elif not(mv>>11)&0xFFFFFFFF:
   if mv==KL[p*2]:c+=20000
   elif mv==KL[p*2+1]:c+=10000
   else:c+=min(HI[h+(mv&31)*32+((mv>>5)&31)],9000)
  o.append((c,mv))
 o.sort(reverse=True);be2=-M-1;bm=o[0][1];a0=al
 for _,mv in o:
  B2,W3,K2=Y(B,W2,K,s,mv)
  z=-N(B2,W3,K2,s^1,0 if(mv>>11)&0xFFFFFFFF else q+1,d-1,-be,-al,p+1)
  if z>be2:be2=z;bm=mv
  if z>al:al=z
  if al>=be:
   if not(mv>>11)&0xFFFFFFFF and not(mv>>10)&1:
    if KL[p*2]!=mv:KL[p*2+1]=KL[p*2];KL[p*2]=mv
    HI[h+(mv&31)*32+((mv>>5)&31)]+=d*d
   break
 if len(TT)<4e6:TT[k]=(d,be2,2 if be2<=a0 else(1 if be2>=be else 0),bm)
 return be2
def R(B,W2,K,s,q):
 v=G(B,W2,K,s)
 if len(v)==1:return v[0][1]
 o=[mv for _,mv in sorted(v,reverse=True)];be=o[0];CN[0]=0
 LM[0]=(24e3,16e3,8e3)[min(2,TO[0]//8000000)]
 for d in range(12):
  al=-M-1;sc=[]
  try:
   for mv in o:
    B2,W3,K2=Y(B,W2,K,s,mv)
    z=-N(B2,W3,K2,s^1,0 if(mv>>11)&0xFFFFFFFF else q+1,d,-M-1,-al,1)
    sc.append((z,mv))
    if z>al:al=z
  except X:break
  sc.sort(key=lambda t:-t[0]);o=[mv for _,mv in sc];be=o[0]
  if sc[0][0]>=M-100:break
 TO[0]+=CN[0]
 return be
def P0(p,b):
 return json.load(w.urlopen(E+p,json.dumps(b).encode()))
def Q(t):
 a,b,c=t.split();B=W2=K=0
 for q,ch in enumerate(a):
  if ch in'bB':B|=1<<q
  elif ch in'wW':W2|=1<<q
  if ch in'BW':K|=1<<q
 return B,W2,K,0 if b=='b' else 1,int(c)
def H(mv):
 pc=mv>>48;a=[];n=(mv>>43)&31
 for _ in range(n):a.append(pc&31);pc>>=5
 return"".join(chr(97+(x&3)*2+((x>>2)&1))+str((x>>2)+1)for x in[mv&31]+a[::-1])
while 1:
 g=P0("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W2,K,s,q=Q(g["position"]);t=H(R(B,W2,K,s,q))
  if t not in(l:=g["legal_moves"]):t=l[0]
  g=P0("/move",{"game":g["game"],"move":t})
