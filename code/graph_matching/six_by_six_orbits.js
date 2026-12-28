// Independent physical/orbit coverage check. Run from this directory.
const fs=require("fs"),vm=require("vm");
const src=fs.readFileSync("six_by_six.js","utf8");
const marker="\nconst m=24,ALL=";
if(!src.includes(marker))throw Error("source stage marker");
const z=vm.runInNewContext(src.slice(0,src.indexOf(marker))+"\nenumerateMissing()",{console:{log(){}}});
const norm=A=>JSON.stringify(A.map(e=>e.slice().sort((a,b)=>a-b)).sort((a,b)=>a[0]-b[0]||a[1]-b[1]));
let Shape=[];
function rec(U,D,T,Z){if(!U){if(D.length+T.length===6&&D.length<=2)Shape.push({D,T});return}let x=U&-U,a=31-Math.clz32(x),V=U^x;rec(V,D,[...T,a],Z);rec(V,D,T,[...Z,a]);if(D.length<2){let q=V;while(q){let y=q&-q;q^=y;rec(V^y,[...D,[a,31-Math.clz32(y)]],T,Z)}}}
rec(255,[],[],[]);if(Shape.length!==406)throw Error("independent shape count");
let shapeKey=q=>JSON.stringify([norm(q.D),q.T.slice().sort((a,b)=>a-b)]),Sset=new Set(Shape.map(shapeKey)),P=[];
function perm(A,B){if(!B.length){for(let t=0;t<16;t++)P.push(Array.from({length:8},(_,i)=>2*A[i>>1]+((i&1)^(t>>(i>>1)&1))));return}for(let x of B)perm([...A,x],B.filter(q=>q!==x))}
perm([],[0,1,2,3]);if(P.length!==384)throw Error("group");
let cover=new Set(),counts=[],orbits=[];
for(let {S,cases}of z.stats){let image=new Set(P.map(p=>shapeKey({D:S.D.map(e=>e.map(x=>p[x])),T:S.tags.map(x=>p[x])})));for(let k of image){if(!Sset.has(k)||cover.has(k))throw Error("orbit coverage");cover.add(k)}orbits.push(image.size);let Aset=new Set(S.tags),sum=0;for(let B of Shape){let f=B.T.filter(x=>Aset.has(x^1)).length,t=B.T.length-f,p=S.tags.length-f;let c=1,C=1,F=1;for(let r=1;r<=Math.min(t,p);r++){C=C*(t-r+1)/r;F*=p-r+1;c+=C*F}sum+=c}if(sum!==cases)throw Error("independent B count");counts.push(sum)}
if(cover.size!==406)throw Error("cover missing");
let cache=new Map(),groups=new Set();
for(let {A,B}of z.valid){for(let R of [A,B]){if(R.length!==6||new Set(R.flat()).size!==12||R.some(([a,b])=>a>=8&&b>=8)||R.flat().some(g=>g>=24))throw Error("shape physical")}let Atag=new Map(A.filter(e=>e[1]>=8)),Btag=new Map(B.filter(e=>e[1]>=8));for(let [u,x]of Atag)if(Btag.has(u^1)&&Btag.get(u^1)!==x)throw Error("forced pair");let key=norm(A),G=cache.get(key);if(!G){G=P.map(p=>{let ext=p.slice(),good=true;for(let[u,x]of Atag){if(!Atag.has(p[u])){good=false;break}ext[x]=Atag.get(p[u])}if(!good)return null;return norm(A.map(e=>e.map(g=>ext[g])))===key?ext:null}).filter(Boolean);cache.set(key,G)}let best=null;for(let p of G){let ext=p.slice(),next=8+Atag.size,rows=B.slice().sort((e,f)=>p[e[0]]-p[f[0]]);for(let [a,b]of rows)if(ext[b]===undefined)ext[b]=next++;let phys=A.concat(B).flat(),mapped=[...new Set(phys)].map(g=>ext[g]);if(new Set(mapped).size!==mapped.length)throw Error("bijection");if(norm(A.map(e=>e.map(g=>ext[g])))!==key)throw Error("preserve A");let k=norm(B.map(e=>e.map(g=>ext[g])));if(best===null||k<best)best=k}groups.add(key+"|"+best)}
if(groups.size!==3828)throw Error("canonical count");
console.log(JSON.stringify({OK:true,shapeCount:406,orbits,coverage:cover.size,Bcounts:counts,totalB:counts.reduce((s,x)=>s+x,0),canonical:groups.size}));