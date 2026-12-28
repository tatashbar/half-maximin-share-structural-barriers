#!/usr/bin/env python3
"""Verify the universal-low n=6 triangle architecture certificate.
Usage: python solve_with_z3.py triangle_fullgrid_core.json
Optional: --dimacs proof.cnf exports the exact reconstructed CNF.
Requires a native Z3 shared library (e.g. libz3.so.4).
No numerical tolerances or external data are used.
"""
import argparse, ctypes as C, ctypes.util, itertools, json, pathlib, sys

def reconstruct(data):
    B=data["B"]; ell=data["ell"]; stocks=data["core"]
    assert ell==6**5 and len(B)==36
    for i in range(6):
        assert all(len(B[6*i+a])==2 for a in range(6))
        assert sorted(g for a in range(6) for g in B[6*i+a])==list(range(12))
    for i in range(6):
        for k in range(3):
            assert set(B[6*i+k]) <= set(range(3*k,3*k+3))
            assert set(B[6*i+k+3]) & set(range(3*k,3*k+3)) == set(range(3*k,3*k+3))-set(B[6*i+k])
    lm=(1<<ell)-1; bm=(lm<<2)|3
    SL=[[None]*6 for _ in range(6)]
    for i in range(6):
        rows=[k for k in range(6) if k!=i]
        for k in rows: SL[i][k]=[0]*6
        for g in range(ell):
            t=g; q=1<<g
            for k in rows:
                SL[i][k][t%6] |= q; t//=6
    clauses=[]; seen=set(); V=1
    queries=[[] for _ in B]; var=[{} for _ in B]
    def add(L):
        S=set(L)
        if 1 in S or any(-x in S for x in S): return
        t=tuple(sorted(S-{-1}))
        if t not in seen: seen.add(t); clauses.append(t)
    def constant(j,s):
        h=s&3; l=s>>2
        if j%6<3:
            if h==3 or (h and l==lm): return 1
            if h==0 or l==0: return -1
        else:
            if l==lm: return 1
            if l==0: return -1
        return 0
    def query(j,s):
        nonlocal V
        assert s&~bm==0
        q=constant(j,s)
        if q:return q
        t=bm^s;q=constant(j,t)
        if q:return -q
        if s>t:return -query(j,t)
        if s not in var[j]:
            V+=1;q=V;var[j][s]=q
            for a,x in ((s,q),(t,-q)):
                for z,p in queries[j]:
                    if a&z==a:add([-x,p])
                    if a&z==z:add([-p,x])
                    if not a&z:add([-x,-p])
                queries[j].append((a,x))
        return var[j][s]
    for D in stocks:
        assert len(D)==6 and {j//6 for j,h,c in D}==set(range(6))
        used=0
        for j,h,c in D:
            assert 0<=j<36 and 0<=h<4
            z=sum(1<<g for k,g in enumerate(B[j]) if h>>k&1)
            assert not used&z; used |= z
        L=[(j,h,c) for j,h,c in D if c]
        assert len(L)==3
        assert all(j%6<3 and h==3 for j,h,c in D if not c)
        owner={}
        for w in range(1,8):
            owners=[r for r,(_,_,c) in enumerate(L) if c>>w&1]
            assert len(owners)==1 and w>>owners[0]&1
            owner[w]=owners[0]
        assert all(c&~254==0 for _,_,c in L)
        masks={}
        for r,(j,h,c) in enumerate(L):
            i=j//6;s=0
            for w in range(1,8):
                if owner[w]!=r:continue
                q=lm
                for k,(j2,_,_) in enumerate(L):
                    if k==r:continue
                    z=SL[i][j2//6][j2%6]
                    q &= z if w>>k&1 else lm^z
                s|=q
            masks[j]=h|(s<<2)
        add([-query(j,masks.get(j,h)) for j,h,c in D])
    return V,clauses

def z3_unsat(V,clauses):
    path=ctypes.util.find_library("z3") or "libz3.so.4"
    z=C.CDLL(path); P=C.c_void_p; U=C.c_uint; I=C.c_int
    def proto(name,ret,args):
        f=getattr(z,name);f.restype=ret;f.argtypes=args;return f
    for name,ret,args in [
        ("Z3_mk_config",P,[]),("Z3_mk_context",P,[P]),("Z3_del_config",None,[P]),
        ("Z3_del_context",None,[P]),("Z3_mk_solver",P,[P]),("Z3_solver_inc_ref",None,[P,P]),
        ("Z3_solver_dec_ref",None,[P,P]),("Z3_mk_bool_sort",P,[P]),("Z3_mk_int_symbol",P,[P,I]),
        ("Z3_mk_const",P,[P,P,P]),("Z3_mk_not",P,[P,P]),("Z3_mk_or",P,[P,U,C.POINTER(P)]),
        ("Z3_mk_false",P,[P]),("Z3_solver_assert",None,[P,P,P]),("Z3_solver_check",I,[P,P])
    ]: proto(name,ret,args)
    cfg=z.Z3_mk_config(); ctx=z.Z3_mk_context(cfg);z.Z3_del_config(cfg)
    solver=z.Z3_mk_solver(ctx);z.Z3_solver_inc_ref(ctx,solver);sort=z.Z3_mk_bool_sort(ctx)
    v=[z.Z3_mk_const(ctx,z.Z3_mk_int_symbol(ctx,i+1),sort) for i in range(V)]
    nv=[z.Z3_mk_not(ctx,x) for x in v]
    for L in clauses:
        X=[v[x-1] if x>0 else nv[-x-1] for x in L]
        ast=z.Z3_mk_or(ctx,len(X),(P*len(X))(*X)) if X else z.Z3_mk_false(ctx)
        z.Z3_solver_assert(ctx,solver,ast)
    r=z.Z3_solver_check(ctx,solver)
    z.Z3_solver_dec_ref(ctx,solver);z.Z3_del_context(ctx)
    return r

def main():
    p=argparse.ArgumentParser();p.add_argument("certificate");p.add_argument("--dimacs")
    a=p.parse_args();data=json.loads(pathlib.Path(a.certificate).read_text())
    V,CNF=reconstruct(data)
    print(f"Validated {len(data['core'])} rainbow-stock descriptors; {V-1} nonconstant Boolean variables, {len(CNF)} clauses.")
    if a.dimacs:
        pathlib.Path(a.dimacs).write_text(f"p cnf {V} {len(CNF)}\n"+"".join(" ".join(map(str,L))+" 0\n" for L in CNF))
    r=z3_unsat(V,CNF);print({-1:"UNSAT",0:"UNKNOWN",1:"SAT"}.get(r,str(r)))
    return 0 if r==-1 else 1
if __name__=="__main__":sys.exit(main())
