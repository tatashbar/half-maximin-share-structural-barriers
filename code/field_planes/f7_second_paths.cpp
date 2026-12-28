// Independent finite implication graph on all local masks, no SAT solver.
#include <cassert>
#include <bits/stdc++.h>
using namespace std; using U=__uint128_t; const int K=16384,F=K-1,N=36*K; vector<vector<int>> A(N),R(N); vector<U> H(36); vector<int> G[36];
int pc(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
int loc(int h,U x){int s=0;for(int j=0;j<14;j++)if((x>>G[h][j])&1)s|=1<<j; return s;}
void edge(int a,int b){A[a].push_back(b);R[b].push_back(a);}
long long nstock=0,nunion=0,nraw=0; map<array<int,4>,array<int,4>> witness;
void check(array<int,4> hs,int i,int j,U V,vector<pair<U,int>>& req){for(auto [s,q]:req)if(pc(s&V)<q)return; nunion++;
 for(int a=i*6;a<i*6+6;a++)for(int b=j*6;b<j*6+6;b++){U X=H[a]&~V,Y=H[b]&~V,Z=X&Y;if(pc(X)<3||pc(Y)<3)continue;for(U T=Z;;T=(T-1)&Z){U x=(X&~Z)|T,y=Y&~T;if(pc(x)>=3&&pc(y)>=3){int p=loc(a,x),q=loc(b,y);array<int,4> sig={a,p,b,q}; if(witness.emplace(sig,hs).second){edge(a*K+p,b*K+(F^q));edge(b*K+q,a*K+(F^p));nraw++;}}if(!T)break;}}
}
int main(){int P[6][7]={{0,4,5,2,1,3,6},{0,6,1,2,5,3,4},{0,6,4,5,3,1,2},{0,5,3,4,1,2,6},{0,5,3,6,1,4,2},{0,3,4,5,6,2,1}};
 for(int c=0;c<2;c++)for(int x=0;x<7;x++)for(int y=0;y<7;y++)for(int i=0;i<6;i++){int l=(y-i*x+49)%7;if(c)l=P[i][l];if(l){int h=6*i+l-1,g=c*49+7*x+y;H[h]|=U(1)<<g;G[h].push_back(g);}}
 for(int h=0;h<36;h++){assert(G[h].size()==14);for(int s=0;s<K;s++){for(int b=0;b<14;b++)if(!(s>>b&1))edge(h*K+s,h*K+(s|(1<<b)));if(__builtin_popcount(s)<=2)edge(h*K+s,h*K+(F^s));}}
 for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){vector<int>I;for(int r=0;r<6;r++)if(r!=i&&r!=j)I.push_back(r); for(int t=0;t<1296;t++){int z=t;array<int,4> hs;U U0=0;for(int k=0;k<4;k++){hs[k]=6*I[k]+z%6;z/=6;U0|=H[hs[k]];}int u=pc(U0);if(u<48)continue;vector<pair<U,int>> req;bool ok=true;for(int s=1;s<16;s++){U B=0;for(int k=0;k<4;k++)if(s>>k&1)B|=H[hs[k]];int q=12*__builtin_popcount(s);if(pc(B)<q){ok=false;break;}req.emplace_back(B,q);}if(!ok)continue;nstock++;vector<int> goods;for(int g=0;g<98;g++)if(U0>>g&1)goods.push_back(g);function<void(int,int,U)> rec=[&](int p,int d,U V){if(!d){check(hs,i,j,V,req);return;}for(int a=p;a<=u-d;a++)rec(a+1,d-1,V^(U(1)<<goods[a]));};rec(0,u-48,U0);}}
 cerr<<nstock<<" "<<nunion<<" "<<nraw<<"\n";
 vector<char> seen(N);vector<int> order;for(int start=0;start<N;start++)if(!seen[start]){vector<pair<int,int>> st{{start,0}};seen[start]=1;while(!st.empty()){auto &[x,k]=st.back();if(k==(int)A[x].size()){order.push_back(x);st.pop_back();continue;}int y=A[x][k++];if(!seen[y]){seen[y]=1;st.emplace_back(y,0);}}}vector<int> comp(N,-1);int nc=0;for(auto it=order.rbegin();it!=order.rend();it++)if(comp[*it]<0){vector<int> st{*it};comp[*it]=nc;for(int k=0;k<(int)st.size();k++)for(int y:R[st[k]])if(comp[y]<0){comp[y]=nc;st.push_back(y);}nc++;}
 int t=-1;for(int a=0;a<N;a++)if(comp[a]==comp[a^F]){t=a;break;}if(t<0){cout<<"NO CONTRADICTION\n";return 0;}cerr<<"SCC contradiction "<<t<<"\n";
 for(int rep=0;rep<2;rep++,t^=F){vector<int> prev(N,-1),Q{t};prev[t]=t;for(int k=0;k<(int)Q.size()&&prev[t^F]<0;k++)for(int b:A[Q[k]])if(prev[b]<0){prev[b]=Q[k];Q.push_back(b);}vector<int> path;for(int x=t^F;;x=prev[x]){path.push_back(x);if(x==t)break;}reverse(path.begin(),path.end());cout<<"PATH "<<path.size()-1<<"\n";for(int k=1;k<(int)path.size();k++){int a=path[k-1],b=path[k],h=a/K,i=b/K,s=a%K,z=b%K;cout<<h<<" "<<s<<" "<<i<<" "<<z;if(h==i)cout<<" LOCAL";else{array<int,4> sig={h,s,i,F^z};if(h/6>i/6)sig={i,F^z,h,s};auto hs=witness.at(sig);cout<<" STOCK";for(int x:hs)cout<<" "<<x;}cout<<"\n";}}
}
