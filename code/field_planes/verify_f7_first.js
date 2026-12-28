// Exact independent verifier for two implication chains, n6 F7 partial-plane geometry.
const P=[[3,0,2,5,1,6,4],[6,5,0,4,2,3,1],[3,5,1,0,2,4,6],[1,2,4,3,5,6,0],[4,2,0,6,1,3,5],[6,4,0,1,3,5,2]], E=[3,6,2,4,1,4], paths=[[["MONO",7,316,7,317],["MONO",7,317,7,1341],["MONO",7,1341,7,9533],["STOCK",7,9533,22,7969,[[0,4],[2,4],[4,4],[5,4]]],["MONO",22,7969,22,8049],["MONO",22,8049,22,8177],["STOCK",22,8177,31,7092,[[0,0],[1,0],[2,0],[4,2]]],["MONO",31,7092,31,8116],["STOCK",31,8116,19,7815,[[0,5],[1,1],[2,2],[4,0]]],["MONO",19,7815,19,16007],["STOCK",19,16007,7,7875,[[0,4],[2,4],[4,4],[5,4]]],["MONO",7,7875,7,16067]],[["STOCK",7,16067,0,12909,[[2,3],[3,4],[4,5],[5,0]]],["MONO",0,12909,0,12911],["STOCK",0,12911,31,11536,[[1,3],[2,5],[3,2],[4,4]]],["MONO",31,11536,31,16152],["STOCK",31,16152,1,3840,[[1,4],[2,0],[3,3],[4,5]]],["MONO",1,3840,1,3936],["STOCK",1,3936,7,316,[[2,3],[3,4],[4,5],[5,0]]]]]
function assert(x){if(!x)throw Error("certificate failed")}
let W=[];for(let c=0;c<2;c++)for(let x=0;x<7;x++)for(let y=0;y<7;y++)W.push(Array.from({length:6},(_,i)=>{let b=((y-i*x)%7+7)%7;if(c)b=P[i][b];return b==E[i]?-1:b-(b>E[i]?1:0)}))
let G=Array.from({length:36},(_,g)=>W.map((w,k)=>w[g/6|0]===g%6?k:-1).filter(x=>x>=0));assert(G.every(T=>T.length===14))
const ALL=(1<<14)-1
function phys(g,x){return G[g].reduce((s,k,i)=>s|(x>>i&1?1n<<BigInt(k):0n),0n)}
function pc(x){let n=0;while(x){x&=x-1n;n++}return n}
let n=0
for(let T of paths)for(let q=0;q<T.length;q++){
 let [tag,g,x,h,y,S]=T[q]
 if(q){assert(T[q-1][3]===g&&T[q-1][4]===x)}
 if(tag=="MONO")assert(g===h&&(x&y)===x)
 else{
  assert((g/6|0)!==(h/6|0)) // parentheses corrected below
  let X=phys(g,x),Y=phys(h,ALL^y);assert((X&Y)===0n)
  let rows=new Set([g/6|0,h/6|0]);assert(rows.size===2&&S.length===4)
  let A=S.map(([i,b])=>{assert(!rows.has(i)&&i>=0&&i<6&&b>=0&&b<6);rows.add(i);return phys(6*i+b,ALL)&~(X|Y)})
  for(let m=1;m<16;m++){let U=0n,k=0;for(let i=0;i<4;i++)if(m>>i&1){U|=A[i];k++}assert(pc(U)>=12*k)}
  n++
 }
}
assert(paths[0][0][1]===paths[1].at(-1)[3]&&paths[0][0][2]===paths[1].at(-1)[4])
assert(paths[0].at(-1)[3]===paths[1][0][1]&&paths[0].at(-1)[4]===paths[1][0][2])
assert(paths[0][0][1]===paths[0].at(-1)[3]&&(paths[0][0][2]^paths[0].at(-1)[4])===ALL)
console.log("OK",paths.map(x=>x.length),"stock implications",n)
