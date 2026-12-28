"""Independent semantic replay of the four-row certificate.
Claim four rows three local games, starred row1 block2 not identical to any row0 game. Original per-cell contraction retains true union-of-cell facts; S3star closure uses original games.
"""
import pathlib
HERE=pathlib.Path(__file__).resolve().parent
import gzip,itertools,collections,sys,hashlib
p=sys.argv[1]if len(sys.argv)>1 else str(HERE/'four_rows_certificate.gz')
N=4;nb=(3,3,3,3);cells=[tuple((i//3**a)%3 for a in range(4))for i in range(81)]
def mask(G):return sum(1<<x for x in G)
B={(a,j):mask(i for i,c in enumerate(cells)if c[a]==j)for a in range(N)for j in range(3)}
F={};stats=collections.Counter();done=False

def win_union(ids):
    U=0;rows=set();deps=set()
    for z in ids:
        a,j,G,C=F[z];assert a not in rows and not U&G
        rows.add(a);U|=G;deps|=C
    return rows,U,deps

def put(k,a,j,G,C):
    assert k not in F and G&~B[a,j]==0
    assert all(x in F and F[x][3]=={x} for x in C) or C=={k} # assumptions only created by A
    F[k]=(a,j,G,frozenset(C))

def decode(words):return sum(int(v,16)<<(64*i)for i,v in enumerate(words))
with gzip.open(p,'rt') as f:
    assert f.readline().split()==['NV','4','3','3','3','3','NS3','DM','0000','UN','0000','RT','FE','SFE','222']
    for line in f:
        t=line.split();assert not done and t;kind=t[0];stats[kind]+=1;v=t[1:]
        if kind in ('I','A'):
            k,a,j=map(int,v[:3]);G=decode(v[3:]);assert G&~B[a,j]==0
            if kind=='I':assert G==B[a,j];C=set()
            else:C={k}
            put(k,a,j,G,C)
        elif kind=='D':
            k,a,j,*ids=map(int,v);R,U,C=win_union(ids);assert R==set(range(4))-{a}
            put(k,a,j,U&B[a,j],C)
        elif kind=='S':
            k,old,*perm=map(int,v);assert len(perm)==16
            ap=perm[:4];bp=[perm[4+3*i:7+3*i]for i in range(4)]
            assert sorted(ap)==list(range(4)) and ap[0]==0 and ap[1]==1 and bp[1][2]==2
            assert all(sorted(q)==[0,1,2]for q in bp)
            def image(a,j,G):
                new=0
                for x,c in enumerate(cells):
                    if G>>x&1:
                        dest=sum(bp[i][c[i]]*3**ap[i]for i in range(4));new|=1<<dest
                return ap[a],bp[a][j],new
            a,j,G,C=F[old]
            for dep in C:assert image(*F[dep][:3])==F[dep][:3]
            put(k,*image(a,j,G),C)
        elif kind in ('X','Z','W'):
            k,aid,*ids=map(int,v)
            if kind=='X':
                assert len(ids)==2
                one,two=[F[x]for x in ids];assert one[:2]==two[:2] and not one[2]&two[2]
                C=set(one[3]|two[3])
            elif kind=='Z':
                z,*src=ids;assert z==0
                R,U,C=win_union(src);assert len(R)==1 and R.isdisjoint({0,1})
                assert U&B[1,2]==0
                assert all(sum(not U&B[a,j]for j in range(3))>=2 for a in set(range(4))-R)
                # S3star: select two untouched blocks per row, including row1 star.
            else:
                a,p0,b,q,*src=ids;assert {a,b}=={0,1} and (1,p0 if a==1 else q)==(1,2)
                R,U,C=win_union(src);assert R=={2,3} and not U&(B[a,p0]|B[b,q])
                # pair lemma applies to starred differing local game.
            if aid<0:
                assert aid==-1 and not C;done=True
            else:
                assert aid in C;a,j,G,_=F[aid];C.remove(aid);put(k,a,j,B[a,j]^G,C)
        else:raise AssertionError(kind)
assert done
print('OK four-row certificate',dict(stats),'sha256',hashlib.sha256(open(p,'rb').read()).hexdigest())
