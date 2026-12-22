// All sequences of A (=U) and B (=M): compare empty->empty counts for M-, M+ and the 231 model M*.
// f[n] = array over words of length n; first letter is the TOP bit, x=0,y=1. Arithmetic mod 2^64.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<vector<u64>> F;
static F zero(int cap){F f(cap+1);for(int n=0;n<=cap;n++)f[n].assign(1u<<n,0);return f;}
static F U(const F&f,int cap,int mode){ // mode0 both,1 only x,2 only y ; output degrees <=cap (needs f up to cap+1 when available)
 F g=zero(cap);for(int n=0;n<=cap&&n+1<(int)f.size();n++)for(unsigned w=0;w<(1u<<n);w++)g[n][w]=(mode!=2?f[n+1][w]:0)+(mode!=1?f[n+1][w|1u<<n]:0);return g;}
static void addl(F&g,const F&f,int z){for(int n=(int)g.size()-1;n>=1;n--)if(n-1<(int)f.size())for(unsigned w=0;w<(1u<<(n-1));w++)g[n][w|(z?1u<<(n-1):0)]+=f[n-1][w];}
static void geo(F&h,int z){for(int n=1;n<(int)h.size();n++)for(unsigned w=0;w<(1u<<(n-1));w++)h[n][w|(z?1u<<(n-1):0)]+=h[n-1][w];}
static bool nz(const F&f){for(auto&v:f)for(u64 x:v)if(x)return true;return false;}
static F K(const F&f,int cap,int t){ // t=0: J=(1-x)K- : yU+xJUx ; 1: K+=(1-y)^-1(yU+xK+Ux); 2: K'=x(yUy+K'U)
 F g=zero(cap);if(!nz(f)||cap==0)return g;
 if(t==2){F a=U(f,cap-1,0);F k=K(a,cap-1,2);F b=U(f,cap-1,2);addl(k,b,1);addl(g,k,0);return g;}
 F a=U(f,cap-1,0);addl(g,a,1);F b=U(f,cap-1,1);F k=K(b,cap-1,t);addl(g,k,0);if(t==1)geo(g,1);return g;}
static F M(const F&f,int cap,int t){F g=zero(cap);F k=K(f,cap,t);
 if(t==2){for(int n=0;n<=cap;n++)g[n]=k[n];}else addl(g,k,0);
 addl(g,f,1);geo(g,t==0?0:1);return g;}
u64 cnt=0,mx=0;int L;
void rec(array<F,3>&s,int len,int a){ // a = number of A still to come (exact), cap of s = a
 if(a==0){u64 v=s[0][0][0];if(s[1][0][0]!=v||s[2][0][0]!=v){puts("MISMATCH");exit(1);}cnt++;mx=max(mx,v);return;}
 bool live=nz(s[0])||nz(s[1])||nz(s[2]);if(!live)return;
 {array<F,3>t;for(int i=0;i<3;i++)t[i]=U(s[i],a-1,0);rec(t,len+1,a-1);}
 if(len+1+a<=L){array<F,3>t;for(int i=0;i<3;i++)t[i]=M(s[i],a,i);rec(t,len+1,a);} }
int main(int c,char**v){L=atoi(v[1]);for(int a=1;a<L;a++){array<F,3>s;for(auto&f:s){f=zero(a);f[0][0]=1;}rec(s,0,a);}
 printf("all sequences length<=%d ending in A: %llu nonzero-reachable, all equal (3 models), max count %llu\n",L,cnt,mx);}
