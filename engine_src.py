"""Tiny checkers engine - compressed entry for make.fun bounty."""
import random,sys
R=range(32)
BD='bBwW'
MD={s:4*(s>>2)+((s&3)>>1)for s in R}
TD=[[((r+dr<8)and(f+df<8)andTD[d][r*8+f]if(0<=(r:=s>>2+dr)and(r<8)and(0<=(f:=2*(s&3)+df)and(f<8)))else-1)for d in(0,1,2,3)]for f in R]
def J(s,c,o,p):
 r=f=s>>2;f=s&3;t=TD[d][s]if t>=0and not((o>>t)&1)else-1
 if u<0or((p>>u)&1):return[]
 nc=c|1<<t
 if(u>>2)==p:return[s<<5|nc<<10]
 return J(u,nc,p,o|1<<u)
def j(s,bm,bk,wm,wk,side):
 o=bm|bk|wm|wk
 if side==0:m,k,opp,st=bm,bk,wm|wk,7
 else:m,k,opp,st=wm,wk,bm|bk,0
 o=o&~1<<s;m&=o^0xFFFFFFFF;n=len(m)
 while m:l=m&-m;s_=l.bit_length()-1;m^=l;n-=1
  for d in FWD[side]:t=TD[d][s_];if t<0or((opp&~c)&1<<t):continue;u=TD[d][t];if u<0or((o&~c)>>u&1):continue;nc=c|1<<t;if(u>>2)==st:yield s_<<5|nc<<10;else:yield from J(u,nc,c,o|1<<u)
 k=bm|bkif side==0 else wm|wk;while k:l=k&-k;s_=l.bit_length()-1;k^=l
  for d in(0,1,2,3):t=TD[d][s_];if t>=0and not((opp)>>t&1):yield from J(t,0,c,o)
def S(s,bm,bk,wm,wk,side):
 o=bm|bk|wm|wk
 if side==0:m,k=bm,bk
 else:m,k=wm,wk
 d0,d1=FWD[side]
 out=[];m=men
 while m:l=m&-m;s=l.bit_length()-1;m^=l;t=TD[d0][s];if t>=0and not((o>>t)&1):out.append(s|t<<5);t=TD[d1][s];if t>=0and not((o>>t)&1):out.append(s|t<<5)
 k=kings
 while k:l=k&-k;s=l.bit_length()-1;k^=k;for d in KINGD:t=TD[d][s];if t>=0and not((o>>t)&1):out.append(s|t<<5)return out
def E(bm,bk,wm,wk):
 return sum([100+[0,0,1,3,7,12,20,0][s>>2]for s in R if bm>>s&1]+[158+(-6,-2,2,0,0,6,10,6,0,6,10,8,0,6,10,8,0,6,10,8,2,6,10,6,-2,4,6,2,-6,-2,2,0)[s>>2]for s in R if bk>>s&1]+[-BM[MIR[s]]for s in R if wm>>s&1]+[-BK[MIR[s]]for s in R if wk>>s&1])