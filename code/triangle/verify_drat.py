"""Independent exact text DRAT verifier (RUP then RAT), starting from original CNF.
Z3 'i' clauses not matching original are treated as ordinary additions, never trusted.
Deletion of absent clause harmless. Requires final empty clause justified.
"""
import sys,collections,time,json

def readcnf(p):
 C=[];buf=[]
 for l in open(p):
  if not l.strip()or l.startswith(('p','c')):continue
  for x in map(int,l.split()):
   if x:buf.append(x)
   else:C.append(buf);buf=[]
 assert not buf;return C
class Checker:
 def __init__(self,C):
  self.C=[];self.live=[];self.occ=collections.defaultdict(list);self.ids=collections.defaultdict(list);self.units=[];self.empty=0
  for c in C:self.add(c)
  self.rups=0;self.rats=0
 def add(self,c):
  c=tuple(dict.fromkeys(c));k=len(self.C);self.C.append(c);self.live.append(True);self.ids[frozenset(c)].append(k)
  for x in c:self.occ[x].append(k)
  if len(c)==1:self.units.append(k)
  if not c:self.empty+=1
 def exists(self,c):return any(self.live[k]for k in self.ids[frozenset(c)])
 def delete(self,c):
  L=self.ids[frozenset(c)]
  while L and not self.live[L[-1]]:L.pop()
  if L:k=L.pop();self.live[k]=False;self.empty-=not self.C[k]
 def rup(self,c):
  self.rups+=1
  if self.empty:return True
  Q=[-x for x in c]+[self.C[k][0]for k in self.units if self.live[k]];A=set();sat=set();rem={};head=0
  while head<len(Q):
   x=Q[head];head+=1
   if -x in A:return True
   if x in A:continue
   A.add(x)
   for k in self.occ[x]:
    if self.live[k]:sat.add(k)
   for k in self.occ[-x]:
    if not self.live[k]or k in sat:continue
    r=rem.get(k,len(self.C[k]))-1;rem[k]=r
    if r==0:return True
    if r==1:
     z=next((y for y in self.C[k]if -y not in A),None)
     if z is None:return True
     Q.append(z)
  return False
 def rat(self,c):
  self.rats+=1
  if not c:return False
  p=c[0];R=set(c);R.discard(p)
  for k in self.occ[-p]:
   if not self.live[k]:continue
   S=R|(set(self.C[k]) - {-p})
   if any(-x in S for x in S):continue
   if not self.rup(S):return False
  return True

def check(cnf,proof):
 C=readcnf(cnf);H=Checker(C);i_same=i_added=add=delete=0;t=time.monotonic();done=False
 for j,line in enumerate(open(proof),1):
  row=line.split()
  if not row or row[0]=='c':continue
  typ=row[0]if row[0]in ('i','d','a')else 'a';R=list(map(int,row[1:]if row[0]in ('i','d','a')else row));assert R[-1]==0;R=R[:-1]
  if typ=='d':H.delete(R);delete+=1;continue
  if typ=='i'and H.exists(R):i_same+=1;H.add(R);continue
  if typ=='i':i_added+=1
  else:add+=1
  if not (H.rup(R)or H.rat(R)):raise RuntimeError(f'Invalid DRAT addition line {j}, type {typ}, clause {R[:20]}')
  H.add(R)
  if not R:done=True;break
 assert done
 print('EXACT DRAT OK',cnf,proof,'original',len(C),'same i',i_same,'verified extra i',i_added,'proof adds',add,'deletions',delete,'RUP calls',H.rups,'RAT calls',H.rats,'seconds',time.monotonic()-t,flush=True)
if __name__=='__main__':check(sys.argv[1],sys.argv[2])
