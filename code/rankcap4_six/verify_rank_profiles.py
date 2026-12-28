#!/usr/bin/env python3
"""Independent finite profile reduction for five rankcap4 residents and arbitrary
sixth target. Pure integer arithmetic; marked-point counts by each selected pair.
Uses the combinatorial lemmas of supplement/rankcap4_six.md and the output of
verify_pair_profiles.py and verify_saturation.py. Leaves homogeneous minrank2 q4 only, pending q4.
"""
from itertools import combinations_with_replacement,combinations,product
from functools import lru_cache
from collections import Counter
T=tuple((a,b,6-a-b)for a in range(7)for b in range(7-a))
INF=1000
def nextk(q,D):
 a,b,c=q
 for k,t in [(2,a),(3,a+b),(4,2*a+3*b+4*c)]:
  if D<t:return k
 return INF
@lru_cache(100000)
def end(Q,D):
 if not Q:return D
 out=INF
 for i,r in enumerate(Q):
  k=nextk(r,D)
  if k<INF:out=min(out,end(Q[:i]+Q[i+1:],D+k))
 return out
def gp(H):
 H=sorted(H);B=0
 for k in range(1,len(H)+1):
  if all(v>2*j for j,v in enumerate(H[-k:])):B=k
 if len(H)>=4 and H[-4]>=2:B=max(B,2)
 if len(H)>=4 and H[-4]>=3 and H[-1]>=4:B=max(B,3)
 if len(H)>=5 and H[-5]>=3:B=max(B,3)
 if len(H)>=5 and H[-5]>=5:B=max(B,4)
 return B
def boost(Q,D):
 H=[max(0,a-D)for a,b,c in Q];B=end(Q,D)
 for n in range(1,6):
  for J in combinations(range(5),n):
   for q in range(1,gp(H[i]for i in J)+1):
    U=[end(tuple(Q[i]for i in range(5)if i not in W),D+2*q)for W in combinations(J,q)if all(H[i]>0 for i in W)]
    if U:B=min(B,max(U))
 return B
def marked(Q,J):
 q=len(J);C=end(tuple(Q[i]for i in range(5)if i not in J),2*q)
 if C>=INF:return C,0
 # Each bad trace consumes c_e=0,1,2 marked goods of chosen edge e.
 # Keeping all untouched pairs, test residual greedy repack avoiding trace.
 cost={}
 for A in product(range(3),repeat=q):
  keep={i for i,c in zip(J,A)if c==0}
  R=tuple(Q[i]for i in range(5)if i not in keep)
  cost[A]=next((d for d in range(max(2,sum(A)),C+1)if end(R,d+2*len(keep))>=INF),C+1)
 @lru_cache(None)
 def dp(A,k):
  if k==0:return 0 if not any(A)else INF
  return min(cost[B]+dp(tuple(a-b for a,b in zip(A,B)),k-1)for B in product(*(range(a+1)for a in A)))
 return C,dp((2,)*q,6)
# Exact pair-only five-row profile exclusions, independently set enumerated.
badq3={tuple(map(int,s))for s in ['44455','44555','45555','44446','44456','44556','44466','44566','44666']}
types={(4,2,0):'A',(5,0,1):'B',(5,1,0):'C',(6,0,0):'D'}
def run():
 stats=Counter();B=[]
 for Q in combinations_with_replacement(T,5):
  stats['all']+=1;C=end(Q,0)
  if any(C<6*(d+1)and(d==1 or end(Q,d)<INF)for d in range(1,4)):stats['base']+=1;continue
  stats['base_remaining']+=1;C=boost(Q,0)
  if any(C<6*(d+1)and(d==1 or boost(Q,d)<INF)for d in range(1,5)):stats['boost']+=1;continue
  stats['boost_remaining']+=1
  if all(not a for a,b,c in Q):stats['adjacent']+=1;continue
  bad=[]
  for q in range(1,6):
   for J in combinations(range(5),q):
    if any(Q[i][0]==0 for i in J)or any(Q[i][0]>2*q for i in range(5)if i not in J):continue
    stats['marked_test']+=1
    C0,M=marked(Q,J)
    if M>C0:stats['marked']+=1;continue
    H=tuple(sorted(a for a,b,c in Q))
    if q==1 and min(H)>=2:stats['q1_pair_equality']+=1;continue
    if q==2 and min(H)>=3:stats['q2_five_three']+=1;continue
    if q==3 and min(H)>=5:stats['q3_near_saturation']+=1;continue
    if q==3 and H in badq3:stats['q3_pair_profiles']+=1;continue
    if q==3 and all(r in types for r in Q):
     W=''.join(sorted(types[r]for r in Q))
     if W.count('A')+W.count('B')>=4 and W.count('A')>=1:stats['q3_saturation']+=1;continue
    if q==4 and any(a<6 for a,b,c in Q):stats['q4_mixed']+=1;continue
    bad.append((q,J,C0,M))
  if bad:B.append((Q,bad))
 print('COUNTS',dict(stats),flush=True)
 print('REMAINING',len(B),B,flush=True)
 assert stats['all']==201376 and stats['base_remaining']==80 and stats['boost_remaining']==39
 assert len(B)==1 and B[0][0]==((6,0,0),)*5 and all(q==4 for q,J,C,M in B[0][1])
 print('OK only homogeneous full-pair maximum4 unresolved')
run()
