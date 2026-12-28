#!/usr/bin/env python3
"""Enumerate EVERY labelled complete optimum at the unique critical weights.
Output 12 owner digits (1..5), k_i counts, and all agents left unserved, and a serving witness.
No floating arithmetic, no pruning except exact suffix-optimum DP.
"""
import json,csv,sys
from pathlib import Path
from functools import lru_cache
from collections import Counter

def check(ok,msg):
 if not ok:raise ValueError(msg)
def run(d,out):
 m=d['m'];A=d['agents'];n=len(A);full=(1<<m)-1;w=(4,5,5,5,5)
 check((n,m)==(5,12),'fixture mismatch')
 K=[]
 for ag in A:
  seen=set();T=[0]*(full+1);check(len(ag)==n,'wrong blocks')
  for b in ag:
   G=b['goods'];W=b['minimal'];B=(1<<len(G))-1
   check(G and len(set(G))==len(G) and not(seen&set(G)) and all(0<=g<m for g in G),'block overlap/range');seen.update(G)
   Q=[any(s&u==u for u in W)for s in range(B+1)];check(all(Q[s]!=Q[B^s] for s in range(B+1)),'not selfdual')
   for S in range(full+1):T[S]+=Q[sum(1<<k for k,g in enumerate(G) if S>>g&1)]
  K.append(T)
 def subs(F):
  s=F
  while True:
   yield s
   if not s:return
   s=(s-1)&F
 @lru_cache(None)
 def best(i,F,serve):
  if i==n:return 0 if F==0 else -10**9
  return max((w[i]*K[i][S]+best(i+1,F^S,serve)for S in ([F]if i==n-1 else subs(F))if not serve or K[i][S]>0),default=-10**9)
 check(best(0,full,False)==35 and best(0,full,True)==34,'wrong optimum')
 def rec(i,F,parts,serve):
  if i==n:yield parts;return
  target=best(i,F,serve)
  for S in ([F]if i==n-1 else subs(F)):
   if serve and K[i][S]==0:continue
   if w[i]*K[i][S]+best(i+1,F^S,serve)==target:
    yield from rec(i+1,F^S,parts+(S,),serve)
 def data(parts):
  owners=''.join(str(next(i+1 for i,S in enumerate(parts)if S>>g&1)) for g in range(m));k=tuple(K[i][S]for i,S in enumerate(parts));missing=tuple(i+1 for i,v in enumerate(k)if not v)
  return owners,k,missing
 counts=Counter();by_missing=Counter();total=0
 with (out/'all_optimal_allocations.csv').open('w',newline='') as f:
  wr=csv.writer(f);wr.writerow(['owners_of_goods_0_through_11','k1','k2','k3','k4','k5','unserved_agents'])
  for parts in rec(0,full,(),False):
   own,k,miss=data(parts);check(sum(a*b for a,b in zip(w,k))==35 and miss,'optimal row invalid');wr.writerow([own,*k,' '.join(map(str,miss))]);total+=1;counts[k]+=1;by_missing[miss]+=1
 p=next(rec(0,full,(),True));own,k,miss=data(p);check(not miss and sum(a*b for a,b in zip(w,k))==34,'serving witness failed')
 summary={'optimal_assignments':total,'optimal_count_vectors':len(counts),'counts_by_vector':[{'k':list(k),'number':v,'missing':[i+1 for i,x in enumerate(k)if not x]} for k,v in sorted(counts.items())],'counts_by_missing':[{'agents':list(k),'number':v}for k,v in sorted(by_missing.items())],'serving_witness':{'owners':own,'k':k,'allocation':[[g for g in range(m)if S>>g&1]for S in p]},'critical_integer_score':35,'best_serving_integer_score':34}
 (out/'optimal_summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2));return summary
if __name__=='__main__':
 root=Path(__file__).resolve().parent;run(json.loads((root/'instance.json').read_text()),root)
