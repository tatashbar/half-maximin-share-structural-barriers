(function(){

function shapes(size){let out=[];for(let d=0;d<=Math.min(size,8-size);d++){function rec(D,used,start){if(D.length===d){let avail=Array.from({length:8},(_,i)=>i).filter(i=>!(used>>i&1)),k=size-d;function co(i,A){if(A.length===k){out.push({D:D.map(x=>x.slice()),tags:A.slice()});return}if(i>=avail.length||A.length+avail.length-i<k)return;co(i+1,[...A,avail[i]]);co(i+1,A)}co(0,[]);return}for(let a=start;a<8;a++)if(!(used>>a&1))for(let c=a+1;c<8;c++)if(!(used>>c&1))rec([...D,[a,c]],used|(1<<a)|(1<<c),a+1)}rec([],0,0)}return out}
function holderGroup(short){let P=[];function perm(A,B){if(!B.length){if(short&&A[0]!==0)return;for(let z=0;z<16;z++)P.push(Array.from({length:8},(_,i)=>2*A[i>>1]+((i&1)^(z>>(i>>1)&1))));return}for(let q of B)perm([...A,q],B.filter(x=>x!==q))}perm([],[0,1,2,3]);return P}
const norm=A=>JSON.stringify(A.map(e=>e.slice().sort((a,b)=>a-b)).sort((a,b)=>a[0]-b[0]||a[1]-b[1]));
function shapeReps(P){let seen=new Set(),R=[];for(let S of shapes(6)){let key=JSON.stringify([norm(S.D),S.tags]);if(seen.has(key))continue;R.push(S);for(let p of P)seen.add(JSON.stringify([norm(S.D.map(e=>e.map(g=>p[g]))),S.tags.map(g=>p[g]).sort((a,b)=>a-b)]))}return R}
function bCases(S,P,Bsize,callback){let A=[...S.D,...S.tags.map((a,k)=>[a,8+k])],map=new Map(S.tags.map((a,k)=>[a,8+k])),freeA=S.tags.length,Akey=norm(A),Aut=P.map(p=>{let ext=p.slice();for(let[a,x]of map){if(!map.has(p[a]))return null;ext[x]=map.get(p[a])}return norm(A.map(e=>e.map(g=>ext[g])))===Akey?ext:null}).filter(Boolean),seen=new Set(),total=0,canon=0;
for(let T of shapes(Bsize)){let forced=T.tags.map(b=>map.get(b^1)),usedForced=new Set(forced.filter(x=>x!==undefined));function rec(k,BB,used,newCount){if(k===T.tags.length){total++;let B=[...T.D,...BB],best=null;for(let p of Aut){let ext=p.slice(),next=8+freeA,rows=B.slice().sort((e,f)=>p[e[0]]-p[f[0]]);for(let[a,b]of rows)if(ext[b]===undefined)ext[b]=next++;let key=norm(B.map(e=>e.map(g=>ext[g])));if(best===null||key<best)best=key}if(seen.has(best))return false;seen.add(best);canon++;return callback({A,B})}
let b=T.tags[k],f=forced[k];if(f!==undefined){if(used.has(f))return false;used.add(f);let z=rec(k+1,[...BB,[b,f]],used,newCount);used.delete(f);return z}for(let x=8;x<8+freeA;x++)if(!used.has(x)&&!usedForced.has(x)){used.add(x);let z=rec(k+1,[...BB,[b,x]],used,newCount);used.delete(x);if(z)return z}let x=8+freeA+newCount;used.add(x);let z=rec(k+1,[...BB,[b,x]],used,newCount+1);used.delete(x);return z}
if(rec(0,[],new Set(),0))return {total,canon,stop:true}}
return {total,canon,stop:false}}

const m=24,ALL=(1<<m)-1,anchor=Array.from({length:4},(_,i)=>(1<<(2*i))|(1<<(2*i+1))),EG=[];for(let a=0;a<m;a++)for(let b=a+1;b<m;b++)EG.push([a,b,(1<<a)|(1<<b)]);const pcount=x=>{let n=0;while(x){x&=x-1;n++}return n},eMask=([a,b])=>(1<<a)|(1<<b);function solve({A,B},Target){let R=anchor.map(x=>[x]);R.push(A.map(eMask),B.map(eMask));let stocks4=[],stocks3=Array.from({length:4},()=>Array.from({length:4},()=>new Set()));function rec(i,L,U,k,target,out){if(k===target){out(L,U);return}if(i===6||k+6-i<target)return;for(let e of R[i])if(!(U&e))rec(i+1,L|(1<<i),U|e,k+1,target,out);rec(i+1,L,U,k,target,out)}rec(0,0,0,0,4,(L,U)=>stocks4.push([L,U]));rec(0,0,0,0,3,(L,U)=>{for(let i=0;i<4;i++)if(!(L>>i&1))for(let j=i+1;j<4;j++)if(!(L>>j&1)){stocks3[i][j].add(U);stocks3[j][i].add(U)}});let E=Array.from({length:4},(_,i)=>EG.filter(([a,b,e])=>!(e&anchor[i])&&stocks4.every(([L,U])=>(L>>i&1)||!!(e&U)))),bit=E.map(Q=>Q.map((_,k)=>1n<<BigInt(k))),P=E.map(Q=>new Map()),D=E.map(Q=>(1n<<BigInt(Q.length))-1n);let map=bit.map(Q=>new Map(Q.map((x,i)=>[x,i]))),FF=Array.from({length:4},()=>Array(4));for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j){let M=[...stocks3[i][j]],Z0=M.map(U=>E[j].reduce((z,x,e)=>z|(!(x[2]&U)?bit[j][e]:0n),0n));FF[i][j]=E[i].map((x,e)=>{let u=0n;for(let k=0;k<M.length;k++)if(!(x[2]&M[k]))u|=Z0[k];return u&E[j].reduce((z,y,k)=>z|(!(y[2]&x[2])?bit[j][k]:0n),0n)})}
function exists(i,S){let c=P[i];if(c.has(S))return c.get(S);let adj=new Int32Array(m),Q=S;while(Q){let z=Q&-Q;Q^=z;let k=map[i].get(z),[a,b]=E[i][k];adj[a]|=1<<b;adj[b]|=1<<a}let avail=ALL^anchor[i],memo=new Set();function rec(U,k){if(!k)return true;let V=0,o=0;for(let a=0;a<m;a++)if((U>>a&1)&&(adj[a]&U)){V|=1<<a;o++}if(o<2*k)return false;let key=V*8+k;if(memo.has(key))return false;let a=-1,mi=99,L=0;for(let q=V;q;q&=q-1){let z=q&-q,j=31-Math.clz32(z),M0=adj[j]&V,d=pcount(M0);if(d<mi){mi=d;a=j;L=M0;if(d===1)break}}for(let q=L;q;q&=q-1){let z=q&-q;if(rec(V^(1<<a)^z,k-1))return true}if(o>2*k&&rec(V^(1<<a),k))return true;memo.add(key);return false}let ok=rec(avail,Target[i]);c.set(S,ok);return ok}
for(let[L,U]of stocks4)for(let i=4;i<6;i++)if(!(L>>i&1)&&R[i].some(e=>!(e&U)))return {ok:false,removed:0};let changed=true,removed=0;while(changed){changed=false;for(let i=0;i<4;i++){if(!exists(i,D[i]))return {ok:false,removed};let Q=D[i];while(Q){let z=Q&-Q;Q^=z;let e=map[i].get(z),ok=true;for(let j=0;j<4;j++)if(i!==j&&!exists(j,D[j]&~FF[i][j][e])){ok=false;break}if(!ok){D[i]^=z;removed++;changed=true}}}}return {ok:true,removed,allowed:D.map((x,i)=>{let L=[];while(x){let z=x&-x;x^=z;L.push(E[i][map[i].get(z)][2])}return L})}}


function matchsets(L,h,target){let adj=new Int32Array(m);for(let e of L){let a=31-Math.clz32(e&-e),b=31-Math.clz32(e^(e&-e));adj[a]|=1<<b;adj[b]|=1<<a}let out=[];function rec(U,k,A){if(!k){out.push(A.slice());return}let V=0,o=0;for(let a=0;a<m;a++)if((U>>a&1)&&(adj[a]&U)){V|=1<<a;o++}if(o<2*k)return;let z=V&-V,a=31-Math.clz32(z),Q=adj[a]&V;while(Q){let w=Q&-Q;Q^=w;rec(V^z^w,k-1,[...A,z|w])}if(o>2*k)rec(V^z,k,A)}rec(ALL^anchor[h],target,[]);return out}
function rainbow5(R){for(let miss=0;miss<6;miss++){function dfs(i,U,A){if(i===6)return A;if(i===miss)return dfs(i+1,U,A);for(let e of R[i])if(!(U&e)){let z=dfs(i+1,U|e,[...A,[i,e]]);if(z)return z}return null}let a=dfs(0,0,[]);if(a)return a}return null}


let stats=[];
for(let short of [true,false]){
 let P=holderGroup(short),R=shapeReps(P),Bsize=short?6:5,Target=short?[4,5,5,5]:[5,5,5,5],tot=0,can=0,gone=0,surv=0,nodes=0;
 console.log({branch:short?"short-holder":"short-missing",Aorbits:R.length,Bshapes:shapes(Bsize).length,group:P.length});
 for(let ai=0;ai<(short?R.length:8);ai++){
  let z=bCases(R[ai],P,Bsize,S=>{
   let q=solve(S,Target);if(!q.ok){gone++;return false}surv++;
   let Opt=q.allowed.map((L,h)=>matchsets(L,h,Target[h])),sizes=Opt.map(x=>x.length),order=[0,1,2,3].sort((a,b)=>sizes[a]-sizes[b]),RR=anchor.map(x=>[x]);RR.push(S.A.map(eMask),S.B.map(eMask));
   function rec(d){nodes++;if(rainbow5(RR))return null;if(d===4)return RR.map(x=>x.slice());let i=order[d],allowed=q.allowed[i].filter(e=>{RR[i]=[anchor[i],e];let ok=!rainbow5(RR);RR[i]=[anchor[i]];return ok});let opts=matchsets(allowed,i,Target[i]);for(let A of opts){RR[i]=[anchor[i],...A];let z=rec(d+1);if(z)return z}RR[i]=[anchor[i]];return null}
   let ans=rec(0);if(ans){let out=ans.map(A=>A.map(e=>{let a=31-Math.clz32(e&-e),b=31-Math.clz32(e^(e&-e));return [a,b]}));console.log({COUNTER:true,short,S,out,sizes,nodes});return true}
   return false
  });tot+=z.total;can+=z.canon;console.log({short,ai,tot,can,gone,surv,nodes});if(z.stop)return;
 }stats.push({short,tot,can,gone,surv,nodes});
}
console.log({FULL:true,stats})

})()