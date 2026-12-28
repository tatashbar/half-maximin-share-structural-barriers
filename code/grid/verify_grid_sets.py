#!/usr/bin/env python3
"""Global physical set replay of sixteen Horn contradictions, independent bitmask checker."""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
from itertools import product,combinations
import json
n=6;H=frozenset(range(18));G=list(product(range(n),repeat=n));L=[[frozenset(18+t for t,s in enumerate(G)if s[i]==j)for j in range(n)]for i in range(n)];assert all(set.union(set(),*map(set,row))==set(range(18,18+6**6))for row in L)
R=[]
for i in range(4):
 row=[]
 for d,j in product(range(2),range(3)):row.append(frozenset(9*d+3*x+y for x,y in product(range(3),repeat=2)if (x if i<2 else y)==j))
 R.append(row)
U={frozenset().union(*Q)for Q in product(*R)if all(not a&b for a,b in combinations(Q,2))};assert len(U)==18 and all(len(x)==12 for x in U)
I={a&b for a in U for b in U};S=[]
for k in range(4):S.append({frozenset(x)for x in combinations(H,k)if all(frozenset(x)&z for z in I)})
assert tuple(map(len,S))==(0,0,0,12)
P=[]
for a,b in product((1,2),repeat=2):
 Q=[frozenset(9*d+3*x+y for x,y in product(range(3),repeat=2)if (y-(a,b)[d]*x)%3==j)for d,j in product(range(2),range(3))];assert all(w in S[3]for w in Q);P.append(Q)
# Independently enumerate partitions by unordered combinations (12 choose6).
assert {frozenset(Q)for Q in combinations(S[3],6)if frozenset().union(*Q)==H}=={frozenset(x)for x in P}
D=json.load(open(HERE/'grid_n6_certificates.json'));assert sorted(x['profile']for x in D)==list(range(16));nodes=0
for e in D:
 k=e['profile'];High=R+[P[k//4],P[k%4]];assert [[sum(1<<x for x in H0)for H0 in Q]for Q in High]==e['high']
 H0=[[a|b for a,b in zip(row,lo)]for row,lo in zip(High,L)]
 seen={};assert len(e['ids'])==len(e['nodes'])==len(set(e['ids']))
 for u,(i,j,w,c)in zip(e['ids'],e['nodes']):
  assert 0<=i<n and 0<=j<n
  if c[0]=='cheap':assert i<4;V=High[i][j]
  elif c[0]=='cohigh':
   assert i==4;X=frozenset(x for x in H if w>>x&1);assert X<=High[i][j]and len(High[i][j]-X)==2;V=X|L[i][j]
  else:
   assert c[0]=='prefix';ref=[seen[x]for x in c[1]];assert len(ref)==5 and {a for a,b,w0 in ref}==set(range(n))-{i}
   assert all(not a[2]&b[2]for a,b in combinations(ref,2));V=frozenset().union(*(x[2]for x in ref))&H0[i][j]
  assert V<=H0[i][j] and sum(1<<x for x in V&H)==w
  seen[u]=(i,j,V)
 a,b=[seen[x]for x in e['conflict']];assert a[:2]==b[:2]and not a[2]&b[2]
 nodes+=len(seen)
 print('profile',k,'OK',len(seen),'ancestors',flush=True)
print('OK independent set replay',len(U),'stock unions',len(S[3]),'triples',len(P),'partitions',len(D),'profiles',nodes,'total authenticated derivation nodes')
