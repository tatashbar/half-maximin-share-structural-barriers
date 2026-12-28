#!/usr/bin/env python3
"""Independent exact enumeration of every complete allocation via C++.
Requires Python standard library and a C++17 compiler. No LP library needed."""
import json,pathlib,subprocess,tempfile
from fractions import Fraction as F
from pathlib import Path
if not __debug__: raise RuntimeError('run without -O')
root=Path(__file__).resolve().parent;d=json.loads((root/'instance.json').read_text());A=d['agents'];m=d['m'];n=len(A)
assert (n,m)==(5,12);K=[]
for a in A:
 assert len(a)==n
 flat=[x for b in a for x in b['goods']];assert len(set(flat))==len(flat) and all(0<=x<m for x in flat)
 for b in a:
  G=b['goods'];W=b['minimal'];full=(1<<len(G))-1
  assert all(0<w<=full for w in W)
  assert all(not(w!=v and (w&v)==v) for w in W for v in W)
  win=lambda s:any(s&w==w for w in W)
  assert all(win(s)!=win(full^s) for s in range(full+1))
 row=[]
 for s in range(1<<m):
  row.append(sum(any(all(s>>x&1 for i,x in enumerate(b['goods']) if w>>i&1) for w in b['minimal']) for b in a))
 K.append(row)
with tempfile.TemporaryDirectory(dir=root) as t:
 t=Path(t);p=t/'k.txt';o=t/'vectors.txt';exe=t/'enum';p.write_text(f'{n} {m}\n'+'\n'.join(' '.join(map(str,row)) for row in K))
 subprocess.run(['g++','-O3','-std=c++17','-static',str(root/'enumerate.cpp'),'-o',str(exe)],check=True)
 subprocess.run([str(exe),str(p),str(o)],check=True)
 V={tuple(map(int,l.split())) for l in o.read_text().splitlines()}
w=(4,5,5,5,5);score=lambda v:sum(a*b for a,b in zip(w,v));assert len(V)==720 and max(map(score,V))==35
serv=[v for v in V if min(v)>=1];assert len(serv)==21 and max(map(score,serv))==34
A=[(5,3,0,0,0),(5,0,3,0,0),(5,0,0,3,0),(5,0,0,0,3)]
B=[(0,5,0,2,0),(0,0,5,2,0),(0,0,0,2,5)]
weights=[F(20,216),F(20,216),F(1,72),F(20,216)]+[F(17,72)]*3
assert sum(weights)==1 and all(a>0 for a in weights)
assert all(v in V and score(v)==35 for v in A+B)
assert [sum(p*v[i] for p,v in zip(weights,A+B)) for i in range(5)]==[F(35,24)]*5
print('OK',len(V),'complete count vectors,',len(serv),'serving, weighted maximum 35, serving maximum 34')
print('L=35/24 and unique t=(4,5,5,5,5)/24: positive mixture forces seven tight equalities, A forces equal last four weights, B forces first=4/5 others.')
