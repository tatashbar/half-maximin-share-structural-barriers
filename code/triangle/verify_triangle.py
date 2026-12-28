#!/usr/bin/env python3
"""Independent physical set/signature replay and exact CNF reconstruction.
Uses universal GLOBAL 6^6 signatures, not the local-slice implementation.
"""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
from itertools import product,permutations
from collections import Counter
import json
D=json.load(open(HERE/'triangle_fullgrid_core.json'));B=D['B'];H=12;n=6;L=6**5;localfull=(1<<(L+2))-1;lowfull=(1<<L)-1
assert D['ell']==L and len(B)==36
A=[]
for i in range(n):
 row=B[6*i:6*i+6];assert len(row)==6 and all(len(s)==2 for s in row)and sorted(sum(row,[]))==list(range(H));omit=[]
 for j in range(3):
  T=set(range(3*j,3*j+3));assert set(row[j])<=T
  x,=T-set(row[j]);omit.append(x-3*j);assert x in row[j+3]and len(set(row[j+3])&set(range(9,12)))==1
 A.append(tuple(omit))
assert set(A)==set(permutations(range(3)))
# Base-6 global labels. Within row i's fixed host, enumerate other row labels little endian.
G=list(product(range(n),repeat=n));assert len(G)==n**n
local_index=[[sum(s[k]*n**p for p,k in enumerate(x for x in range(n)if x!=i))for s in G]for i in range(n)]
clauses=set();qv={};Q=[[]for _ in range(36)];V=1

def add(C):
 C=frozenset(C)
 if 1 in C or any(-x in C for x in C):return
 clauses.add(tuple(sorted(C-{-1})))

def val(b,S):
 # Forced local high-only/low-only threshold from assumptions, not reconstructed arbitrary rules.
 hi=S&3;lo=S>>2
 if b%6<3:
  if hi==3:return 1
  if hi==0:return -1
  if lo==lowfull:return 1
  if lo==0:return -1
 else:
  if lo==lowfull:return 1
  if lo==0:return -1
 return None

def query(b,S):
 global V
 assert not S&~localfull
 c=val(b,S);T=localfull^S;d=val(b,T)
 if c is not None:
  if d is not None:assert c==-d
  return c
 if d is not None:return -d
 a=min(S,T);sign=1 if a==S else -1
 if (b,a) not in qv:
  V+=1;qv[b,a]=V
  for U,l in ((a,V),(localfull^a,-V)):
   for W,k in Q[b]:
    if not U&~W:add([-l,k])
    if not W&~U:add([-k,l])
    if not U&W:add([-l,-k])
   Q[b].append((U,l))
 return sign*qv[b,a]

for idx,record in enumerate(D['core']):
 assert len(record)==6 and sorted(b//6 for b,h,c in record)==list(range(6))
 used=set();L0=[]
 for b,h,c in record:
  assert 0<=b<36 and 0<=h<=3
  X={g for k,g in enumerate(B[b])if h>>k&1};assert not X&used;used|=X
  if c:L0.append((b,h,c))
  else:assert b%6<3 and h==3
 assert len(L0)==3 and len({b//6 for b,h,c in L0})==3
 recip={}
 for pat in range(1,8):
  r=[k for k,(_,_,c)in enumerate(L0)if c&(1<<pat)]
  assert len(r)==1 and pat&(1<<r[0]);recip[pat]=r[0]
 assert all(c>0 and c&~254==0 for _,_,c in L0)
 low=[bytearray((L+7)//8)for _ in L0];A0=[0,0,0]
 # Each global signature is a single macro token, assigned to at most one eligible host.
 for t,s in enumerate(G):
  pat=sum(1<<r for r,(b,_,_)in enumerate(L0)if s[b//6]==b%6)
  if not pat:continue
  r=recip[pat];b=L0[r][0];assert s[b//6]==b%6
  a=local_index[b//6][t];low[r][a//8]|=1<<(a%8);A0[r]+=1
 M={b:h|(int.from_bytes(v,'little')<<2)for (b,h,c),v in zip(L0,low)}
 assert all((M[b]>>2).bit_count()==z for (b,_,_),z in zip(L0,A0))
 add([-query(b,M.get(b,h))for b,h,c in record])
with open(HERE/'triangle.cnf')as f:
 p=f.readline().split();nvar,nc=map(int,p[2:]);C={tuple(sorted(map(int,l.split()[:-1])))for l in f}
assert nvar==V and nc==len(C)==len(clauses)and C==clauses,(nvar,V,nc,len(clauses),len(C^clauses))
print('OK independent physical global signature replay',len(D['core']),'descriptors',V-1,'nonconstant variables',len(C),'exact matching clauses')
