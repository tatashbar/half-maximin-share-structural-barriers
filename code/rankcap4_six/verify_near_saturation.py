#!/usr/bin/env python3
"""Independent set/graph-matching replay; no imports from generator."""
import itertools as I,collections,sys

def pair(a,b):return frozenset((a,b))
def packs(rows):
    for E in I.product(*rows):
        U=frozenset().union(*E)
        if len(U)==2*len(rows):yield U

def configurations(q):
    U=set(range(2*q))
    for CE in ((0,),(0,1),(0,2)):
        er=set(CE);creg=sorted(U-er);L={w:2*q+i for i,w in enumerate(creg)};C=tuple(pair(w,L[w]) for w in creg)+( (frozenset(CE),) if len(CE)==2 else () );n=2*q+len(creg)
        for de in [(w,) for w in U]+list(I.combinations(U,2)):
            dreg=sorted(U-set(de));fixed=[(w,L[w^1]) for w in dreg if w^1 in L];missing=[w for w in dreg if w^1 not in L];rem=sorted(set(L.values())-{x for w,x in fixed})
            # all injective choices, normalize first-use labels for fresh vertices in missing-anchor order
            for x in I.permutations(rem+list(range(n,n+len(missing))),len(missing)):
                fresh=[y for y in x if y>=n]
                if fresh!=list(range(n,n+len(fresh))):continue
                D=tuple(pair(w,y) for w,y in fixed+list(zip(missing,x)))+((frozenset(de),) if len(de)==2 else ())
                yield C,D,n+len(fresh)

def candidates(rows,i,n,q):
    oth=[j for j in range(len(rows)) if j!=i];U=set(s for ids in I.combinations(oth,q) for s in packs([rows[j] for j in ids]));assert U
    E=[pair(a,b) for a,b in I.combinations(range(n),2) if all(a in s or b in s for s in U)]
    E += [pair(a,n+a) for a in range(n) if all(a in s for s in U)]
    return E

def all_graph_match(E,k):
    if not k:yield ();return
    V=set().union(*E) if E else set()
    if len(V)<2*k:return
    w=min(V,key=lambda a:sum(a in e for e in E));incident=[e for e in E if w in e]
    for e in incident:
        for R in all_graph_match([p for p in E if p.isdisjoint(e)],k-1):yield (e,)+R
    for R in all_graph_match([p for p in E if w not in p],k):yield R

def options(rows,i,n,q):
    E=candidates(rows,i,n,q);rep=rows[i][0]
    if rep not in E:return
    rem=[e for e in E if e.isdisjoint(rep)]
    for R in all_graph_match(rem,2*q-2):
        fresh=sorted(g for g in set().union(*R) if g>=n);p={x:n+j for j,x in enumerate(fresh)}
        yield (rep,)+tuple(frozenset(p.get(x,x) for x in e) for e in R),n+len(fresh)

def solve(q):
    cnt=collections.Counter();flags=0
    for C,D,n in configurations(q):
        cnt['normalized']+=1;rows=[C,D]+[(pair(2*j,2*j+1),) for j in range(q)]
        if any(next(options(rows,i,n,q),None) is None for i in range(2,q+2)):
            cnt['owner_reject']+=1;continue
        cnt['initial_possible']+=1
        def go(todo,n):
            if not todo:return True
            choices=[(list(options(rows,i,n,q)),i) for i in todo]
            E,i=min(choices,key=lambda z:len(z[0]));old=rows[i]
            for r,m in E:
                rows[i]=r;cnt['extends']+=1
                if go([j for j in todo if j!=i],m):return True
            rows[i]=old;return False
        if go(list(range(2,q+2)),n):flags+=1
    print(q,dict(cnt),'flags',flags,flush=True);assert flags==0
    return cnt
if __name__=='__main__':
    expected={3:(192,188,4),4:(385,385,0),5:(646,646,0)}
    for q in (3,4,5):
        r=solve(q);assert (r['normalized'],r['owner_reject'],r['initial_possible'])==expected[q]
    print('OK independent near-saturation replay')
