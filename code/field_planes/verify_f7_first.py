#!/usr/bin/env python3
"""Independent physical-set replay of the 2SAT F7 implication certificate."""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
from itertools import combinations
import json,re
p=open(HERE/'verify_f7_first.js').read().splitlines()[1]
m=re.fullmatch(r'const P=(\[.*\]), E=(\[.*\]), paths=(\[.*\])',p);assert m
P,E,paths=map(json.loads,m.groups());assert all(sorted(x)==list(range(7))for x in P)and all(0<=x<7 for x in E)
W=[]
for c in (0,1):
 for x in range(7):
  for y in range(7):
   L=[(y-i*x)%7 for i in range(6)]
   if c:L=[P[i][b]for i,b in enumerate(L)]
   W.append(tuple(None if b==E[i]else b-int(b>E[i])for i,b in enumerate(L)))
G=[tuple(t for t,s in enumerate(W)if s[i]==j)for i in range(6)for j in range(6)];assert all(len(x)==14 for x in G)
ALL=(1<<14)-1
def mask(b,x):assert 0<=b<36 and 0<=x<=ALL;return {g for k,g in enumerate(G[b])if x>>k&1}
prev=[];stocks=0
for T in paths:
 prev.append(((T[0][1],T[0][2]),(T[-1][3],T[-1][4])))
 for k,desc in enumerate(T):
  tag,g,x,h,y,*L=desc
  if k:assert tuple(T[k-1][3:5])==(g,x)
  X=mask(g,x);Y=mask(h,y)
  if tag=='MONO':assert not L and g==h and X<=Y;continue
  assert tag=='STOCK'and len(L)==1 and g//6!=h//6;Y=set(G[h])-Y;assert not X&Y
  A=L[0];assert len(A)==4 and len({i for i,j in A})==4 and {i for i,j in A}|{g//6,h//6}==set(range(6))
  assert all(0<=j<6 for i,j in A)
  S=[set(G[6*i+j])-(X|Y)for i,j in A]
  for r in range(1,5):
   for T0 in combinations(S,r):assert len(set.union(*T0))>=12*r
  stocks+=1
assert len(paths)==2 and prev[0][0]==prev[1][1] and prev[0][1]==prev[1][0]
(g,x),(h,y)=prev[0];assert g==h and mask(g,x).isdisjoint(mask(h,y))and mask(g,x)|mask(h,y)==set(G[g])
print('OK independent F7 implication chains',list(map(len,paths)),stocks,'Hall-verified physically disjoint stock implications; assumes true minrank>=3 on 14-good local carriers')
