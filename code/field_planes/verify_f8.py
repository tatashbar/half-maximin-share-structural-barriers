#!/usr/bin/env python3
"""Independent GF(8) physical set replay and exact subset-DP private match counts."""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
import json,re
from itertools import combinations
from functools import lru_cache
N=8
# Polynomial product then reduction mod t^3+t+1 (binary 1011).
def mul(a,b):
 z=0
 for i in range(3):
  for j in range(3):
   if (a>>i&1)and(b>>j&1):z^=1<<(i+j)
 for k in range(4,2,-1):
  if z>>k&1:z^=11<<(k-3)
 return z
H=[tuple((p%8)^mul(i,p//8) for i in range(8))for p in range(64)]
ALL=set(range(8));FS={tuple(I)for I in combinations(range(8),4)}

def check(pname,cname,jname,delta,worlds):
 P=json.load(open(HERE/pname));D=json.load(open(HERE/cname));line=open(HERE/jname).read().splitlines()[1];m=re.fullmatch(r'const P=(\[.*\]), CERT=(\[.*\])',line);assert m and json.loads(m[1])==P and json.loads(m[2])==D
 assert len(P)==8 and all(set(x)==ALL and len(x)==8 for x in P)
 L=[tuple(P[i][x]for i,x in enumerate(h))for h in H];H0=[[{p for p,h in enumerate(H)if h[i]==b}for b in range(8)]for i in ALL];L0=[[{q for q,l in enumerate(L)if l[i]==b}for b in range(8)]for i in ALL]
 assert all(len(s)==8 for row in H0+L0 for s in row)
 match=[[{i for i in ALL if h[i]==l[i]}for l in L]for h in H]
 D0=0
 for i in ALL:
  for b in ALL:
   A=sorted(H0[i][b]);B=sorted(L0[i][b]);opts=[tuple(j for j,q in enumerate(B)if match[p][q]=={i})for p in A]
   @lru_cache(None)
   def m(j,W):
    if j==8:return 0
    return max([m(j+1,W)]+[1+m(j+1,W|1<<k)for k in opts[j]if not W>>k&1])
   D0+=8-m(0,0)
 assert D0==delta and len(D)==70 and {tuple(I)for I,Q in D}==FS
 cnt=0
 for I,Q in D:
  J=sorted(ALL-set(I));assert len(Q)==worlds
  seenH=set();seenL=set()
  for p,q,A,B in Q:
   assert len(A)==len(B)==4 and 0<=p<64 and 0<=q<64 and all(0<=x<64 for x in A+B)
   assert len(set(A))==len(set(B))==4 and not set(A)&seenH and not set(B)&seenL;seenH.update(A);seenL.update(B)
   U=set()
   for i,a in zip(I,A):
    assert match[a][q]=={i} and all(H[a][j]!=H[p][j]for j in J)
    T0={a}
    for k in I:
     if k==i:continue
     V=L0[i][H[a][i]]&L0[k][H[a][k]];assert len(V)==1;T0.add(64+next(iter(V)))
    assert not T0&U;U|=T0
   for j,b in zip(J,B):
    assert match[p][b]=={j} and all(L[b][i]!=L[q][i]for i in I)
    T0={64+b}
    for k in J:
     if k==j:continue
     V=H0[j][L[b][j]]&H0[k][L[b][k]];assert len(V)==1;T0.add(next(iter(V)))
    assert not T0&U;U|=T0
   cnt+=1
  assert len(seenH)==len(seenL)==4*worlds
 assert cnt==70*worlds
 print('OK independent GF8 set/DP check delta',delta,'all70 canonical row splits',cnt,'worlds; pairwise disjoint normal-anchor requirements per split')
check('f8_permutations_delta7.json','f8_certificate_delta7.json','verify_f8_delta7.js',7,8)
check('f8_permutations_delta12.json','f8_certificate_delta12.json','verify_f8_delta12.js',12,13)
