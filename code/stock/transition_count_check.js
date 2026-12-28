#!/usr/bin/env node
"use strict";
// Exact maximum bad-triple count for the SplitRule. No external dependencies.
// Vertices are ordered distinct triples; edges forbid simultaneous failures.
// Independent sets are cliques of the complement. A greedy proper coloring
// supplies a rigorous upper bound at each branch.
function solve(n) {
  const V=[], index=new Map();
  for(let a=0;a<n;a++) for(let b=0;b<n;b++) if(a!==b)
    for(let c=0;c<n;c++) if(c!==a&&c!==b) {
      index.set([a,b,c].join(),V.length); V.push([a,b,c]);
    }
  const conf=V.map(()=>0n), bit=V.map((_,i)=>1n<<BigInt(i));
  function enumerate(q) {
    if(q.length===5) {
      const [p,x,i,y,j]=q;
      const A=[[p,i,y],[p,i,j],[p,y,i],[p,y,j],[x,i,y],[x,i,j],[x,y,i],[x,y,j]];
      const B=[[i,p,x],[i,p,j],[i,x,p],[i,x,j],[y,p,x],[y,p,j],[y,x,p],[y,x,j]];
      for(const a of A) for(const b of B) {
        const u=index.get(a.join()),v=index.get(b.join());
        conf[u]|=bit[v]; conf[v]|=bit[u];
      }
      return;
    }
    for(let k=0;k<n;k++) if(!q.includes(k)) enumerate(q.concat(k));
  }
  enumerate([]);
  const full=(1n<<BigInt(V.length))-1n;
  const adj=conf.map((c,i)=>full^c^bit[i]);
  const bitidx=new Map(bit.map((b,i)=>[b,i]));
  let best=[],nodes=0;
  function expand(P,C) {
    nodes++;
    if(!P) {if(C.length>best.length) best=C.slice(); return;}
    const order=[],bounds=[]; let rest=P,color=0;
    while(rest) {
      color++; let q=rest;
      while(q) {
        const b=q&-q,v=bitidx.get(b); q^=b; rest^=b;
        q&=~adj[v]; order.push(v); bounds.push(color);
      }
    }
    for(let i=order.length-1;i>=0;i--) {
      if(C.length+bounds[i]<=best.length) return;
      const v=order[i],b=bit[v];
      if(P&b) {C.push(v); expand(P&adj[v],C); C.pop(); P^=b;}
    }
  }
  expand(full,[]);
  for(let i=0;i<best.length;i++) for(let j=i+1;j<best.length;j++)
    if(conf[best[i]]&bit[best[j]]) throw Error("invalid witness");
  if(best.length!==n*(n-2)) throw Error("unexpected optimum");
  return {n,total:V.length,best:best.length,nodes};
}
for(let n=5;n<=9;n++) console.log(JSON.stringify(solve(n)));
