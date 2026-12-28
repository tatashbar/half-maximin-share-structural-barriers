#!/usr/bin/env python3
"""Verify exact count-closure derivation DAG and saturation independently.
Only elementary domination, prefix exchange, complementary cut and all-positive exclusion.
"""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
from itertools import combinations_with_replacement,combinations,product
from collections import Counter
import json
n=6
D=json.load(open(HERE/'stock_closure.json'))['zeros']
def fmt(p):return tuple(sorted(p,reverse=True))
P={fmt(p)for p in combinations_with_replacement(range(n+1),n)};assert len(P)==924
base={p for p in P if min(p)>0};Z=set();stats=Counter()
def bad(q):return max(q)>n or fmt(q)in Z
for key,r in D:
 p=tuple(key);assert p in P and p==fmt(p)and p not in Z
 if r.get('base'):assert p in base;stats['base']+=1
 elif r['type']=='dom':
  q=tuple(r['q']);assert any(tuple(x-int(i==j)for j,x in enumerate(p))==q for i in range(n)if p[i]>0)and bad(q)
 elif r['type']=='rainbow':
  assert p[4]>0 and p[5]==0
  q=tuple(max(0,x-1)for x in p[:5])+(6,);assert tuple(r['q'])==q and bad(q)
 elif r['type']=='cut':
  i=r['i'];S=r['s'];assert 0<=i<n and len(S)==n and S[i]==0 and all(0<=a<=b for a,b in zip(S,p))
  cap=n-p[i];assert len(r['cases'])==cap+1
  for h,Q in enumerate(r['cases']):
   a=tuple((p[j]+h if j==i else p[j]-S[j])for j in range(n))
   b=tuple((n-h if j==i else S[j])for j in range(n))
   assert tuple(Q)in (a,b) and bad(Q)
 else:raise AssertionError(r)
 if not r.get('base'):stats[r['type']]+=1
 Z.add(p)
assert base<=Z and len(Z)==670
# Independent completeness check for this abstraction: no compatible rule on any survivor.
A=P-Z
for p in A:
 for i,x in enumerate(p):
  if x:assert not bad(tuple(a-int(i==j)for j,a in enumerate(p)))
 if p[4]>0:
  assert not bad(tuple(max(0,x-1)for x in p[:5])+(6,))
 for i in range(n):
  cap=n-p[i]
  for S0 in product(*(range(p[j]+1)for j in range(n)if i!=j)):
   S=list(S0);S.insert(i,0)
   # At least one possible complement count has both resulting profiles not excluded.
   assert any(not bad(tuple(p[j]+h if j==i else p[j]-S[j]for j in range(n)))and not bad(tuple(n-h if j==i else S[j]for j in range(n)))for h in range(cap+1))
assert max(map(sum,A))==19 and {p for p in A if sum(p)==19}=={(6,6,6,1,0,0),(6,6,5,2,0,0)}
print('OK all 670 DAG entries and exact 254-survivor saturation; NO cube or cap premise',dict(stats),'max19 6661/6652')
