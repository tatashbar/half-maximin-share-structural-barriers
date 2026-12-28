#!/usr/bin/env python3
"""Exact independent bitmask/automorphism replay for n8 h<=5 q4/q5 branches.
No generated input. Python integer/set combinatorics; no external solver.
"""
from itertools import combinations,combinations_with_replacement,permutations
from functools import lru_cache
from collections import Counter,defaultdict
import sys
N=8;T=[(3,(3,5,6)),(4,(3,5,9,14)),(5,(3,5,9,17,30)),(5,(3,5,25,14,22)),(5,tuple([3]+[1<<a|1<<b|1<<c for a in (0,1)for b,c in combinations((2,3,4),2)])),(5,tuple(sum(1<<x for x in P)for P in combinations(range(5),3)))]
can=[];O=[];M={};P=[];NEI=[];R=[];F=[];E=[];TAU=[];H=[];K=[]
for t,(h,W) in enumerate(T):
 def perm(U,p):return sum(1<<p[x]for x in range(h)if U>>x&1)
 A=[p for p in permutations(range(h))if {perm(w,p)for w in W}==set(W)]
 c={U:min(perm(U,p)for p in A)for U in range(1<<h)};can.append(c)
 Q=[w for w in W if w.bit_count()==2];P.append(Q)
 for U in sorted(set(c.values())):
  if any(not U&w for w in Q):continue
  M[t,U]=len(O);O.append((t,U));V=((1<<h)-1)^U
  nei={x:frozenset(y for y in range(h)if V>>y&1 and (1<<x|1<<y)in Q)for x in range(h)if U>>x&1};NEI.append(nei)
  R.append(tuple(sum(len(z)>=k for z in nei.values())for k in (1,2,3,4))+tuple(len(set.union(set(),*(set(z)for z in nei.values()if len(z)>=k)))for k in (1,2,3,4)))
  F.append(sum(not z for z in nei.values()));H.append(int(t==5));K.append(int(t==4 and U==1))
  S=[]
  for z in (3,4):
   wins=[w for w in W if w.bit_count()<=z and not w&U];tr=[X for X in range(1<<h)if not X&U and all(X&w for w in wins)];m=min(x.bit_count()for x in tr);S.append(m)
   if z==3:
    eligible=0
    for x in tr:
     if x.bit_count()==m:eligible|=x
    assert all((x&~eligible).bit_count()<=2*(x.bit_count()-m)for x in tr)
    E.append(eligible.bit_count())
  TAU.append(tuple(S))
assert len(O)==39
# canonical singleton special is mask1; double specials mask3; center occupancy mask1
assert O.count((4,1))==1 and O.count((4,3))==1

def sd(t,U):return M.get((t,can[t][U]))

