#!/usr/bin/env python3
"""Exact independent S* counterexample check using complete-allocation DP only.
No LP solver, no Pareto/frontier routine, no floating point. Python standard library.
"""
import json,sys
from fractions import Fraction as F
from pathlib import Path
from itertools import permutations

def require(cond,msg):
    if not cond: raise ValueError(msg)

def det(A):
    n=len(A)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))
def prod(it):
    p=1
    for x in it:p*=x
    return p

def verify(d):
    m=d['m']; agents=d['agents']; n=len(agents); M=(1<<m)-1
    require(n==5 and m==12,'unexpected fixture dimensions')
    K=[]
    for a in agents:
        require(len(a)==n,'must have n blocks')
        table=[0]*(M+1); seen=set()
        for b in a:
            gs=b['goods']; mins=b['minimal']; r=len(gs); B=(1<<r)-1
            require(r and len(set(gs))==r and all(type(g)==int and 0<=g<m and g not in seen for g in gs),'invalid block')
            seen.update(gs);require(mins and all(type(s)==int and 0<s<=B for s in mins),'invalid winning masks')
            w=[any((s&t)==t for t in mins) for s in range(B+1)]
            require(all(w[s]!=w[B^s] for s in range(B+1)),'not self-dual')
            require(all(not w[s] or all(w[s|1<<j] for j in range(r)) for s in range(B+1)),'not monotone')
            for S in range(M+1):
                loc=sum(1<<j for j,g in enumerate(gs) if S>>g&1)
                table[S]+=w[loc]
        # Remaining goods are dummy; extend final block by them without changing winners.
        K.append(table)
    def subm(m):
        s=m
        while True:
            yield s
            if s==0:return
            s=(s-1)&m
    weights=(4,5,5,5,5)
    def opt(serving):
        cur={0:0}
        for i in range(n):
            nxt={}
            for used,v in cur.items():
                for S in ([M^used] if i==n-1 else subm(M^used)):
                    k=K[i][S]
                    if serving and k<1:continue
                    u=used|S;new=v+weights[i]*k
                    if new>nxt.get(u,-1):nxt[u]=new
            cur=nxt
        return cur.get(M,-1)
    require(opt(False)==35,'weighted total maximum is not 35')
    require(opt(True)==34,'best serving score is not 34')
    V=[(0,0,5,2,0),(0,2,0,2,3),(0,5,0,2,0),(5,0,1,1,1),(5,2,0,0,1)]
    p=list(map(F,('17/60','7/18','13/360','1/24','1/4')))
    require(sum(p)==1 and min(p)>0,'invalid lottery')
    require(all(sum(p[j]*V[j][i] for j in range(n))==F(35,24) for i in range(n)),'lottery not balanced')
    require(det(V)==-525,'lottery support rank not certified')
    def witness(v):
        cur={0:()}
        for i in range(n):
            nxt={}
            for used,parts in cur.items():
                for S in ([M^used] if i==n-1 else subm(M^used)):
                    if K[i][S]==v[i]:nxt.setdefault(used|S,parts+(S,))
            cur=nxt
        require(M in cur,'lottery vector not attainable')
        return [[g for g in range(m) if S>>g&1] for S in cur[M]]
    W=[witness(v) for v in V]
    require(all(sum(a*b for a,b in zip(weights,v))==35 for v in V),'lottery not optimal')
    # Critical L=35/24: uniform rational proposed t upper; every t has W(t) >= t·E[V]=35/24.
    # At every critical t, positive support of lottery implies v·t=35/24 for each support row.
    # Matrix determinant !=0 plus proposed t solving it forces unique critical weight.
    # Best serving weighted score=34<35. Thus exact refutation of S*, not RSG(5).
    return {'status':'OK: S* is false; the instance has a rainbow','weighted_unrestricted_max':35,'weighted_serving_max':34,'critical_weights':['4/24','5/24','5/24','5/24','5/24'],'L':'35/24','lottery_vectors':V,'lottery_probabilities':list(map(str,p)),'lottery_allocations':W,'det':det(V)}
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2))
