"""Independent rank-cut generation and exact hitting-set CNF at <=11."""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
import itertools,pathlib,sys,json,collections
D=HERE;n=6
H=[[0]*6 for _ in range(6)]
for c,x,y in itertools.product(range(2),range(7),range(7)):
 g=c*49+x*7+y
 for i in range(6):
  b=(y-i*x-c*i*i)%7
  if b:H[i][b-1]|=1<<g
assert all(B.bit_count()==14 for row in H for B in row)
def un(L):
 U=0
 for x in L:U|=x
 return U
clauses=set();D0=collections.defaultdict(dict);cnt=cnt1=0
for o in range(6):
 I=[i for i in range(6)if i!=o]
 for J in itertools.product(range(6),repeat=5):
  A=[H[i][j]for i,j in zip(I,J)];U=un(A);u=U.bit_count()
  if u<55:continue
  assert u<=56
  for p in range(-1,5):
   Q=[11+int(k==p)for k in range(5)];d=sum(Q)
   if d>u:continue
   H0=[(un(A[k]for k in range(5)if S>>k&1),sum(Q[k]for k in range(5)if S>>k&1))for S in range(1,1<<5)]
   if any(X.bit_count()<q for X,q in H0):continue
   G=sum(1<<(i*6+j)for k,(i,j)in enumerate(zip(I,J))if k!=p)
   for R in itertools.combinations([g for g in range(98)if U>>g&1],u-d):
    V=U^sum(1<<g for g in R)
    if any((X&V).bit_count()<q for X,q in H0):continue
    cnt+=1;cnt1+=int(p>=0)
    for j,B in enumerate(H[o]):
     T=V&B;s=T.bit_count()
     if s<3:clauses.add(G)
     if s==3:clauses.add(G|1<<(6*o+j))
     K=D0[o,j]
     for X,Fs in K.items():
      if not X&T:
       for F in Fs:clauses.add(F|G)
     L=K.setdefault(T,set())
     if not any(F&G==F for F in L):
      L.difference_update({F for F in L if F&G==G});L.add(G)
print('OK independent rank-prefix counts',cnt,cnt1,'positive clauses',len(clauses),flush=True)
json.dump({'clauses_masks':sorted(clauses),'count':cnt,'cheap_slot_count':cnt1},open(D/'rank_constraints.json','w'))
# Exact <=11 CNF by sequential count threshold: variables s[i,k] meaning
# at least k of first i cheap bits true. Only forward implications needed
# to forbid >=12; any assignment with <=11 can realize exact thresholds.
C=[[b+1 for b in range(36)if M>>b&1]for M in sorted(clauses)]
N=36;S={}
for i in range(1,37):
 for k in range(1,min(12,i)+1):N+=1;S[i,k]=N
for i in range(1,37):
 C.append([-i,S[i,1]])
 for k in range(1,min(12,i-1)+1):C.append([-S[i-1,k],S[i,k]])
 for k in range(2,min(12,i)+1):C.append([-i,-S[i-1,k-1],S[i,k]])
C.append([-S[36,12]])
with open(D/'at_most_11.cnf','w')as f:
 print('p cnf',N,len(C),file=f)
 for L in C:print(*L,0,file=f)
print('rank bound CNF',N,len(C),'written; satisfiability not decided',flush=True)
