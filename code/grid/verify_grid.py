#!/usr/bin/env python3
"""Exact standard-library replay of the sixteen finite Horn certificates."""
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import json

N, H = 6, 18
HIGH = (1 << H) - 1
def mask(xs):
    return sum(1 << x for x in xs)

# Two 3-by-3 grids; A,B are vertical and C,D horizontal.
R = [[mask(9*d+3*x+y for x,y in product(range(3), repeat=2)
           if (x if i < 2 else y) == j)
      for d,j in product(range(2),range(3))]
     for i in range(4)]
stocks = sorted({a|b|c|d for a,b,c,d in product(*R)
                 if all(not x&y for x,y in combinations((a,b,c,d),2))})
assert len(stocks) == 18
assert all(u.bit_count()==12 for u in stocks)
small = [[mask(z) for z in combinations(range(H),k)
          if all(mask(z)&u&v for u,v in combinations_with_replacement(stocks,2))]
         for k in range(1,4)]
assert list(map(len,small)) == [0,0,12]
# All possible partitions into six allowed triples.
def partitions(left,chosen=()):
    if not left:
        yield tuple(sorted(chosen)); return
    g = left & -left
    for b in small[2]:
        if b&g and b&left==b:
            yield from partitions(left^b,chosen+(b,))
P = [[mask(9*d+3*x+y for x,y in product(range(3),repeat=2)
           if (y-slopes[d]*x)%3==j)
      for d,j in product(range(2),range(3))]
     for slopes in product((1,2),repeat=2)]
assert sorted(map(lambda x:tuple(sorted(x)),P)) == sorted(partitions(HIGH))

# One potentially empty macro low group for every incidence signature.
# High points remain genuine individual goods.  Python integers are bitsets.
signatures = list(product(range(N),repeat=N))
LOW = [[0]*N for _ in range(N)]
for i,j in product(range(N),repeat=2):
    bits=bytearray((H+len(signatures)+7)//8)
    for g,s in enumerate(signatures):
        if s[i]==j:
            q=H+g
            bits[q//8]|=1<<(q%8)
    LOW[i][j]=int.from_bytes(bits,'little')

records=json.loads(Path(__file__).with_name("grid_n6_certificates.json").read_text())
assert sorted(d["profile"] for d in records)==list(range(16))
for record in records:
    k=record["profile"]
    high=R+[P[k//4],P[k%4]]
    assert record["high"]==high
    blocks=[[high[i][j]|LOW[i][j] for j in range(N)] for i in range(N)]
    nodes={}
    assert len(set(record["ids"]))==len(record["ids"])==len(record["nodes"])
    for uid,(i,j,w,cause) in zip(record["ids"],record["nodes"]):
        assert 0<=i<N and 0<=j<N
        if cause[0]=="cheap":
            assert i<4
            z=R[i][j]
        elif cause[0]=="cohigh":
            # ONLY E is assumed pair-losing. The complement of two genuine
            # high points in its carrier is a true local winner.
            assert i==4 and w&high[i][j]==w
            assert (high[i][j]^w).bit_count()==2
            z=w|LOW[i][j]
        else:
            assert cause[0]=="prefix"
            refs=cause[1]
            assert len(refs)==N-1 and len(set(refs))==N-1
            assert {nodes[p][0] for p in refs}==set(range(N))-{i}
            u=0
            for p in refs:
                q=nodes[p][2]
                assert not u&q
                u|=q
            # Under no full allocation, a five-row prefix's occupied
            # trace in every omitted-row proper carrier must win.
            z=blocks[i][j]&u
        assert z&HIGH==w and z&blocks[i][j]==z
        nodes[uid]=(i,j,z)
    a,b=map(nodes.__getitem__,record["conflict"])
    assert a[:2]==b[:2] and not a[2]&b[2]
    print(f"profile {k:02d}: {len(nodes)} verified ancestors; disjoint winners in row {a[0]}, block {a[1]}")
print("OK: 18 unions, (0,0,12) small hitting masks, 4 line partitions, 16 exact Horn contradictions.")
