// joint distribution of (descent tops, RL-max values) on Av(2314), Av(3124), built by inserting the
// maximum; for n<=9 cross-checked against direct filtering of all n! permutations.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<signed char> P;
static bool has(const P&p,const int*q){int n=p.size();
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if((p[i]<p[j])!=(q[0]<q[1]))continue;
 for(int k=j+1;k<n;k++){if((p[i]<p[k])!=(q[0]<q[2])||(p[j]<p[k])!=(q[1]<q[2]))continue;
 for(int l=k+1;l<n;l++)if((p[i]<p[l])==(q[0]<q[3])&&(p[j]<p[l])==(q[1]<q[3])&&(p[k]<p[l])==(q[2]<q[3]))return true;}}return false;}
static u64 key(const signed char*p,int n){u64 S=0,R=0;int m=0;for(int i=n-1;i>=0;i--){if(p[i]>m){m=p[i];R|=1ull<<p[i];}if(i<n-1&&p[i]>p[i+1])S|=1ull<<p[i];}return S<<20|R;}
int N; int type; vector<vector<u64>> keys;
void rec(signed char*p,int n){ if(n==N){keys[0].push_back(key(p,n));return;}
 // gaps g allowed iff prefix p[0..g) avoids 231 (type0) / 312 (type1)
 int lim=n; for(int g=3;g<=n&&lim==n;g++){ // does an occurrence end at g-1 ?
  bool bad=false;int c=p[g-1];
  if(type==0){int mn=99; /* 2 3 1: c<a<b, a before b */ for(int i=0;i<g-1&&!bad;i++) if(p[i]>c){ if(mn<p[i])bad=true; mn=min<int>(mn,p[i]);}}
  else {int mx=-1; /*3 1 2*/ int M=0; for(int i=0;i<g-1&&!bad;i++){ if(p[i]>c)M=1; else if(M)bad=true;} (void)mx;}
  if(bad)lim=g-1;}
 signed char q[24]; for(int g=0;g<=lim;g++){memcpy(q,p,g);q[g]=n+1;memcpy(q+g+1,p+g,n-g);rec(q,n+1);} }
int main(int c,char**v){int mx=atoi(v[1]);const int A[4]={2,3,1,4},B[4]={3,1,2,4};
 for(N=0;N<=mx;N++){vector<u64> k[2];for(type=0;type<2;type++){keys.assign(1,{});signed char p[24];rec(p,0);sort(keys[0].begin(),keys[0].end());k[type]=keys[0];}
  bool direct=true; if(N<=9){P p(N);iota(p.begin(),p.end(),1);vector<u64>d[2];do{if(!has(p,A))d[0].push_back(key(p.data(),N));if(!has(p,B))d[1].push_back(key(p.data(),N));}while(next_permutation(p.begin(),p.end()));
   for(int t=0;t<2;t++){sort(d[t].begin(),d[t].end());direct&=d[t]==k[t];}}
  size_t dc=0;for(size_t i=0;i<k[0].size();i++)dc+=!i||k[0][i]!=k[0][i-1];
  printf("n=%d count %zu %zu distinct(S,R) %zu equal=%d direct_ok=%d%s\n",N,k[0].size(),k[1].size(),dc,(int)(k[0]==k[1]),(int)direct,N<=9?"":" (n/a)");fflush(stdout);}
}
