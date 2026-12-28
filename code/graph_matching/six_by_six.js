// Standalone exact proof enumerator for general-graph n=6 rainbow5 theorem.
// Run node six_by_six.js. No dependency or numerical solver.
const log=(x)=>{if(typeof console!=="undefined")console.log(JSON.stringify(x));else text(x)};
function enumerateMissing(){const U=255,m=24,anchor=Array.from({length:4},(_,i)=>[2*i,2*i+1]);let shapes=[];for(let t=0;t<=2;t++){function rec(D,used,start){if(D.length===t){let avail=Array.from({length:8},(_,i)=>i).filter(i=>!(used>>i&1)),k=6-t;function co(i,A){if(A.length===k){shapes.push({D:D.map(x=>x.slice()),tags:A.slice()});return}if(i>=avail.length||A.length+avail.length-i<k)return;co(i+1,[...A,avail[i]]);co(i+1,A)}co(0,[]);return}for(let a=start;a<8;a++)if(!(used>>a&1))for(let c=a+1;c<8;c++)if(!(used>>c&1))rec([...D,[a,c]],used|(1<<a)|(1<<c),a+1)}rec([],0,0)}if(shapes.length!==406)throw Error("shapes"+shapes.length);let perms=[];function perm(A,B){if(!B.length){for(let z=0;z<16;z++)perms.push(Array.from({length:8},(_,i)=>2*A[i>>1]+((i&1)^(z>>(i>>1)&1))));return}for(let q of B)perm([...A,q],B.filter(x=>x!==q))}perm([],[0,1,2,3]);let enc=S=>JSON.stringify([S.D.map(x=>x.slice().sort((a,b)=>a-b)).sort((a,b)=>a[0]-b[0]),S.tags.slice().sort((a,b)=>a-b)]),seen=new Set(),reps=[];for(let S of shapes){let k=enc(S);if(seen.has(k))continue;reps.push(S);for(let p of perms)seen.add(enc({D:S.D.map(x=>x.map(g=>p[g])),tags:S.tags.map(x=>p[x])}))}log({shapes:shapes.length,reps:reps.length});let nCases=0,imm=0,indiv=0,valid=[],stats=[];const bits=Array.from({length:m},(_,i)=>1<<i),ALL=(1<<m)-1;
function edge(x,y){return bits[x]|bits[y]}
function check(A,B){let R=anchor.map(x=>[edge(...x)]);R.push(A.map(x=>edge(...x)),B.map(x=>edge(...x)));let forbidden=Array.from({length:4},()=>new Uint32Array(m));function rec(i,L,V,k){if(k===4){let free=ALL^V;for(let j=0;j<6;j++)if(!(L>>j&1)){if(j>=4){for(let e of R[j])if(!(V&e))return false}else{for(let a=0;a<m;a++)if(free>>a&1)forbidden[j][a]|=free^(1<<a)}}return true}if(i===6||k+6-i<4)return true;for(let e of R[i])if(!(V&e)&&!rec(i+1,L|1<<i,V|e,k+1))return false;return rec(i+1,L,V,k)}if(!rec(0,0,0,0)){imm++;return false}for(let h=0;h<4;h++){let avail=ALL^(bits[2*h]|bits[2*h+1]),adj=Array.from({length:m},(_,i)=>avail&~forbidden[h][i]&~bits[i]);let memo=new Map();function pm(S,k){if(!k)return true;if(S.toString(2).replaceAll("0","").length<2*k)return false;let key=S*8+k;if(memo.has(key))return false;let i=31-Math.clz32(S&-S),Q=adj[i]&S;while(Q){let z=Q&-Q;Q^=z;if(pm(S^bits[i]^z,k-1))return true}if(pm(S^bits[i],k))return true;memo.set(key,1);return false}if(!pm(avail,5)){indiv++;return false}}return true}
for(let ai=0;ai<reps.length;ai++){let S=reps[ai],A=[...S.D,...S.tags.map((a,k)=>[a,8+k])],map=new Map(S.tags.map((a,k)=>[a,8+k])),before=nCases,old=valid.length;for(let T of shapes){let forced=T.tags.map(b=>map.get(b^1)),freeA=S.tags.length,usedForced=new Set(forced.filter(x=>x!==undefined));if(usedForced.size!==forced.filter(x=>x!==undefined).length)throw Error("forced");function rec(k,BB,used,newCount){if(k===T.tags.length){nCases++;let B=[...T.D,...BB];if(check(A,B)){valid.push({A,B});}return}let b=T.tags[k],f=forced[k];if(f!==undefined){if(used.has(f))return;used.add(f);rec(k+1,[...BB,[b,f]],used,newCount);used.delete(f);return}for(let x=8;x<8+freeA;x++)if(!used.has(x)&&!usedForced.has(x)){used.add(x);rec(k+1,[...BB,[b,x]],used,newCount);used.delete(x)}let x=8+freeA+newCount;used.add(x);rec(k+1,[...BB,[b,x]],used,newCount+1);used.delete(x)}rec(0,[],new Set(),0)}stats.push({ai,S,cases:nCases-before,valid:valid.length-old});}return {stats,valid,nCases,imm,indiv,perms};}

