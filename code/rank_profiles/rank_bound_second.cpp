// Second check of the bound "at least 12 local games with a winning set of three goods" (quadratic punctured geometry).
// The constraints are found by explicit assignment of goods to hosts (augmenting paths, no Hall condition); the search uses a
// greedy bound by disjoint constraints. Compile: g++ -O2 -std=c++17 -static rank_bound_second.cpp -o rank_bound_second
#include <bits/stdc++.h>
#include <cassert>
using namespace std; typedef unsigned __int128 S; typedef unsigned long long u64;
int pc(S x){return __builtin_popcountll((u64)x)+__builtin_popcountll((u64)(x>>64));}
S G[6][6];
bool assign_(const vector<S>&A,const vector<int>&q,S V){ // give every good of V to a carrier containing it, carrier k gets q[k]
  vector<int> g; for(int i=0;i<98;i++) if(V>>i&1) g.push_back(i);
  vector<vector<int>> has(5); 
  for(int x:g){ // augment: carriers graph
    vector<int> par(5,-2),via(5,-1); deque<int> Q; for(int k=0;k<5;k++) if(A[k]>>x&1){par[k]=-1;via[k]=x;Q.push_back(k);}
    int e=-1; while(!Q.empty()){int k=Q.front();Q.pop_front(); if((int)has[k].size()<q[k]){e=k;break;}
      for(int y:has[k]) for(int l=0;l<5;l++) if(par[l]==-2&&(A[l]>>y&1)){par[l]=k;via[l]=y;Q.push_back(l);} }
    if(e<0) return false;
    while(true){int p=par[e];int y=via[e];has[e].push_back(y); if(p==-1)break; auto it=find(has[p].begin(),has[p].end(),y);has[p].erase(it);e=p;}
  } return true;}
vector<u64> M; long long nodes=0;
bool rec(const vector<u64>&un,u64 banned,int left){ nodes++;
  if(un.empty()) return true; if(!left) return false;
  vector<u64> c; for(u64 a:un){a&=~banned; if(!a) return false; c.push_back(a);} 
  sort(c.begin(),c.end(),[](u64 a,u64 b){int p=__builtin_popcountll(a),q=__builtin_popcountll(b);return p<q||(p==q&&a<b);});
  u64 used=0;int k=0; for(u64 a:c) if(!(a&used)){used|=a;if(++k>left) return false;}
  int d[36]={};for(u64 a:c)for(u64 z=a;z;z&=z-1)d[__builtin_ctzll(z)]++;
  vector<int> s(d,d+36);sort(s.rbegin(),s.rend());long t=0;for(int i=0;i<left;i++)t+=s[i]; if(t<(long)c.size()) return false;
  vector<int> v;for(u64 z=c[0];z;z&=z-1)v.push_back(__builtin_ctzll(z)); sort(v.begin(),v.end(),[&](int a,int b){return d[a]>d[b];});
  for(int x:v){vector<u64> n;for(u64 a:c) if(!(a>>x&1)) n.push_back(a); if(rec(n,banned,left-1)) return true; banned|=1ULL<<x;}
  return false;}
int main(){
  for(int c=0;c<2;c++)for(int x=0;x<7;x++)for(int y=0;y<7;y++)for(int i=0;i<6;i++){int b=((y-i*x-c*i*i)%7+70)%7; if(b) G[i][b-1]|=(S)1<<(49*c+7*x+y);}
  set<u64> C; long pairs=0; set<pair<int,pair<u64,u64>>> occ;
  for(int o=0;o<6;o++){ vector<pair<S,u64>> P;
    for(int w=0;w<7776;w++){int t=w;vector<S>A;vector<int>h;S u=0;for(int i=0;i<6;i++)if(i!=o){int j=t%6;t/=6;A.push_back(G[i][j]);h.push_back(6*i+j);u|=A.back();}
      int m=pc(u); if(m<55) continue; assert(m<=56);
      for(int e=-1;e<5;e++){vector<int>q(5,11);if(e>=0)q[e]=12;int D=55+(e>=0); if(D>m) continue; u64 as=0;for(int k=0;k<5;k++)if(k!=e)as|=1ULL<<h[k];
        if(D==m){if(assign_(A,q,u))P.push_back({u,as});}
        else for(int g=0;g<98;g++) if(u>>g&1){S V=u&~((S)1<<g); if(assign_(A,q,V))P.push_back({V,as});}}}
    pairs+=P.size(); for(auto&p:P)occ.insert({o,{(u64)p.first,(u64)(p.first>>64)}});
    for(int j=0;j<6;j++){ map<pair<u64,u64>,set<u64>> T; for(auto&p:P){S t=p.first&G[o][j];
        if(pc(t)<=2)C.insert(p.second); if(pc(t)==3)C.insert(p.second|1ULL<<(6*o+j)); T[{(u64)t,(u64)(t>>64)}].insert(p.second);}
      for(auto a=T.begin();a!=T.end();++a)for(auto b=next(a);b!=T.end();++b) if(!(a->first.first&b->first.first)&&!(a->first.second&b->first.second)) for(u64 x:a->second)for(u64 y:b->second)C.insert(x|y);}
  }
  vector<u64> c(C.begin(),C.end()); sort(c.begin(),c.end(),[](u64 a,u64 b){int p=__builtin_popcountll(a),q=__builtin_popcountll(b);return p<q||(p==q&&a<b);});
  for(u64 a:c){bool k=true;for(u64 b:M)if((a&b)==b){k=false;break;} if(k)M.push_back(a);}
  printf("unions %zu with quotas %ld constraints %zu minimal %zu\n",occ.size(),pairs,c.size(),M.size());
  for(int k=11;k<=12;k++){nodes=0;bool r=rec(M,0,k);printf("hitting set of size <= %d: %s, nodes %lld\n",k,r?"EXISTS":"NONE",nodes);fflush(stdout);}
}
