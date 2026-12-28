"""Independent short certificate; no SCC code or solver needed."""
import itertools,pathlib
P=[[0,4,5,2,1,3,6],[0,6,1,2,5,3,4],[0,6,4,5,3,1,2],[0,5,3,4,1,2,6],[0,5,3,6,1,4,2],[0,3,4,5,6,2,1]]
H=[[] for _ in range(36)];F=16383
assert all(sorted(p)==list(range(7)) for p in P)
for g in range(98):
 c,p=divmod(g,49);x,y=divmod(p,7)
 for i in range(6):
  b=(y-i*x)%7
  if c:b=P[i][b]
  if b:H[6*i+b-1].append(g)
assert all(len(h)==14 for h in H)
assert all(len(set(sum(H[6*i:6*i+6],[])))==84 for i in range(6))
def local(h,s):
 assert 0<=h<36 and 0<=s<=F
 return {g for i,g in enumerate(H[h]) if s>>i&1}
lines=iter((pathlib.Path(__file__).parent/'f7_second_paths.txt').read_text().splitlines());ends=[];stock=0
for k in range(2):
 label,n=next(lines).split();assert label=='PATH';prev=None
 for _ in range(int(n)):
  a,b,c,d,tag,*extra=next(lines).split();a,b,c,d=map(int,(a,b,c,d));S,T=local(a,b),local(c,d)
  if prev is None:start=(a,b)
  else:assert (a,b)==prev
  if tag=='LOCAL':assert a==c and (S<=T or len(S)<=2 and b^d==F) and not extra
  else:
   assert tag=='STOCK' and a//6!=c//6
   hs=list(map(int,extra));assert len(hs)==4 and {h//6 for h in hs}==set(range(6))-{a//6,c//6}
   V=local(c,F^d);assert not S&V
   B=[set(H[h])-S-V for h in hs]
   assert all(len(set.union(*ss))>=12*k for k in range(1,5)for ss in itertools.combinations(B,k));stock+=1
  prev=(c,d)
 ends.append((start,prev))
assert next(lines,None) is None
(a,b),(c,d)=ends;assert a==d and b==c and a[0]==b[0] and a[1]^b[1]==F
print('OK independent second punctured F7 short two-way implications',ends,'stock',stock)
