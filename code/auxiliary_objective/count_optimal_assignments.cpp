#include<bits/stdc++.h>
using namespace std;
int main(){int n,m;cin>>n>>m;if(n!=5||m!=12) return 2;int F=(1<<m)-1;
vector<vector<int>> K(n,vector<int>(F+1));
for(int i=0;i<n;i++)for(int j=0;j<n;j++){int d,w;cin>>d>>w;vector<int>g(d),mins(w);for(int&x:g)cin>>x;for(int&x:mins)cin>>x;for(int S=0;S<=F;S++){int L=0;for(int z=0;z<d;z++)if(S>>g[z]&1)L|=1<<z;for(int x:mins)if((x&L)==x){K[i][S]++;break;}}}
uint64_t total=0,opt[6]={},serving=0;int mx=-1,ms=-1;vector<int>A(n),witness;
function<void(int)> rec=[&](int g){if(g==m){total++;int s=0,missing=0;for(int i=0;i<n;i++){int k=K[i][A[i]];s+=(i?5:4)*k;missing+=(k==0);}mx=max(mx,s);if(s==35)opt[missing]++;if(!missing){serving++;if(s>ms){ms=s;witness=A;}}return;}for(int i=0;i<n;i++){A[i]|=1<<g;rec(g+1);A[i]^=1<<g;}};
rec(0);cout<<"assignments "<<total<<" global max "<<mx<<" serving "<<serving<<" serving max "<<ms<<"\n";for(int i=0;i<=5;i++)cout<<"optimal missing "<<i<<": "<<opt[i]<<"\n";
cout<<"serving witness";for(int i=0;i<n;i++){cout<<" [";for(int j=0;j<m;j++)if(witness[i]>>j&1)cout<<j<<",";cout<<"] wins "<<K[i][witness[i]];}cout<<"\n";
if(mx!=35||ms!=34||opt[0])return 3;
}