def proof(q):
 B=2*q;k=N-q
 @lru_cache(None)
 def enum(n,b,h,l):
  if n==0:return [()]
  A=[]
  for i in range(l,len(O)):
   u=O[i][1].bit_count();g=H[i]
   if b>=u and h>=g and b-u>=max(0,n-1-(h-g)):A.extend((i,)+Q for Q in enum(n-1,b-u,h-g,i))
  return A
 states={(Q,B-sum(O[i][1].bit_count()for i in Q))for Q in enum(N,B,1,0)};enum.cache_clear()
 assert len(states)=={4:1077,5:22909}[q]
 r={s:tuple(sum(R[i][j]for i in s[0])for j in range(8))for s in states};tau={s:tuple(sum(TAU[i][j]for i in s[0])for j in range(2))for s in states};h={s:sum(H[i]for i in s[0])for s in states}
 cap={s:(B-r[s][1],)+(s[1]+sum(F[i]for i in s[0]),)*3+(999,)*4 for s in states}
 @lru_cache(None)
 def greedy(Q,d):
  if not Q:return True
  for j,(a,b)in enumerate(Q):
   if a>d:z=3
   elif b>d:z=4
   else:continue
   if greedy(Q[:j]+Q[j+1:],d+z):return True
  return False
 def mate(a,b,c,d):return all(x<=y for x,y in zip(a,d))and all(x<=y for x,y in zip(c,b))
 def filter(S,C):
  groups=defaultdict(list)
  for x in S:groups[r[x],C[x],tau[x],h[x]].append(x)
  V=sorted(groups);by=defaultdict(list)
  for j,z in enumerate(V):by[z[2]].append(j)
  keep=set();possible=0
  for P0 in combinations_with_replacement(sorted(by),k):
   if greedy(P0,0):continue
   def find(J):
    nonlocal possible
    a=len(J)
    if a==k:keep.update(J);possible+=1;return
    for j in by[P0[a]]:
     if a and P0[a]==P0[a-1]and j<J[-1]:continue
     if all(mate(*V[i][:2],*V[j][:2])for i in J):find(J+[j])
   find([])
  return {x for j in keep for x in groups[V[j]]},len(keep),possible
 S,nf,nt=filter(states,cap);counts=[len(S)];print('q',q,'initial',len(states),'after',len(S),nf,nt,flush=True)
 for it in range(100):
  def cap_one(s):
   Q,o=s;C=[o]*4;Y=[set()for _ in range(4)];inf=[o]*4
   for j,i in enumerate(Q):
    t,U=O[i];h0=T[t][0]
    for w,Z in NEI[i].items():
     d=len(Z)
     if d>=2:continue
     V=U^(1<<w);A=set();outside=False
     for x in range(h0):
      if U>>x&1 or (d and x not in Z):continue
      a=sd(t,V|1<<x)
      if a is not None and (tuple(sorted(Q[:j]+(a,)+Q[j+1:])),o)in S:A.add((j,x))
     a=sd(t,V)
     if not d and a is not None:
      L=list(Q);L[j]=a
      if (tuple(sorted(L)),o+1)in S:outside=True
      else:
       for ell,z in enumerate(Q):
        if ell==j:continue
        t1,U1=O[z]
        for x in range(T[t1][0]):
         if U1>>x&1:continue
         b=sd(t1,U1|1<<x);J=L.copy();J[ell]=b
         if b is not None and (tuple(sorted(J)),o)in S:A.add((ell,x))
     for k0 in range(1,5):
      if (d==0 or k0==1)and(outside or len(A)>=k0):
       C[k0-1]+=1
       if outside:inf[k0-1]+=1
       else:Y[k0-1].update(A)
   return tuple(C)+tuple(len(Z)+4*c for Z,c in zip(Y,inf))
  cap={x:cap_one(x)for x in S};V,nf,nt=filter(S,cap);counts.append(len(V));print('step',it+1,len(V),nf,nt,flush=True)
  if V==S:break
  S=V
 assert counts==({4:[58,42,42],5:[1447,620,442,403,396,396]}[q]),counts
 A=sorted(S)
 # Enumerate exact state tuples, rather than feature tuples. For q5 restrict high presence and use tau form.
 if q==5:
  # Feature tuple check suffices: all surviving triples with high consist of exactly one high and two low.
  feat=sorted(set((r[x],cap[x],tau[x],h[x])for x in A));patterns=Counter()
  for i,f in enumerate(feat):
   if not f[3]:continue
   candidates=[g for g in feat if mate(*f[:2],*g[:2])]
   for j,g in enumerate(candidates):
    for l in candidates[j:]:
     if not mate(*g[:2],*l[:2]) or greedy(tuple(sorted((f[2],g[2],l[2]))),0):continue
     patterns[tuple(sorted((f[3],g[3],l[3])))]+=1
  assert set(patterns)=={(0,0,1)},patterns
  low=[x for x in A if not h[x] and tau[x][0]<=3];assert len(low)==1
  Q,o=low[0];assert tau[low[0]][0]==3 and o==0 and Counter(O[i]for i in Q)=={(2,1):3,(4,1):3,(4,3):2}
  print('OK q5 final unique low state rich3, double-core2, singleton-core3',flush=True)
 else:
  # For every tuple with high and all pairwise compatibility, perform protected completion tests.
  F0={x:(sum(K[i]for i in x[0]),sum(E[i]for i in x[0]),tau[x][0],h[x])for x in A}
  good=0;bad=[];allc=0;t9=0
  for Q in combinations_with_replacement(A,4):
   if not any(h[x]for x in Q):continue
   if any(not mate(r[x],cap[x],r[y],cap[y])for x,y in combinations(Q,2)):continue
   if greedy(tuple(sorted(tau[x]for x in Q)),0):continue
   allc+=1;ok=False
   for R0,X,Y,Z in set(permutations(Q)):
    if not h[R0]:continue
    a,_,_,_=F0[X];b,_,_,_=F0[Y];c,e,t,_=F0[Z]
    if a and b>=5 and (t>8 or a*(4-2*(8-t))>e or a*(c-(8-t)-4)>c):ok=True;break
   if ok:good+=1;continue
   # Remaining states have one untouched majority5 and >=4 singleton-core free4 groups. If some t9, joint protected rescue as analytic text.
   assert all(h[x]==1 and F0[x][0]>=4 and Counter(O[i]for i in x[0])[(5,0)]==1 for x in Q)
   if any(tau[x][0]>8 for x in Q):t9+=1;continue
   assert sum(r[x][1]==2 for x in Q)>=3 and all(r[x][1]in (1,2)for x in Q)
   for x in Q:
    W,o=x;assert o==0 and sum(F[i]for i in W)==2 and Counter(O[i]for i in W)[(4,3)]==1
    # All nontakeable points are exactly the two occupied special core goods in double unique pair host.
    assert all(not F[i] or O[i]==(4,3) for i in W)
   bad.append(Q)
  assert (allc,good,t9,len(bad))==(1926,1797,113,16),(allc,good,t9,len(bad))
  print('OK q4 exact compatible state tuples',allc,'protected',good,'tau9 repair',t9,'N-pair exchange',len(bad),flush=True)
for q in map(int,sys.argv[1:]or['4','5']):proof(q)
