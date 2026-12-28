#!/usr/bin/env python3
"""Independent physical-set verifier of exact max3 cheap-pack saturation.
No imported search code; all constraints evaluated by enumerating actual
disjoint pair triples. Old-subset/fresh-padding canonical extension.
"""
import itertools as it,collections,time,sys
F=frozenset;A=F(range(6));Hpair={'A':4,'B':5,'C':5,'D':6}
fixed=[[F((2*j,2*j+1))]for j in range(3)];stats=collections.Counter()
T=''.join(sorted(sys.argv[1]));start=time.monotonic();timeout=int(sys.argv[2])if len(sys.argv)>2 else 180
def pools(R,i):
 U=set()
 for a,b,c in it.combinations([r for j,r in enumerate(R)if j!=i],3):
  for x,y,z in it.product(a,b,c):
   if len(x)==len(y)==len(z)==2 and not x&y and not x&z and not y&z:U.add(x|y|z)
 return U
def good(x,U,t):return all(len(x&u)==1 if t!='B'else bool(x&u)for u in U)
def check(R,H):
 return all(good(x,pools(R,i),H[i])for i,r in enumerate(R)for x in r)
def cmenus(t):
 if t=='B':
  for double,missing in [(None,0),((0,1),None),((0,2),None)]:
   blocked=F(double)if double else F((missing,));R=[F(double)]if double else [];n=6
   for a in sorted(A-blocked):R.append(F((a,n)));n+=1
   yield R,n
  return
 P=set()
 auto=[[2*p[a//2]+((a%2)^sw[a//2])for a in range(6)]for p in it.permutations(range(3))for sw in it.product((0,1),repeat=3)]
 for S in it.combinations(range(6),Hpair[t]):
  P.add(min(tuple(sorted(a[g]for g in S))for a in auto))
 for S in sorted(P):
  R=[];n=6
  for a in range(6):
   size=2 if a in S else 3;R.append(F((a,*range(n,n+size-1))));n+=size-1
  yield R,n
def dpatterns(t):
 if t=='B':
  for missing in range(6):yield [(F((a,)),2)for a in range(6)if a!=missing]
  for x,y in it.combinations(range(6),2):yield [(F((x,y)),2)]+[(F((a,)),2)for a in range(6)if a not in (x,y)]
 else:
  for S in it.combinations(range(6),Hpair[t]):yield [(F((a,)),2 if a in S else 3)for a in range(6)]
def dmenus(R,H,N):
 # D row at position1. Its candidate reps must hit all existing packs
 # omitting D (derived directly, no mate leaf transmission formulas).
 U=pools(R,1)
 for P in dpatterns(H[1]):
  def rec(j,L,used,n):
   if j==len(P):yield L,n;return
   S,k=P[j];r=k-len(S)
   for f in range(r+1):
    for Z in it.combinations([g for g in range(6,n)if g not in used],r-f):
     e=S|F(Z)|F(range(n,n+f))
     if not good(e,U,H[1]):continue
     R[1]=L+[e]
     if check(R,H):yield from rec(j+1,L+[e],used|e,n+f)
     R[1]=L
  yield from rec(0,[],set(),N)
 R[1]=[]
def owner(R,H,i,N):
 U=pools(R,i);assert U
 old=R[i][0];t=H[i]
 if not good(old,U,t):return
 if t!='B':
  ref=min(U,key=lambda u:tuple(sorted(u)));groups=[]
  # enumerate each unoccupied ref anchor's representative from old
  # nonreference goods, plus fresh padding. No other anchor can occur.
  elig=sorted(set(range(N))-ref-old)
  for a in sorted(ref-old):
   D=[]
   for k in (2,3):
    if k==3 and Hpair[t]==6:continue
    for z in range(k):
     for S in it.combinations(elig,z):
      M=F((a,*S))
      if good(M,U,t):D.append((M,k-z-1,k))
   if not D:return
   groups.append(D)
  def rec(j,L,used,n,h):
   if j==len(groups):
    if h==Hpair[t]:yield L,n
    return
   for M,f,k in groups[j]:
    if M&used:continue
    h2=h+int(k==2)
    if h2>Hpair[t] or h2+len(groups)-j-1<Hpair[t]:continue
    e=M|F(range(n,n+f));yield from rec(j+1,L+[e],used|e,n+f,h2)
  yield from rec(0,[old],old,N,1)
 else:
  Z=[]
  for k in (1,2):
   for e0 in it.combinations(sorted(set(range(N))-old),k):
    e=F(e0)
    if good(e,U,t):Z.append((e,2-k))
  def rec(j,L,used,n):
   if len(L)==5:yield L,n;return
   for z in range(j,len(Z)):
    e,f=Z[z]
    if e&used:continue
    e2=e|F(range(n,n+f));yield from rec(z+1,L+[e2],used|e2,n+f)
  yield from rec(0,[old],old,N)
def run():
 for t1,t2 in sorted(set(it.combinations(T,2))):
  z=list(T);z.remove(t1);z.remove(t2)
  for O in sorted(set(it.permutations(z))):
   H=(t1,t2)+O
   for C,N in cmenus(t1):
    R=[C,[]]+[r[:]for r in fixed]
    for D,N2 in dmenus(R,H,N):
     stats['normalized']+=1
     if time.monotonic()-start>timeout:return'TIME'
     R[1]=D
     assert check(R,H)
     def grow(todo,n):
      if time.monotonic()-start>timeout:return'TIME'
      if not todo:raise AssertionError(('ABSTRACT SAT',H,R))
      live=[i for i in todo if pools(R,i)]
      if not live:raise AssertionError(('UNKNOWN no owner pool',H,R))
      # independent first-eligible order, but precheck each capacity.
      if any(next(owner(R,H,i,n),None) is None for i in live):stats['prune']+=1;return
      i=live[0];old=R[i]
      for L,n2 in owner(R,H,i,n):
       R[i]=L;stats['extend']+=1
       if check(R,H):
        ans=grow([j for j in todo if j!=i],n2)
        if ans=='TIME':return ans
      R[i]=old
     ans=grow([2,3,4],N2)
     if ans=='TIME':return ans
     R[1]=[]
  print('checked omitted',t1,t2,stats,flush=True)
 return'OK'
ans=run();print(ans,T,stats,'seconds',time.monotonic()-start,flush=True)
