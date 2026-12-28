#!/usr/bin/env python3
"""Independent physical set replay of q4 colored representative obstruction.
No imported generator. Check all actual three/four pair choices, canonical
target-bin orbits and old/fresh pair templates; exact finite search.
"""
import itertools as it,collections,time,functools,sys
F=frozenset;V=F(range(8));fixed=[(F((2*j,2*j+1)),)for j in range(4)]
st=time.monotonic();sec=int(sys.argv[1])if len(sys.argv)>1 else 900;stats=collections.Counter()
def pack(R):
 for L in it.product(*R):
  U=F().union(*L)
  if len(U)==2*len(L):yield U,L
def labels(U,K):
 H=[0]*6
 for g in U:H[K[g]]+=1
 return H
def four(R,i,K):
 Q=[]
 for U,L in pack([r for j,r in enumerate(R)if j!=i]):
  H=labels(U,K)
  if sorted(H)!=[1,1,1,1,2,2]:return None
  sing=F(j for j,h in enumerate(H)if h==1);req=F()
  for e in L:
   for z in e:
    if H[K[z]]==2:req|=e-{z}
  Q.append((U,req,sing))
 return tuple(set(Q))
def check(R,K,full):
 for i,r in enumerate(R):
  Q=four(R,i,K)
  if Q is None:return False
  for U,A,S in Q:
   covered=F()
   for e in r:
    if not e&U:return False
    for a in e&A:
     b=next(iter(e-{a}))
     if b in U or K[b]not in S:return False
     covered=covered|{a}
   if i in full and covered!=A:return False
 return True
def orbits():
 allP=set()
 for D in it.combinations(range(8),4):
  a,*R=D
  for b in R:allP.add(F((F((a,b)),F(set(R)-{b}))))
 left=set(allP);reps=[]
 while left:
  P=min(left,key=lambda P:sorted(tuple(sorted(x))for x in P));reps.append(P);orbit=set()
  for order in it.permutations(range(4)):
   for swap in it.product((0,1),repeat=4):
    p={g:2*order[g//2]+((g%2)^swap[g//2])for g in V}
    orbit.add(F(F(p[g]for g in x)for x in P))
  assert orbit<=allP
  left-=orbit
 assert len(allP)==210 and len(reps)==5
 return reps
def initial():
 for P in orbits():
  B=sorted(P,key=lambda e:tuple(sorted(e)));D=F().union(*B);S=sorted(V-D)
  K=[0]*8
  for a,g in enumerate(S):K[g]=a
  for a,e in enumerate(B):
   for g in e:K[g]=4+a
  A=sorted(g^1 for g in D);N=sorted(V-F(A));a,*R=N
  # Enumerate all independently chosen one-pair reps for six physical hosts.
  for colors in it.product(range(4),repeat=4):
   X=[F((g,8+a))for a,g in enumerate(A)];K1=K+list(colors)
   for b in R:
    groups=[F((a,b)),F(set(R)-{b})]
    for mode in it.product(range(3),repeat=2):
     L=X[:];K2=K1[:]
     for G,k in zip(groups,mode):
      if k==0:L.append(G)
      else:
       g=sorted(G)[k-1];L.append(F((g,len(K2))));K2.append(K[g^1])
     yield tuple(L),K2
def candidates(R,i,K):
 n=len(K);x=R[i][0];Q=four(R,i,K)
 if Q is None:return None
 # For every disjoint 3-pack of other rows, precompute exactly which two
 # endpoint labels can complete its target histogram.
 Z={}
 for rr in it.combinations([r for j,r in enumerate(R)if j!=i],3):
  for U,L in pack(rr):
   if U in Z:continue
   H=labels(U,K);S=set()
   if max(H)<=2:
    for a,b in it.combinations_with_replacement(range(6),2):
     J=H[:];J[a]+=1;J[b]+=1
     if sorted(J)==[1,1,1,1,2,2]:S.add((a,b))
   Z[U]=S
 need=F().union(*(A for U,A,S in Q))
 def ok(e,colors):
  old=F(g for g in e if g<n)
  for U,A,S in Q:
   if not old&U:return False
   for a in old&A:
    pos=0 if e[0]==a else 1;b=e[1-pos]
    if b in U or colors[1-pos]not in S:return False
  L=tuple(sorted(colors))
  return all(old&U or L in S for U,S in Z.items())
 old=sorted(set(range(n))-x);O=[]
 for a,b in it.combinations(old,2):
  if ok((a,b),(K[a],K[b])):O.append((F((a,b)),()))
 for a in old:
  for b in range(6):
   if ok((a,n),(K[a],b)):O.append((F((a,)),(b,)))
 if not Q:
  for A in it.combinations_with_replacement(range(6),2):
   if ok((n,n+1),A):O.append((F(),A))
 if not need<=x|F().union(*(e for e,c in O)):return None
 # Capacity bound: ordinary exact maximum matching of all permitted old
 # edges, with distinct unlimited fresh neighbors at eligible old vertices.
 if any(not e for e,c in O):cap=6
 else:
  E=[e for e,c in O if len(e)==2];fresh=F().union(*(e for e,c in O if c))
  @functools.lru_cache(None)
  def match(S):
   if not S:return 0
   v=min(S);out=match(S-{v})+int(v in fresh)
   for e in E:
    if v in e and e<=S:out=max(out,1+match(S-e))
   return out
  cap=1+match(F(old))
 if cap<6:return None
 return O,need,cap
def menus(R,i,K,Z):
 O,A,cap=Z;x=R[i][0]
 # Required anchors choose first missing one; remaining pairs chosen in
 # canonical template order. Each template has an old subset plus 0,1,2
 # fresh points, whose colors are explicit and whose labels are independent.
 def go(L,used,K,j):
  if len(L)==6:
   if A<=used:yield tuple(L),K
   return
  miss=A-used
  choices=[z for z,(e,c)in enumerate(O)if min(miss)in e]if miss else range(j,len(O))
  for z in choices:
   e,c=O[z]
   if e&used:continue
   e1=e|F(range(len(K),len(K)+len(c)))
   yield from go(L+[e1],used|e1,K+list(c),0 if miss else(z if not e else z+1))
 yield from go([x],x,K,0)
def run():
 for C,K in initial():
  stats['normalized']+=1
  if time.monotonic()-st>sec:return'TIME'
  R=[C]+fixed[:]
  if not check(R,K,{0}):stats['root_reject']+=1;continue
  def grow(todo,K):
   if time.monotonic()-st>sec:return'TIME'
   if not todo:raise AssertionError(('ABSTRACT SAT',R,K))
   Z={i:candidates(R,i,K)for i in todo}
   if None in Z.values():stats['capacity_reject']+=1;return
   i=min(todo,key=lambda i:(Z[i][-1],len(Z[i][0])));old=R[i];nxt=[j for j in todo if j!=i]
   for B,K1 in menus(R,i,K,Z[i]):
    stats['extend']+=1;R[i]=B
    if check(R,K1,set(range(5))-set(nxt)):
     if grow(nxt,K1)=='TIME':return'TIME'
   R[i]=old
  ans=grow([1,2,3,4],K)
  if ans=='TIME':return ans
  if stats['normalized']%1000==0:print('progress',stats,flush=True)
 return'OK'
ans=run();print(ans,stats,'seconds',time.monotonic()-st,flush=True)
if ans=='OK':assert stats['normalized']==34560
