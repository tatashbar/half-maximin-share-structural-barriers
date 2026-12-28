#!/usr/bin/env python3
"""Independent exhaustive normalized monotone selfdual game classification h<=5.
All truth choices enumerated exactly.
"""
import itertools as I,collections
def bit(S):return sum(1<<i for i in S)
def canon(m,F):
 return min(tuple(sorted(bit(p[i]for i in range(m)if e>>i&1)for e in F))for p in I.permutations(range(m)))
def minwins(W,m):
 return [s for s in range(1,1<<m)if W[s]and all(not W[s^(1<<j)]for j in range(m)if s>>j&1)]
def cls(m,sets):return (m,canon(m,[bit(s)for s in sets]))
T={}
T[cls(1,[(0,)])]='dictator'
T[cls(3,list(I.combinations(range(3),2))) ]='triangle'
for L in (3,4):
 T[cls(L+1,[(0,j)for j in range(1,L+1)]+[tuple(range(1,L+1))])]=f'full{L}-star'
T[cls(5,list(I.combinations(range(5),3))) ]='majority5'
T[cls(5,[(0,1),(0,2),(0,3,4),(1,2,3),(1,2,4)])]='bridge'
T[cls(5,[(0,1)]+[(a,b,c)for a in (0,1)for b,c in I.combinations((2,3,4),2)])]='unique-pair'
tot=collections.Counter();seen=set()
for h in range(1,6):
 M=(1<<h)-1;P=[s for s in range(1,M)if s<(M^s)];num=0;out=collections.Counter()
 for code in range(1<<len(P)):
  W=[False]*(M+1);W[M]=True
  for i,s in enumerate(P):W[s]=bool(code>>i&1);W[M^s]=not W[s]
  if any(W[s]and not W[s|1<<j]for s in range(M+1)for j in range(h)if not s>>j&1):continue
  num+=1
  R=[j for j in range(h)if any(W[s]!=W[s|1<<j]for s in range(M+1)if not s>>j&1)]
  z=len(R);B=[W[bit(R[k]for k in range(z)if s>>k&1)]for s in range(1<<z)]
  key=(z,canon(z,minwins(B,z)));assert key in T,(h,key)
  seen.add(key);out[T[key]]+=1
 print('h',h,'normalized monotone selfdual',num,'types',dict(sorted(out.items())))
 tot[h]=num
assert seen==set(T)
assert [tot[h]for h in range(1,6)]==[1,2,4,12,81]
print('OK all 7 relevant types')
