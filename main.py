import json,os,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")or exit()
KV=175;BG=12000
MP=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
KP=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
H=0x8080808080808080;J=H>>7;GH=H|H>>1;AB=J|J<<1;T=-1<<48;B=0xFFFF;R7=-1<<56;R0=0xFF
def P(p,b):
 try:
  q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
  with u.urlopen(q) as r:return json.load(r)
 except Exception:return {"status":"error"}
def E(bm,bk,wm,wk,sd):
 m=p=0;n=0
 for bb,sg,kg in((bm,1,0),(bk,1,1),(wm,-1,0),(wk,-1,1)):
  b=bb
  while b:
   x=b&-b;b^=x;s=x.bit_length()-1;m+=sg*(KV if kg else 100);q=s>>1;p+=sg*(KP if kg else MP)[q if sg>0 else 31-q];n+=1
 v=m+p+m*(24-n)//96
 return v if sd==0 else -v
def G(bm,bk,wm,wk,sd):
 um,uk,tm,tk=(bm,bk,wm,wk) if sd==0 else (wm,wk,bm,bk)
 oc=bm|bk|wm|wk;V=tm|tk;W=um|uk
 M=(((W&~GH&~T)<<9)|((W&~AB&~T)<<7)|((W&~GH&~B)>>7)|((W&~AB&~B)>>9))&V
 if (M<<9|M<<7|M>>7|M>>9)&~oc:
  out=[]
  def R(s,um,uk,tm,tk,kg,ph,cp):
   f=s&7;oc=um|uk|tm|tk
   ds=((1,1),(-1,1),(1,-1),(-1,-1)) if kg else(((1,1),(-1,1)) if sd==0 else((1,-1),(-1,-1)))
   mv=0
   for df,dr in ds:
    md=s+dr*8+df;ld=md+dr*8+df
    if not(0<=ld<64 and abs((ld&7)-f)==2):continue
    if not(tm|tk)>>md&1:continue
    if oc>>ld&1:continue
    mv=1;nm=1<<md;lb=1<<ld;sb=1<<s
    a,b,c,d=um,uk,tm&~nm,tk&~nm
    if kg:b^=sb^lb
    else:a^=sb^lb
    if (not kg)and ld>>3==(7,0)[sd]:out.append((ph+(ld,),cp|nm))
    else:R(ld,a,b,c,d,kg,ph+(ld,),cp|nm)
   if not mv and len(ph)>1:out.append((ph,cp))
  m=W
  while m:
   x=m&-m;m^=x;s=x.bit_length()-1;R(s,um,uk,tm,tk,(uk>>s)&1,(s,),0)
  if out:return out
 q=[]
 for d,t in(((9,(um&~H)<<9),(7,(um&~J)<<7))if sd==0 else((-7,(um&~H)>>7),(-9,(um&~J)>>9)))+((9,(uk&~R7&~H)<<9),(7,(uk&~R7&~J)<<7),(-7,(uk&~R0&~H)>>7),(-9,(uk&~R0&~J)>>9)):
  t&=~oc
  while t:
   x=t&-t;t^=x;s=x.bit_length()-1;q.append(((s-d,s),0))
 return q
def A(bm,bk,wm,wk,sd,ph,cp):
 um,uk,tm,tk=(bm,bk,wm,wk) if sd==0 else (wm,wk,bm,bk)
 s,e=ph[0],ph[-1];kg=(uk>>s)&1
 if kg:uk^=(1<<s)|(1<<e)
 else:
  um^=1<<s
  if e>>3==(7,0)[sd]:uk|=1<<e
  else:um|=1<<e
 tm&=~cp;tk&=~cp
 return (um,uk,tm,tk) if sd==0 else (tm,tk,um,uk)
TT={};ND=[0]
class D(Exception):pass
def Sr(bm,bk,wm,wk,sd,dp,al,be):
 ND[0]+=1
 if ND[0]>BG:raise D
 ms=G(bm,bk,wm,wk,sd)
 if not ms:return-99999
 if dp<=0 and not ms[0][1]:return E(bm,bk,wm,wk,sd)
 k=(bm,bk,wm,wk,sd);e=TT.get(k);bv=e[3] if e else None
 if e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  else:be=min(be,e[1])
  if al>=be:return e[1]
 ms.sort(key=lambda m:(m[0]!=bv,-m[1].bit_count()))
 a0=al;best=-10**9;bp=None;fl=2
 for ph,cp in ms:
  v=-Sr(*A(bm,bk,wm,wk,sd,ph,cp),sd^1,dp-1,-be,-al)
  if v>best:best=v;bp=ph
  al=max(al,best)
  if al>=be:fl=1;break
 if len(TT)>150000:TT.clear()
 TT[k]=(dp,best,0 if a0<best<be else fl,bp)
 return best
def ps(pos):
 f=pos.split();bm=bk=wm=wk=0
 for i,ch in enumerate(f[0]):
  if ch!='.':
   sq=i//4*8+i%4*2+i//4%2;b=1<<sq
   if ch=='b':bm|=b
   elif ch=='B':bk|=b
   elif ch=='w':wm|=b
   else:wk|=b
 return bm,bk,wm,wk,0 if f[1]=='b' else 1
def ch(pos,legal):
 bm,bk,wm,wk,sd=ps(pos)
 if len(legal)==1:return legal[0]
 root=[]
 for mv in legal:
  sq=[ord(mv[i])-97+(int(mv[i+1])-1)*8 for i in range(len(mv))[::2]]
  cp=0
  for a,b in zip(sq,sq[1:]):
   if abs(b-a)in(14,18):cp|=1<<(a+b)//2
  root.append((tuple(sq),cp))
 ND[0]=0;best=root[0][0]
 try:
  for d in range(1,13):
   sc=[];bv=-10**9
   for ph,cp in root:
    v=-Sr(*A(bm,bk,wm,wk,sd,ph,cp),sd^1,d-1,-10**9,-bv)
    sc.append((v,ph,cp))
    if v>bv:bv=v
   sc.sort(key=lambda t:-t[0])
   best=sc[0][1];root=[(p,c) for _,p,c in sc]
 except D:pass
 return ''.join(chr(s&7|97)+str(s//8+1) for s in best)
while 1:
 g=P("/game",{})
 if g.get("status")=="done":break
 if g.get("status")!="your_move":exit()
 while g.get("status")=="your_move":
  for mv in(ch(g["position"],g["legal_moves"]),g["legal_moves"][0]):
   h=P("/move",{"game":g["game"],"move":mv})
   if h.get("status")!="error":break
  else:exit()
  g=h
