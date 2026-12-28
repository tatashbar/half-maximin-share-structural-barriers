"""Independent finite incidence and Fano macro checks for the crossed-core construction with 30 high goods."""
import itertools
pairs=[[(0,1),(2,3),(4,5)],[(0,2),(1,4),(3,5)],[(0,3),(1,5),(2,4)]]
M=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
C=[[None]*6 for _ in range(6)]
for g,P in enumerate(pairs):
 for t,(a,b)in enumerate(P):
  for k in range(2):
   e=[10*g+x for x in M[t][k]]
   C[a][2*g+k]=e+[10*g+4+2*t+k]
   C[b][2*g+k]=e+[10*g+4+2*t+1-k]
for R in C:assert len(set(sum(R,[])))==18
for g in range(3):
 for i,j in itertools.combinations(range(6),2):
  for a,b in itertools.product(range(2),repeat=2):assert set(C[i][2*g+a])&set(C[j][2*g+b])
H=[set(sum(R,[]))for R in C]
for k in range(2):
 U=set(C[2][k])|set(C[0][2])|set(C[3][4]);assert len(U)==9
 for i in (1,4,5):
  assert all(len(set(B)&U)==1 for B in C[i]);assert len(U-H[i])==3
  assert all(C[i][b][1]not in U and C[i][b][2]not in U for b in range(2,6))
  assert all(any(C[i][b][j]not in U for j in (1,2))for b in (0,1))
 for i,j in itertools.permutations((1,4,5),2):assert len(H[i]-H[j])==4
F=[{0,1,2},{0,3,4},{0,5,6},{1,3,5},{1,4,6},{2,3,6},{2,4,5}];G=set(range(7))
for k in range(8):
 for I in itertools.combinations(range(7),k):
  S=set(I);assert any(B<=S for B in F)!=any(B<=G-S for B in F)
# high induced low matchings: any two distinct high roles cover C4
for i,j in itertools.combinations(range(3),2):
 E=[B-{a}for a in(i,j)for B in F if a in B and 0 not in B-{a} and 1 not in B-{a} and 2 not in B-{a}]
 assert len(E)==4 and all(sum(v in e for e in E)==2 for v in range(3,7))
print('OK independent K4 crossed-core intersections and chosen 9-stock hits/foreign counts; Fano macro selfduality all128, 4-cycle low modes')
