"""Independent exact five-prefix trace + four-stock validation of two saved rank vectors."""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
import pathlib,sys,itertools,json,functools
D=HERE;n=6
G=[[set()for _ in range(6)]for _ in range(6)]
for c,x,y in itertools.product(range(2),range(7),range(7)):
 g=c*49+7*x+y
 for i in range(6):
  b=(y-i*x-c*i*i)%7
  if b:G[i][b-1].add(g)
assert all(len(B)==14 for R in G for B in R)
H=[[sum(1<<g for g in B)for B in R]for R in G]
def union(A):
 U=0
 for z in A:U|=z
 return U
def hall(A,Q):
 return [(union(A[i]for i in range(len(A))if S>>i&1),sum(Q[i]for i in range(len(A))if S>>i&1))for S in range(1,1<<len(A))]
def ok(C,U):return all((X&U).bit_count()>=q for X,q in C)
maxs={}
for k in (4,5,6):
 maxs[k]=max(union(H[i][j]for i,j in zip(I,J)).bit_count()for I in itertools.combinations(range(6),k)for J in itertools.product(range(6),repeat=k))
print('exact largest selected unions',maxs,flush=True)
for t in (12,13):
 R=json.load(open(D/f'rank_vector_{t}.json'));assert sum(x==3 for A in R for x in A)==t
 F=[[{}for _ in range(6)]for _ in range(6)];cnt=0
 for omit in range(6):
  I=[i for i in range(6)if i!=omit]
  for J in itertools.product(range(6),repeat=5):
   A=[H[i][j]for i,j in zip(I,J)];Q=[15-R[i][j]for i,j in zip(I,J)];U=union(A);d=sum(Q)
   if U.bit_count()<d:continue
   K=hall(A,Q)
   if not ok(K,U):continue
   for X in itertools.combinations([g for g in range(98)if U>>g&1],U.bit_count()-d):
    V=U^sum(1<<g for g in X)
    if not ok(K,V):continue
    cnt+=1
    for j in range(6):
     W=V&H[omit][j]
     assert W.bit_count()>=R[omit][j] # if fail already contradiction
     if any(not W&T for T in F[omit][j]):raise AssertionError('already exact disjoint traces')
     if any(W&T==T for T in F[omit][j]):continue
     F[omit][j]={T:z for T,z in F[omit][j].items()if T&W!=W};F[omit][j][W]=(I,J,V)
 print('profile',t,'five occupied unions',cnt,flush=True)
 found=None
 for i,j in itertools.combinations(range(6),2):
  I=[a for a in range(6)if a not in(i,j)];ST=[]
  for J in itertools.product(range(6),repeat=4):
   A=[H[x][y]for x,y in zip(I,J)];Q=[15-R[x][y]for x,y in zip(I,J)];U=union(A)
   if U.bit_count()<sum(Q):continue
   K=hall(A,Q)
   if ok(K,U):ST.append((J,U,K))
  if not ST:continue
  for a,b in itertools.product(range(6),repeat=2):
   for X,w in F[i][a].items():
    for Y,z in F[j][b].items():
     if X&Y:continue
     for J,U,K in ST:
      if ok(K,U&~(X|Y)):
       found={'pair':[i,j],'labels':[a,b],'traces':[X,Y],'five_witnesses':[w,z],'four_rows':I,'four_labels':J};break
     if found:break
    if found:break
   if found:break
  if found:break
 assert found
 print('OK exact profile',t,'forced trace plus four stock',found,flush=True)
 json.dump(found,open(D/f'rank{t}_witness.json','w'))
