import pathlib
HERE=pathlib.Path(__file__).resolve().parent
import json,glob,itertools
for path in sorted(glob.glob(str(HERE/'*_mincore.json'))):
 d=json.load(open(path)); B=d['B']; F=[(1<<len(h))-1 for h in B]; M=d['Mand']; Q={}; C=set(); T=10**9; tri='triangle' in pathlib.Path(path).name
 def const(j,s):
  if tri and j%6<3:
   h=(s&3).bit_count(); l=(s>>2).bit_count()
   if h==2 or h==1 and l>=35:return T
   if h==0 or h==1 and l<=1:return -T
  else:
   if s.bit_count()<=2:return -T
   if (F[j]^s).bit_count()<=2:return T
   if any(s&w==w for w in M[j]):return T
   if any(s&w==0 for w in M[j]):return -T
 def lit(j,s):
  z=const(j,s)
  if z is not None:return z
  v=min(s,F[j]^s); k=(j,v)
  if k not in Q:Q[k]=len(Q)+1
  return Q[k] if v==s else -Q[k]
 def add(a):
  a=set(a)
  if T in a or any(-x in a for x in a):return
  a.discard(-T);C.add(tuple(sorted(a)))
 for stock in d['origins']:
  assert sorted(j//6 for j,s in stock)==list(range(6))
  used=set()
  for j,s in stock:
   assert 0<=s<=F[j]
   P={g for b,g in enumerate(B[j]) if s>>b&1};assert not used&P;used|=P
  add([-lit(j,s) for j,s in stock])
 O=[set() for j in B]
 for stock in d['origins']:
  for j,s in stock:O[j]|={s,F[j]^s}
 for j in range(36):
  for a,b in itertools.product(O[j],repeat=2):
   x,y=lit(j,a),lit(j,b)
   if a&b==a:add([-x,y])
   if a&b==0:add([-x,-y])
 nodes=leaves=0
 def rec(c):
  global nodes,leaves
  nodes+=1
  while True:
   if () in c:leaves+=1;return False
   if not c:return True
   u=next((a[0] for a in c if len(a)==1),None)
   if u is None:break
   c={tuple(x for x in a if x!=-u) for a in c if u not in a}
  v=abs(min(c,key=lambda a:(len(a),a))[0])
  return rec(c|{(v,)}) or rec(c|{(-v,)})
 print(path,len(Q),len(C),'SAT?',rec(C),nodes,leaves)

