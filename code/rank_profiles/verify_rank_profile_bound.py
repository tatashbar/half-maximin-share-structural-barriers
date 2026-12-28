# Quadratic punctured geometry over F_7: in every profile without a rainbow whose local games are pairless,
# at least 12 of the 36 local games have a winning set with three goods.
import itertools
from collections import defaultdict
G=[[0]*6 for _ in range(6)]
for c in range(2):
    for x in range(7):
        for y in range(7):
            for i in range(6):
                b=(y-i*x-(i*i if c else 0))%7
                if b: G[i][b-1]|=1<<(49*c+7*x+y)
pc=lambda z:bin(z).count('1')
def subs(A,Q):
    r=[]
    for m in range(1,1<<len(A)):
        u=0;q=0
        for k in range(len(A)):
            if m>>k&1:u|=A[k];q+=Q[k]
        r.append((u,q))
    return r
prefix=defaultdict(set) # (omitted, V) -> sets of carriers assumed rank>=4
for o in range(6):
    I=[i for i in range(6) if i!=o]
    for J in itertools.product(range(6),repeat=5):
        A=[G[i][j] for i,j in zip(I,J)];u=0
        for a in A:u|=a
        if pc(u)<55: continue
        goods=[g for g in range(98) if u>>g&1]
        for Q in itertools.product((11,12),repeat=5):
            d=sum(Q)
            if d>pc(u): continue
            H=subs(A,Q)
            asm=frozenset(6*i+j for i,j,q in zip(I,J,Q) if q==11)
            for R in itertools.combinations(goods,pc(u)-d):
                V=u
                for g in R:V&=~(1<<g)
                if all(pc(a&V)>=q for a,q in H): prefix[o,V].add(asm)
print('occupied unions',len({(o,V) for o,V in prefix}),'with rows/quotas',sum(map(len,prefix.values())))
C=set()
for o in range(6):
    PV=[(V,a) for (oo,V),s in prefix.items() if oo==o for a in s]
    for j in range(6):
        tr=defaultdict(set)
        for V,a in PV: tr[V&G[o][j]].add(a)
        for T,s in tr.items():
            if pc(T)<3: C|=s
            elif pc(T)==3: C|={a|{6*o+j} for a in s}
        K=list(tr)
        for x in range(len(K)):
            for y in range(x+1,len(K)):
                if not K[x]&K[y]: C|={a|b for a in tr[K[x]] for b in tr[K[y]]}
C=[sum(1<<v for v in c) for c in C]
C.sort(key=pc);M=[]
for a in C:
    if not any(a&b==b for b in M):M.append(a)
print('constraints',len(C),'minimal',len(M))
# exhaustive search, different bound (largest cover counts only)
cov=[sum(1<<k for k,c in enumerate(M) if c>>v&1) for v in range(36)]
mem=[[v for v in range(36) if c>>v&1] for c in M];nodes=0
def rec(un,allowed,left):
    global nodes;nodes+=1
    if not un:return True
    if not left:return False
    d={v:pc(cov[v]&un) for v in range(36) if allowed>>v&1}
    if sum(sorted(d.values(),reverse=True)[:left])<pc(un):return False
    # an unhit clause with fewest allowed members among a sample
    best=None;z=un;k=0
    while z and k<60:
        l=z&-z;i=l.bit_length()-1;z^=l;k+=1
        m=[v for v in mem[i] if allowed>>v&1]
        if best is None or len(m)<len(best):best=m
    for v in sorted(best,key=lambda v:-d[v]):
        if rec(un&~cov[v],allowed,left-1):return True
        allowed&=~(1<<v)
    return False
r=rec((1<<len(M))-1,(1<<36)-1,11);assert not r;print('no set of at most 11 carriers meets all constraints; search nodes',nodes)
h=36597498210;assert pc(h)==12 and all(c&h for c in M);print('a set of twelve carriers meets all constraints:',[divmod(v,6) for v in range(36) if h>>v&1])
