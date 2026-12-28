#!/usr/bin/env python3
"""Independent exact bijective mapping check of the original reconstructed triangle CNF to DRAT input."""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
import json

def read(p):
 with open(p)as f:
  row=f.readline().split();assert row[:2]==['p','cnf'];V,N=map(int,row[2:]);C=[]
  for l in f:
   if not l.strip()or l.startswith('c'):continue
   s=list(map(int,l.split()));assert s[-1]==0 and all(s[:-1]);C.append(s[:-1])
  assert len(C)==N and all(1<=abs(v)<=V for c in C for v in c);return V,C
v,C=read(HERE/'triangle.cnf');u,R=read(HERE/'triangle.renumbered.cnf')
M={int(k):int(v)for k,v in json.load(open(HERE/'triangle.renumbered.cnf.map.json')).items()};assert set(M)=={abs(x)for c in C for x in c} and set(M.values())==set(range(1,u+1))and len(M)==u
assert [[M[abs(x)]if x>0 else -M[abs(x)]for x in c]for c in C]==R
print('OK exact triangle clause-by-clause bijective renumber mapping',u,'used variables',len(R),'clauses')
