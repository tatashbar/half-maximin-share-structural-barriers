#!/usr/bin/env python3
"""Independent set verifier, no forced transmission of opposite-anchor leaves.
Enumerate all row menus canonically, test pairwise disjoint triples explicitly.
"""
import itertools as it,collections
F=frozenset;A=F(range(4));stats=collections.Counter()
fixed=[[F((0,1))],[F((2,3))]]
def exists3(rows):
 for x,y,z in it.combinations(rows,3):
  for a,b,c in it.product(x,y,z):
   if not a&b and not a&c and not b&c:return True
 return False
def allchoices(V):
 # each of 3 disjoint edges hits four original anchors; either 3 singles
 # one anchor unused, or one double plus 2 singles.
 for ex in [(x,)for x in A]+list(it.combinations(A,2)):
  rem=sorted(A-F(ex));base=[F(ex)]if len(ex)==2 else []
  def go(k,used,B,N):
   if k==len(rem):yield B,N;return
   for v in range(4,N+1):
    if v in used:continue
    yield from go(k+1,used|{v},B+[F((rem[k],v))],N+int(v==N))
  yield from go(0,set(),base,V)
def owner_choices(rows,i,N):
 fixed=rows[i][0]
 # any pair of distinct other rows can serve two colors; own remaining
 # winning edge must intersect every such disjoint pair union.
 union={a|b for x,y in it.combinations([R for j,R in enumerate(rows)if i!=j],2)for a,b in it.product(x,y)if not a&b}
 # canonical DFS on edges including possible new points; fresh labels
 # assigned independently for disjoint pairs since each intersects old union.
 def rec(B,U,M):
  if len(B)==3:yield B,M;return
  for x,y in it.combinations(range(M+1),2):
   if x>=N and y>=N:continue
   e=F((x,y))
   if e&U or any(not e&s for s in union):continue
   yield from rec(B+[e],U|e,M+int(y==M))
 yield from rec([fixed],fixed,N)
def run():
 for ex in ((0,),(0,1),(0,2)):
  a=sorted(A-F(ex));C=[F(ex)]if len(ex)==2 else []
  C+=[F((w,4+j))for j,w in enumerate(a)]
  for D,N in allchoices(4+len(a)):
   stats['CD']+=1
   if exists3([C,D]+fixed):continue
   for E,M in allchoices(N):
    stats['CDE']+=1
    R=[C,D,E]+[x[:]for x in fixed]
    if exists3(R):continue
    stats['CDE_feasible']+=1
    P=list(owner_choices(R,3,M));Q=next(owner_choices(R,4,M),None)
    if not P or Q is None:continue
    for S,T in P:
     R[3]=S;stats['extend']+=1
     for Z,U in owner_choices(R,4,T):
      R[4]=Z
      assert exists3(R),('counterexample',R)
     R[4]=fixed[1]
    R[3]=fixed[0]
 print('OK independent exact five rows of three pairs',stats)
if __name__=='__main__':run()