function canonicalMissing(Z,perms){
 const norm=A=>JSON.stringify(A.map(q=>q.slice().sort((a,b)=>a-b)).sort((a,b)=>a[0]-b[0]||a[1]-b[1])),cache=new Map(),seen=new Set(),out=[];
 for(let {A,B}of Z){
  const key=norm(A);let G=cache.get(key);
  if(!G){const D=A.filter(x=>x[1]<8),T=A.filter(x=>x[1]>=8),tags=new Map(T),Dkey=norm(D);
   G=perms.filter(p=>norm(D.map(([a,b])=>[p[a],p[b]]))===Dkey&&T.every(([a])=>tags.has(p[a]))).map(p=>{let q=p.slice();for(let[a,b]of T)q[b]=tags.get(p[a]);return q});cache.set(key,G);
  }
  let best=null;
  for(let p of G){let nn=p.length,R=B.map(([a,b])=>[p[a],p[b]!==undefined?p[b]:b+100]).sort((a,b)=>a[0]-b[0]),M=new Map();
   for(let x of R)if(x[1]>=108){if(!M.has(x[1]))M.set(x[1],nn++);x[1]=M.get(x[1])}let k=norm(R);if(best===null||k<best)best=k;
  }
  const all=key+"|"+best;if(!seen.has(all)){seen.add(all);out.push({A,B})}
 }
 return {cases:out,stabilizers:[...cache.values()].map(G=>G.length)}
}

const m=24,ALL=(1<<m)-1,anchor=Array.from({length:4},(_,i)=>(1<<(2*i))|(1<<(2*i+1))),EG=[];for(let a=0;a<m;a++)for(let b=a+1;b<m;b++)EG.push([a,b,(1<<a)|(1<<b)]);const pcount=x=>{let n=0;while(x){x&=x-1;n++}return n},eMask=([a,b])=>(1<<a)|(1<<b);function solve({A,B}){let R=anchor.map(x=>[x]);R.push(A.map(eMask),B.map(eMask));let stocks4=[],stocks3=Array.from({length:4},()=>Array.from({length:4},()=>new Set()));function rec(i,L,U,k,target,out){if(k===target){out(L,U);return}if(i===6||k+6-i<target)return;for(let e of R[i])if(!(U&e))rec(i+1,L|(1<<i),U|e,k+1,target,out);rec(i+1,L,U,k,target,out)}rec(0,0,0,0,4,(L,U)=>stocks4.push([L,U]));rec(0,0,0,0,3,(L,U)=>{for(let i=0;i<4;i++)if(!(L>>i&1))for(let j=i+1;j<4;j++)if(!(L>>j&1)){stocks3[i][j].add(U);stocks3[j][i].add(U)}});let E=Array.from({length:4},(_,i)=>EG.filter(([a,b,e])=>!(e&anchor[i])&&stocks4.every(([L,U])=>(L>>i&1)||!!(e&U)))),bit=E.map(Q=>Q.map((_,k)=>1n<<BigInt(k))),P=E.map(Q=>new Map()),D=E.map(Q=>(1n<<BigInt(Q.length))-1n);let map=bit.map(Q=>new Map(Q.map((x,i)=>[x,i]))),FF=Array.from({length:4},()=>Array(4));for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j){let M=[...stocks3[i][j]],Z0=M.map(U=>E[j].reduce((z,x,e)=>z|(!(x[2]&U)?bit[j][e]:0n),0n));FF[i][j]=E[i].map((x,e)=>{let u=0n;for(let k=0;k<M.length;k++)if(!(x[2]&M[k]))u|=Z0[k];return u&E[j].reduce((z,y,k)=>z|(!(y[2]&x[2])?bit[j][k]:0n),0n)})}
function exists(i,S){let c=P[i];if(c.has(S))return c.get(S);let adj=new Int32Array(m),Q=S;while(Q){let z=Q&-Q;Q^=z;let k=map[i].get(z),[a,b]=E[i][k];adj[a]|=1<<b;adj[b]|=1<<a}let avail=ALL^anchor[i],memo=new Set();function rec(U,k){if(!k)return true;let V=0,o=0;for(let a=0;a<m;a++)if((U>>a&1)&&(adj[a]&U)){V|=1<<a;o++}if(o<2*k)return false;let key=V*8+k;if(memo.has(key))return false;let a=-1,mi=99,L=0;for(let q=V;q;q&=q-1){let z=q&-q,j=31-Math.clz32(z),M0=adj[j]&V,d=pcount(M0);if(d<mi){mi=d;a=j;L=M0;if(d===1)break}}for(let q=L;q;q&=q-1){let z=q&-q;if(rec(V^(1<<a)^z,k-1))return true}if(o>2*k&&rec(V^(1<<a),k))return true;memo.add(key);return false}let ok=rec(avail,5);c.set(S,ok);return ok}
let changed=true,removed=0;while(changed){changed=false;for(let i=0;i<4;i++){if(!exists(i,D[i]))return {ok:false,removed};let Q=D[i];while(Q){let z=Q&-Q;Q^=z;let e=map[i].get(z),ok=true;for(let j=0;j<4;j++)if(i!==j&&!exists(j,D[j]&~FF[i][j][e])){ok=false;break}if(!ok){D[i]^=z;removed++;changed=true}}}}return {ok:true,removed,allowed:D.map((x,i)=>{let L=[];while(x){let z=x&-x;x^=z;L.push(E[i][map[i].get(z)][2])}return L})}}


