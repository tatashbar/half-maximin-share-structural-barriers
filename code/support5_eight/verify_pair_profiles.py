#!/usr/bin/env python3
"""Independent set-based q3 no-rainbow4 profile proof enumeration.
Direct set unions and candidate intersections; no generated input.
Canonical first row anchor pattern, actual old/fresh pair endpoints.
"""
import itertools as it,collections,functools,sys,time
F=frozenset;A=F(range(6));H=tuple(sorted(map(int,sys.argv[1:6])));time_limit=int(sys.argv[6]);st=time.monotonic();stats=collections.Counter()
fixed=[(F((2*i,2*i+1)),)for i in range(3)]
automorphisms=[[2*p[g//2]+((g%2)^sw[g//2])for g in range(6)]for p in it.permutations(range(3))for sw in it.product((0,1),repeat=3)]
def allpatterns(h):
 # partition chosen occupied anchors into singleton/double labels.
 for k in range(7-h):
  for B in it.combinations(range(6),2*k):
   def match(S):
    if not S:yield ();return
    a=min(S)
    for b in sorted(S-{a}):
     for L in match(S-{a,b}):yield ((a,b),)+L
   for D in match(set(B)):
    for S in it.combinations(sorted(A-F(B)),h-k):yield D,S
def canon(P):
 D,S=P
 return min((tuple(sorted(tuple(sorted((p[a],p[b])))for a,b in D)),tuple(sorted(p[a]for a in S)))for p in automorphisms)
def cmenus(h):
 for D,S in sorted(set(map(canon,allpatterns(h)))):
  C=tuple(F(x)for x in D)+tuple(F((a,6+j))for j,a in enumerate(S));yield C,6+len(S)
@functools.lru_cache(12000)
def union3(R,i):
 U=set()
 for rows in it.combinations([r for j,r in enumerate(R)if j!=i],3):
  for a,b,c in it.product(*rows):
   if not a&b and not a&c and not b&c:U.add(a|b|c)
 return tuple(U)
def packs(R,i):return union3(tuple(R),i)
def no4(R):
 # Every edge meets every disjoint 3-pack of other rows.
 return all(all(e&u for u in packs(R,i))for i,r in enumerate(R)for e in r)
def dmenus(R,h,N):
 U=packs(R,1)
 for D,S in allpatterns(h):
  L=tuple(F(e)for e in D)
  if any(any(not e&u for u in U)for e in L):continue
  def rec(k,B,used,n):
   if k==len(S):yield B,n;return
   for v in range(6,n+1):
    if v in used:continue
    e=F((S[k],v))
    if any(not e&u for u in U):continue
    R[1]=B+(e,)
    if no4(R):yield from rec(k+1,R[1],used|{v},n+int(v==n))
    R[1]=B
  R[1]=L
  if no4(R):yield from rec(0,L,set(),N)
 R[1]=()
@functools.lru_cache(12000)
def eligible(U,F0,N):
 old=set(range(N))-F0
 E=tuple(F(e)for e in it.combinations(sorted(old),2)if all(F(e)&u for u in U))
 fresh=tuple(a for a in sorted(old)if all(a in u for u in U))
 return E,fresh
@functools.lru_cache(12000)
def maxmatch(old,E,fresh):
 if not old:return 0
 v=min(old);S=old-{v};ans=maxmatch(S,E,fresh)+int(v in fresh)
 for e in E:
  if v in e and e<=old:ans=max(ans,1+maxmatch(old-e,E,fresh))
 return ans
def capacity(R,i,N):
 U=packs(R,i);x=R[i][0]
 if not U:return 6
 E,f=eligible(U,x,N)
 return 1+maxmatch(F(range(N))-x,E,f)
def owner(R,i,N,h):
 U=packs(R,i);x=R[i][0]
 E,f=eligible(U,x,N);opt=[(e,0)for e in E]+[(F((v,)),1)for v in f]
 if not U:opt.append((F(),2))
 def rec(j,B,used,n):
  if len(B)==h:yield B,n;return
  for p in range(j,len(opt)):
   e,k=opt[p]
   if e&used:continue
   e2=e|F(range(n,n+k));yield from rec(p if k==2 else p+1,B+(e2,),used|e2,n+k)
 yield from rec(0,(x,),x,N)
def run():
 for h1,h2 in sorted(set(it.combinations(H,2))):
  O=list(H);O.remove(h1);O.remove(h2)
  for O0 in sorted(set(it.permutations(O))):
   for C,N in cmenus(h1):
    R=[C,()]+fixed[:]
    for D,N2 in dmenus(R,h2,N):
     stats['normalized']+=1
     if time.monotonic()-st>time_limit:return'TIME'
     R[1]=D
     def grow(todo,n):
      if not todo:raise AssertionError(('PAIR FLAG',R))
      if time.monotonic()-st>time_limit:return'TIME'
      cap={i:capacity(R,i,n)-O0[i-2]for i in todo}
      if min(cap.values())<0:stats['reject']+=1;return
      i=min(cap,key=lambda j:cap[j]);old=R[i]
      for B,n2 in owner(R,i,n,O0[i-2]):
       stats['extend']+=1;R[i]=B
       if no4(R):
        ans=grow([j for j in todo if j!=i],n2)
        if ans=='TIME':return ans
      R[i]=old
     ans=grow([2,3,4],N2)
     if ans=='TIME':return ans
     R[1]=()
   union3.cache_clear();eligible.cache_clear();maxmatch.cache_clear()
  print('checked',h1,h2,stats,flush=True)
 return'OK'
ans=run();print(ans,H,stats,'seconds',time.monotonic()-st)
