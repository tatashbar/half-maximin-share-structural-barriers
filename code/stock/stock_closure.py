#!/usr/bin/env python3
"""Exact count-only closure WITHOUT cube premise or upper-M cap; valid elementary rules only."""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
from itertools import combinations_with_replacement,product
from functools import lru_cache
from collections import Counter
import json
n=6;P=sorted({tuple(sorted(p,reverse=True))for p in combinations_with_replacement(range(n+1),n)},key=lambda p:(sum(p),p));Z={p:{'base':True}for p in P if min(p)>0}
def canon(p):return tuple(sorted(p,reverse=True))
def bad(p):return max(p)>n or canon(p)in Z
rows=[]
while True:
 step=Counter()
 for p in P:
  if p in Z:continue
  reason=None
  for i,x in enumerate(p):
   if x:
    q=tuple(v-int(j==i)for j,v in enumerate(p))
    if bad(q):reason={'type':'dom','q':q};break
  if not reason and p[4]>0:
   q=tuple(max(0,x-1)for x in p[:5])+(6,)
   if bad(q):reason={'type':'rainbow','q':q}
  if not reason:
   done=set()
   for i,x in enumerate(p):
    if x in done:continue
    done.add(x);cap=n-x
    for S0 in product(*(range(p[j]+1)for j in range(n)if i!=j)):
     S=list(S0);S.insert(i,0);C=[]
     for h in range(cap+1):
      a=tuple(p[j]+h if j==i else p[j]-S[j]for j in range(n));b=tuple(n-h if j==i else S[j]for j in range(n))
      if bad(a):C.append(a)
      elif bad(b):C.append(b)
      else:break
     else:reason={'type':'cut','i':i,'s':S,'cases':C};break
    if reason:break
  if reason:Z[p]=reason;step[reason['type']]+=1
 rows.append(dict(step));print('step',len(Z),step,flush=True)
 if not step:break
M=[p for p in Z if all(not p[i]or not bad(tuple(v-int(i==j)for j,v in enumerate(p)))for i in range(n))];A=set(P)-set(Z);m=max(map(sum,A));print('total zeros',len(Z),'max',m,'minimal',M,'maxsurvive',[x for x in A if sum(x)==m]);json.dump({'rounds':rows,'zeros':[[p,r]for p,r in Z.items()],'minimal':M},open(HERE/'stock_closure.json','w'))
