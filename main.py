import json,os,http.client
M=1e5;I=1e6
J=[tuple((((r+a)*4+(f+b-(r+a)%2)//2,(r+2*a)*4+(f+2*b-(r+2*a)%2)//2 if 0<=r+2*a<8 and 0<=f+2*b<8 else -1) if 0<=r+a<8 and 0<=f+b<8 else None)for a,b in((1,-1),(1,1),(-1,-1),(-1,1)))for q in range(32)for r,f in[(q>>2,(q&3)*2+(q>>2&1))]]
C=(0xF0000000,0xF)
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
Q=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
R=tuple(P[31-s] for s in range(32));U=tuple(Q[31-s] for s in range(32))
def jp(s,o,t,tk,kg,ds,cm,fr,pa,np,mv,se):
 aj=False
 for d in ds:
  j=J[s][d]
  if j is None:continue
  mid,land=j
  if land<0 or(o>>land)&1 or~t>>mid&1:continue
  aj=True;u=tk|(1<<mid);pa2=pa|(land<<(5*np))
  if not kg and((cm>>land)&1):
   w=fr|land<<5|u<<10|(1<<42)
   if w not in se:se.add(w);mv.append(w|(pa2<<43))
  else:jp(land,o&~(1<<mid),t&~(1<<mid),u,kg,ds,cm,fr,pa2,np+1,mv,se)
 if not aj and tk:
  w=fr|s<<5|tk<<10
  if w not in se:se.add(w);mv.append(w|(pa<<43))
def gn(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W;cm=C[sd]
 md=(0,1)if sd==0 else(2,3);mv=[];st=[];se=set();m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=(K>>q)&1
  jp(q,oc^l,th,0,k,(0,1,2,3)if k else md,cm,q,0,0,mv,se)
 if mv:return mv,True
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=(K>>q)&1
  for d in((0,1,2,3)if k else md):
   j=J[q][d]
   if j is None:continue
   t=j[0]
   if(oc>>t)&1:continue
   st.append(q|t<<5|((cm>>t)&(1-k))<<42)
 return st,False
def dm(B,W,K,sd,mv):
 fr=mv&31;to=(mv>>5)&31;cp=(mv>>10)&0xFFFFFFFF;cr=(mv>>42)&1
 if sd==0:B=(B^(1<<fr))|(1<<to);W=W&~cp
 else:W=(W^(1<<fr))|(1<<to);B=B&~cp
 wk=(K>>fr)&1
 K=K&~cp
 if wk or cr:K=(K&~(1<<fr))|(1<<to)
 return B,W,K
def sm(b,t):
 s=0
 while b:s+=t[(b&-b).bit_length()-1];b&=b-1
 return s
def ev(B,W,K):
 a=B&K;c=W&K
 nb=B.bit_count();nw=W.bit_count();kb=a.bit_count();kw=c.bit_count()
 mt=100*((nb-kb)-(nw-kw))+250*(kb-kw)
 ps=sm(B^a,P)+sm(a,Q)-sm(W^c,R)-sm(c,U)
 return mt+ps+mt*(24-nb-nw)//96
T={};N=[0];A=[0];G=8e3
def sr(B,W,K,sd,dp,al,be,pl,qt,gp):
 N[0]+=1
 if N[0]>G:A[0]=1;return 0
 if qt>=40 or gp>=400:return 0
 mv,cp=gn(B,W,K,sd)
 if not mv:return -M+pl
 if dp<=0 and not cp:return ev(B,W,K) if sd==0 else-ev(B,W,K)
 tm=T.get((B,W,K,sd),0)
 mv.sort(key=lambda v:(v==tm,(v>>10).bit_count(),v>>42),reverse=1)
 bs=-M-1;bm=mv[0]
 for i,v in enumerate(mv):
  B2,W2,K2=dm(B,W,K,sd,v)
  c2=(v>>10)&0xFFFFFFFF;q2=0 if c2 else qt+1
  s=-sr(B2,W2,K2,1-sd,dp-1,-be if i==0 else-al-1,-al,pl+1,q2,gp+1)
  if i and not A[0] and al<s<be:s=-sr(B2,W2,K2,1-sd,dp-1,-be,-al,pl+1,q2,gp+1)
  if A[0]:return 0
  if s>bs:bs=s;bm=v
  if s>al:al=s
  if al>=be:break
 if len(T)>3e5:T.clear()
 T[(B,W,K,sd)]=bm
 return bs
def rt(B,W,K,sd,qt,gp):
 mv,_=gn(B,W,K,sd)
 if len(mv)==1:return mv[0]
 od=sorted(mv,key=lambda v:((v>>10).bit_count(),v>>42),reverse=1)
 bs=od[0];N[0]=0;A[0]=0
 for d in range(1,13):
  al=-I;sc=[]
  for v in od:
   B2,W2,K2=dm(B,W,K,sd,v)
   c2=(v>>10)&0xFFFFFFFF;q2=0 if c2 else qt+1
   s=-sr(B2,W2,K2,1-sd,d-1,-I,-al,1,q2,gp+1)
   if A[0]:break
   sc.append((s,v))
   if s>al:al=s;bs=v
  if A[0]:break
  sc.sort(reverse=1);od=[v for _,v in sc]
  if al>=M-200:break
 return bs
F="abcdefgh"
def sn(q):return F[(q&3)*2+(q>>2&1)]+str((q>>2)+1)
def mt(mv):
 fr=mv&31;cp=(mv>>10)&0xFFFFFFFF
 if not cp:return sn(fr)+sn((mv>>5)&31)
 s=sn(fr)
 for i in range(cp.bit_count()):s+=sn((mv>>(43+5*i))&31)
 return s
def pp(ps):
 bd,s,q=ps.split();sd=s=="w";qt=int(q);B=W=K=0
 for i,ch in enumerate(bd):
  if ch==".":continue
  b=1<<i
  if ch in"bB":B|=b
  else:W|=b
  if ch.isupper():K|=b
 return B,W,K,sd,qt
def mn():
 u=os.environ["MAKEFUN_ENV_URL"].split(":")
 c=http.client.HTTPConnection(u[1][2:],int(u[2]),timeout=30)
 def pt(pa,bo):
  c.request("POST",pa,json.dumps(bo))
  r=c.getresponse()
  return json.loads(r.read())
 while True:
  g=pt("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   B,W,K,sd,qt=pp(g["position"])
   mv=rt(B,W,K,sd,qt,g["plies"]);tx=mt(mv);L=g["legal_moves"]
   if tx not in L:tx=L[0]
   g=pt("/move",{"game":g["game"],"move":tx})
mn()
