#!/usr/bin/env python3
"""Independent exact set-based verification of seven 8-edge matchings having rainbow6.
No imports from generation/optimization scripts. Different group closure, exceptional-pattern recursion, partial-injection enumeration, matching DP/skip-match, and owner-completion recursion. q=5,d=2 only.
"""
import itertools as I,collections,functools,time,json,sys
q=5;n0=2*q;U0=frozenset(range(n0));fixed=tuple(frozenset((2*j,2*j+1)) for j in range(q));base_rows=tuple((e,) for e in fixed)

def pattern_key(M,D):return tuple(sorted(M)),tuple(sorted(tuple(sorted(e)) for e in D))
def patterns():
    # Process smallest remaining anchor; mark regular, missing, or double with one other anchor.
    def go(V,M,D,defect):
        if defect==2:
            yield pattern_key(M,D);return # all remaining regular
        if not V:return
        a=min(V);W=V-{a}
        yield from go(W,M,D,defect) # regular
        yield from go(W,M|{a},D,defect+1)
        for b in sorted(W):yield from go(W-{b},M,D+[frozenset((a,b))],defect+1)
    P=set(go(U0,frozenset(),[],0));assert len(P)==1035;return P

def transform(P,g):return pattern_key([g[w] for w in P[0]],[{g[a],g[b]} for a,b in P[1]])
def mate_group():
    # Generate by adjacent mate-edge exchanges and individual endpoint flips, rather than Cartesian permutations.
    G0=tuple(range(n0));gen=[]
    for j in range(q):
        p=list(G0);a=2*j;p[a],p[a+1]=p[a+1],p[a];gen.append(tuple(p))
    for j in range(q-1):
        p=list(G0);a=2*j;p[a:a+4]=p[a+2:a+4]+p[a:a+2];gen.append(tuple(p))
    G={G0};queue=collections.deque([G0])
    while queue:
        a=queue.popleft()
        for b in gen:
            c=tuple(b[x] for x in a)
            if c not in G:G.add(c);queue.append(c)
    assert len(G)==3840;return tuple(G)

def orbits(P,G):
    todo=set(P);res=[]
    while todo:
        p=min(todo);orb={transform(p,g) for g in G};assert p in orb and orb<=todo;todo-=orb;res.append(p)
    return res

def normals():
    P=patterns();G=mate_group();Cs=orbits(P,G);assert len(Cs)==10
    for cp in Cs:
        stab=tuple(g for g in G if transform(cp,g)==cp);Ds=orbits(P,stab)
        cex=set(cp[0])|set().union(*(set(e) for e in cp[1]));creg=sorted(U0-cex);L={w:n0+j for j,w in enumerate(creg)};C=tuple([frozenset((w,L[w])) for w in creg]+[frozenset(e) for e in cp[1]]);n=n0+len(creg)
        print('C orbit',cp,'D orbits',len(Ds),flush=True)
        for dp in Ds:
            dex=set(dp[0])|set().union(*(set(e) for e in dp[1]));dreg=sorted(U0-dex);forced={w:L[w^1] for w in dreg if w^1 in L};missing=sorted(set(dreg)-forced.keys());old=sorted(set(L.values())-set(forced.values()))
            # Select a subset of unknown anchors assigned to existing leaves; all remaining leaves fresh.
            for k in range(min(len(missing),len(old))+1):
                for S in I.combinations(missing,k):
                    for X in I.permutations(old,k):
                        Dmap=forced|dict(zip(S,X));fresh=[w for w in missing if w not in Dmap];Dmap.update((w,n+j) for j,w in enumerate(fresh))
                        D=tuple([frozenset((w,Dmap[w])) for w in sorted(Dmap)]+[frozenset(e) for e in dp[1]])
                        yield C,D,n+len(fresh),cp,dp

def matching_unions(rows):
    # q rows, enumerate by sorted domain length (different ordering from product generator).
    rr=sorted(rows,key=len)
    def go(j,S):
        if j==len(rr):yield S;return
        for e in rr[j]:
            if e.isdisjoint(S):yield from go(j+1,S|e)
    yield from go(0,frozenset())
def candidate(rows,i,n):
    others=[j for j in range(len(rows)) if j!=i];all_u=set()
    for js in I.combinations(others,q):all_u.update(matching_unions([rows[j] for j in js]))
    if not all_u:return None
    # Allowed neighbors for each existing endpoint = intersection of unions missing it.
    E=set()
    for a in range(n):
        missing=[S for S in all_u if a not in S]
        if missing:
            common=set.intersection(*(set(S) for S in missing))
            E.update(frozenset((a,b)) for b in common if b!=a)
        else:
            E.update(frozenset((a,b)) for b in range(n) if b!=a)
            E.add(frozenset((a,n+a))) # fresh private dummy, relabeled on output; distinct anchors permit distinct fresh
    return E