function matchsets(L,h){let adj=new Int32Array(m);for(let e of L){let a=31-Math.clz32(e&-e),b=31-Math.clz32(e^(e&-e));adj[a]|=1<<b;adj[b]|=1<<a}let out=[];function rec(U,k,A){if(!k){out.push(A.slice());return}let V=0,o=0;for(let a=0;a<m;a++)if((U>>a&1)&&(adj[a]&U)){V|=1<<a;o++}if(o<2*k)return;let z=V&-V,a=31-Math.clz32(z),Q=adj[a]&V;while(Q){let w=Q&-Q;Q^=w;rec(V^z^w,k-1,[...A,z|w])}if(o>2*k)rec(V^z,k,A)}rec(ALL^anchor[h],5,[]);return out}
function rainbow5(R){for(let miss=0;miss<6;miss++){function dfs(i,U,A){if(i===6)return A;if(i===miss)return dfs(i+1,U,A);for(let e of R[i])if(!(U&e)){let z=dfs(i+1,U|e,[...A,[i,e]]);if(z)return z}return null}let a=dfs(0,0,[]);if(a)return a}return null}


const miss=enumerateMissing();
log({missingCases:miss.nCases,individualEliminated:miss.indiv,directEliminated:miss.imm,individualSurvivors:miss.valid.length,stats:miss.stats});
const canon=canonicalMissing(miss.valid,miss.perms);
log({canonical:canon.cases.length,stabilizers:canon.stabilizers});
const survivors=[];let removed=0;
for(let k=0;k<canon.cases.length;k++){
 const s=canon.cases[k],q=solve(s);removed+=q.removed;
 if(q.ok)survivors.push({...s,allowed:q.allowed});
}
log({arcEliminated:canon.cases.length-survivors.length,edgeDeletions:removed,arcSurvivors:survivors.map(S=>({A:S.A,B:S.B,counts:S.allowed.map(x=>x.length)}))});
let outcomes=[];
for(let k=0;k<survivors.length;k++){
 const S=survivors[k],Opt=S.allowed.map((L,h)=>matchsets(L,h)),sizes=Opt.map(x=>x.length),order=[0,1,2,3].sort((a,b)=>sizes[a]-sizes[b]),R=anchor.map(x=>[x]);
 R.push(S.A.map(eMask),S.B.map(eMask));let nodes=0,full=0;
 function rec(d){nodes++;if(rainbow5(R))return null;if(d===4){full++;return R.map(x=>x.slice())}let i=order[d];for(let A of Opt[i]){R[i]=[anchor[i],...A];let z=rec(d+1);if(z)return z}R[i]=[anchor[i]];return null}
 const ans=rec(0);if(ans){const out=ans.map(A=>A.map(e=>{let a=31-Math.clz32(e&-e),b=31-Math.clz32(e^(e&-e));return [a,b]}));log({COUNTEREXAMPLE:out});throw Error("counterexample")}
 const r={k,A:S.A,B:S.B,sizes,nodes,full};outcomes.push(r);log(r)
}
log({THEOREM:true,finalCases:outcomes.length,completionNodes:outcomes.reduce((s,x)=>s+x.nodes,0)});
