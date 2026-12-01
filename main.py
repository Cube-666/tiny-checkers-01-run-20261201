import json,os,sys
from urllib.request import Request,urlopen
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=Request(U+p,data=json.dumps(b).encode())
 try:
  with urlopen(q)as r:return json.load(r)
 except Exception:sys.exit(9)
M=4294967295
S=[-1]*128;T=[-1]*128
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d in range(4):
  a=1-d//2*2;c=d%2*2-1;x,y=r+a,f+c
  if 0<=x<8 and 0<=y<8:S[s*4+d]=x*4+y//2
  x,y=r+2*a,f+2*c
  if 0<=x<8 and 0<=y<8:T[s*4+d]=x*4+y//2
PM=[0]*32;PK=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 PM[s]=[0,2,5,9,14,20,27,0][r]+(4 if 1<r<6 and 1<f<6 else 0)+(5 if r==0 else 0)-(2 if f%7==0 else 0)
 PK[s]=4*(min(f,7-f)+min(r,7-r))-8
def C(n):return chr(97+(n%4)*2+(n//4)%2)+str(n//4+1)
def W(j,s):return(0,3)if j else(0,1)if s==0 else(2,3)
def J(f,p,c,o,h,l,a,k,s,z):
 n=0
 for d in range(l,a+1):
  q=S[p*4+d];t=T[p*4+d]
  if t>=0 and not o>>t&1 and h>>q&1:
   n=1;v=c|1<<q
   if not k and(t>=28 if s==0 else t<4):z.append(f|t<<5|v<<10|1<<42)
   else:J(f,t,v,o&~(1<<q),h&~(1<<q),l,a,k,s,z)
 if not n and c:z.append(f|p<<5|c<<10)
def G(b,w,k,s):
 u=b if s==0 else w;h=w if s==0 else b;o=b|w;z=[]
 m=u
 while m:
  l=m&-m;i=l.bit_length()-1;m^=l;j=k>>i&1;a,e=W(j,s);J(i,i,0,o&~l,h,a,e,j,s,z)
 if z:return z
 y=[];m=u
 while m:
  l=m&-m;i=l.bit_length()-1;m^=l;j=k>>i&1;a,e=W(j,s)
  for d in range(a,e+1):
   t=S[i*4+d]
   if t>=0 and not o>>t&1:y.append(i|t<<5|(1<<42 if not j and(t>=28 if s==0 else t<4)else 0))
 return y
def A(b,w,k,s,m):
 f=m&31;t=m>>5&31;c=m>>10&M;u,v=(b,w)if s==0 else(w,b)
 u=u&~(1<<f)|1<<t;v&=~c;q=k&~c&~(1<<f)
 if m>>42&1 or k>>f&1:q|=1<<t
 return(u,v,q)if s==0 else(v,u,q)
def V(b,w,k,s,y):
 v=0
 for x,g in((b,1),(w,-1)):
  m=x
  while m:
   l=m&-m;i=l.bit_length()-1;m^=l;j=i if g>0 else 31-i
   v+=g*(155+PK[j])if k>>i&1 else g*(100+PM[j])
 return v+2*y if s==0 else 2*y-v
TT={};KI=[0]*512;HI=[0]*2048;NN=0;NL=40000;AB=0
def N(b,w,k,s,q,d,a,be,y):
 global NN,AB
 NN+=1
 if NN>=NL:AB=1;return 0
 if q>=40:return 0
 z=G(b,w,k,s)
 if not z:return -100000+y
 if d<=0 and not z[0]>>10&M:return V(b,w,k,s,len(z))
 t=(b,w,k,s,q);e=TT.get(t);tm=-1
 if e and e[0]>=d:
  v=e[1]
  if e[2]==1 or e[2]==2 and v>=be or e[2]==3 and v<=a:return v
  tm=e[3]
 def o(m):
  c=m>>10&M
  return 1<<30 if m==tm else 1000000+c.bit_count()*3+(c&k).bit_count()*2 if c else 500000 if m>>42&1 else 400002 if m==KI[y*2]else 400001 if m==KI[y*2+1]else HI[s*1024+(m&31)*32+((m>>5)&31)]
 z.sort(key=o,reverse=True)
 a0=a;bm=z[0];bv=-100001
 for ii,m in enumerate(z):
  nb,nw,nk=A(b,w,k,s,m);nq=0 if m>>10&M else q+1
  if ii:
   v=-N(nb,nw,nk,1-s,nq,d-1,-a-1,-a,y+1)
   if v>a:v=-N(nb,nw,nk,1-s,nq,d-1,-be,-a,y+1)
  else:v=-N(nb,nw,nk,1-s,nq,d-1,-be,-a,y+1)
  if AB:return 0
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m>>10&M and not m>>42&1:
    if KI[y*2]!=m:KI[y*2+1]=KI[y*2];KI[y*2]=m
    HI[s*1024+(m&31)*32+((m>>5)&31)]+=d*d+1
   break
 TT[t]=(d,bv,2 if bv>=be else 3 if bv<=a0 else 1,bm)
 return bv
def R(b,w,k,s,q):
 global NN,AB
 z=G(b,w,k,s)
 if len(z)==1:return z[0]
 if len(TT)>200000:TT.clear()
 NN=0;AB=0;bm=z[0]
 for d in range(1,17):
  a=-100001;bd=z[0];ok=1;sc=[0]*len(z)
  for i,m in enumerate(z):
   nb,nw,nk=A(b,w,k,s,m)
   v=-N(nb,nw,nk,1-s,0 if m>>10&M else q+1,d-1,-100001,-a,1)
   if AB:ok=0;break
   sc[i]=v
   if v>a:a=v;bd=m
  if not ok:break
  bm=bd
  if a>90000:break
  sc,z=map(list,zip(*sorted(zip(sc,z),reverse=True)))
 return bm
def D(l,m):
 f=m&31;t=m>>5&31;c=m>>10&M
 if not c:return C(f)+C(t)
 for x in l:
  p=[x[i:i+2]for i in range(0,len(x),2)]
  if C(f)!=p[0]or C(t)!=p[-1]:continue
  v=0
  for a,b in zip(p,p[1:]):v|=1<<((ord(a[1])+ord(b[1])-98)//2*4+((ord(a[0])+ord(b[0])-194)//2>>1))
  if v==c:return x
 return l[0]
def Y(g):
 p=g["position"].split();x=p[0]
 b=sum(1<<i for i,c in enumerate(x)if c in"bB");w=sum(1<<i for i,c in enumerate(x)if c in"wW");k=sum(1<<i for i,c in enumerate(x)if c in"BW")
 return D(g["legal_moves"],R(b,w,k,0 if p[1]=="b" else 1,int(p[2])))
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":Y(g)})