def graph_options(E,rep,n,k=7,first=False):
    if rep not in E:return
    E=frozenset(e for e in E if e.isdisjoint(rep));V=frozenset().union(*E)
    if len(V)<2*k:return
    adj={a:tuple(next(iter(e-{a})) for e in E if a in e) for a in V}
    @functools.lru_cache(None)
    def feasible(V,k):
        if not k:return True
        if len(V)<2*k:return False
        a=min(V,key=lambda x:len(V.intersection(adj[x])));W=V-{a}
        return any(feasible(W-{b},k-1) for b in W.intersection(adj[a])) or feasible(W,k)
    if not feasible(V,k):return
    def go(V,k,R):
        if not k:
            new=sorted(set().union(*R)-set(range(n)));mp={x:n+j for j,x in enumerate(new)}
            yield (rep,)+tuple(frozenset(mp.get(x,x) for x in e) for e in R),n+len(new);return
        if len(V)<2*k:return
        a=min(V,key=lambda x:len(V.intersection(adj[x])));W=V-{a}
        for b in sorted(W.intersection(adj[a])):
            if feasible(W-{b},k-1):yield from go(W-{b},k-1,R+[frozenset((a,b))])
        if feasible(W,k):yield from go(W,k,R)
    yield from go(V,k,[])

def signature(C,D,n,cp,dp):return (frozenset(C),frozenset(D),n,cp,dp)
def st_signature(st):
    toset=lambda row:frozenset(frozenset(g for g in range(st['N']) if e>>g&1) for e in row)
    p=lambda x:(tuple(x[0]),tuple(tuple(e) for e in x[1]))
    return toset(st['C']),toset(st['D']),st['N'],p(st['Cp']),p(st['Dp'])

def resolve(C,D,n,initial,all_old):
    rows=[C,D]+list(base_rows);todo=list(range(2,q+2));count=0
    if all_old:
        O={i:[frozenset(r) for r,m in graph_options(initial[i],rows[i][0],n)] for i in todo}
        assert all(O.values())
        def go(todo,O):
            nonlocal count
            if not todo:return True
            i=min(todo,key=lambda j:len(O[j]));J=[j for j in todo if j!=i];old=rows[i]
            for r in O[i]:
                rows[i]=tuple(r);count+=1;new={}
                for j in J:
                    E=candidate(rows,j,n);assert E is not None
                    Oj=[rj for rj in O[j] if rj<=E]
                    if not Oj:break
                    new[j]=Oj
                if len(new)==len(J) and go(J,new):return True
            rows[i]=old;return False
        flag=go(todo,O)
    else:
        def go(todo,n):
            nonlocal count
            if not todo:return True
            Eall={}
            for i in todo:
                E=candidate(rows,i,n)
                if E is None:
                    assert len(todo)==q
                    continue
                if next(graph_options(E,rows[i][0],n),None) is None:return False
                Eall[i]=E
            assert Eall;i=min(Eall,key=lambda j:len(Eall[j]));old=rows[i]
            for r,m in graph_options(Eall[i],rows[i][0],n):
                rows[i]=r;count+=1
                if go([j for j in todo if j!=i],m):return True
            rows[i]=old;return False
        flag=go(todo,n)
    assert not flag,('counterexample',rows)
    return count

def run(prepared,mode='full'):
    expected=set(map(st_signature,json.load(open(prepared))));seen=set();stats=collections.Counter();start=time.time()
    for C,D,n,cp,dp in normals():
        s=signature(C,D,n,cp,dp);rows=[C,D]+list(base_rows);stats['norm']+=1
        initial={};fresh=False;valid=True;empty=0
        for i in range(2,q+2):
            E=candidate(rows,i,n)
            if E is None:empty+=1;fresh=True;continue
            if next(graph_options(E,rows[i][0],n),None) is None:valid=False;break
            initial[i]=E;fresh|=any(any(g>=n for g in e) and e.isdisjoint(rows[i][0]) for e in E)
        if not valid:
            stats['reject']+=1;assert s not in expected;continue
        assert s in expected and s not in seen;seen.add(s);stats['possible']+=1;stats['fresh' if fresh else 'old']+=1
        if mode=='full':stats['branches']+=resolve(C,D,n,initial,not fresh)
        if stats['possible']%100==0:print('progress',dict(stats),'seconds',round(time.time()-start,2),flush=True)
    assert seen==expected and stats['norm']==20171 and stats['reject']==18858 and stats['possible']==1313
    print('OK independent',mode,dict(stats),'seconds',round(time.time()-start,2),flush=True)
if __name__=='__main__':run(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'full')
