// Exact two-stage modulus certificate; fallback reconstructs full residue from path.
// Every truncation that is used to prune has an actual zero, not a heuristic.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <chrono>
using namespace std;using ULL=unsigned long long;
struct Level {
 int H;mpz_class mod,two,inv;vector<array<mpz_class,9>> f;
 Level(int HH,int h):H(HH),f(H){
  mpz_ui_pow_ui(mod.get_mpz_t(),5,H);mpz_ui_pow_ui(two.get_mpz_t(),2,H);assert(mpz_invert(inv.get_mpz_t(),two.get_mpz_t(),mod.get_mpz_t()));mpz_class order=mod/5,d,p,base=20736,step;
  mpz_ui_pow_ui(d.get_mpz_t(),5,h);d-=1;assert(mpz_invert(p.get_mpz_t(),d.get_mpz_t(),order.get_mpz_t()));mpz_powm(step.get_mpz_t(),base.get_mpz_t(),p.get_mpz_t(),mod.get_mpz_t());
  for(int j=0;j<H;j++){f[j][4]=1;for(int k=1;k<=4;k++){f[j][4+k]=(f[j][3+k]*step)%mod;assert(mpz_invert(f[j][4-k].get_mpz_t(),f[j][4+k].get_mpz_t(),mod.get_mpz_t()));}mpz_powm_ui(step.get_mpz_t(),step.get_mpz_t(),5,mod.get_mpz_t());}
 }
 int zero(const mpz_class &u) const{mpz_class r=((u*inv)%mod)*two;string s=r.get_str();auto p=s.rfind('0');if(p!=string::npos)return s.size()-p;return int(s.size())<H?int(s.size())+1:0;}
 mpz_class mul(const mpz_class &u,int j,int d)const {if(j>=H-1)return u;return (u*f[j][d+4])%mod;}
};
struct Search{
 int H,W,h,a;Level lo,hi;vector<int>act;vector<pair<int,int>>path;ULL nodes=0,unresolved=0,fallback=0;int maxK=0;
 Search(int H_,int W_,int h_):H(H_),W(W_),h(h_),lo(min(H_,64),h_),hi(H_,h_),act(h_,0){}
 void visit(const mpz_class &u,int last,int w,int active){
  nodes++;int K=lo.zero(u);
  if(!K){fallback++;mpz_class v=1;for(int i=0;i<a;i++)v*=12;for(auto [j,d]:path)v=hi.mul(v,j,d);K=hi.zero(v);if(!K){unresolved++;return;}}
  maxK=max(maxK,K);if(K<=last+2||w==W)return;
  int left=W-w-active;assert(left>=0);
  for(int j=last+1;j<K-1;j++){int z=j%h,old=act[z];if(!old&&left<2)continue;int first=old?0:1,final=(old&&left==0)?0:4;
   for(int nd=first;nd<=final;nd++){if(nd==old)continue;act[z]=nd;path.emplace_back(j,old-nd);mpz_class v=lo.mul(u,j,old-nd);visit(v,j,w+1,active+(nd!=0)-(old!=0));path.pop_back();act[z]=old;}
  }
 }
 void run(int root0,int root1){mpz_class u=1;for(a=0;a<4;a++){if(a>=root0&&a<=root1)visit(u,-1,0,0);u=(12*u)%lo.mod;}}
};
int main(int argc,char**argv){if(argc!=5&&argc!=7){cerr<<"usage: lag_hybrid H W h0 h1 [a0 a1]\n";return 1;}int H=stoi(argv[1]),W=stoi(argv[2]),h0=stoi(argv[3]),h1=stoi(argv[4]);assert(H>=2&&W>=2&&h0>=1&&h1>=h0);int a0=argc==7?stoi(argv[5]):0,a1=argc==7?stoi(argv[6]):3;assert(a0>=0&&a1<=3&&a0<=a1);ULL total=0,unres=0,fallback=0;int mx=0;auto start=chrono::steady_clock::now();for(int h=h0;h<=h1;h++){Search s(H,W,h);s.run(a0,a1);total+=s.nodes;unres+=s.unresolved;fallback+=s.fallback;mx=max(mx,s.maxK);cout<<"h= "<<h<<" nodes= "<<s.nodes<<" maxK= "<<s.maxK<<" unresolved= "<<s.unresolved<<" fallback= "<<s.fallback<<" elapsed= "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;}cout<<"TOTAL lag nodes "<<total<<" unresolved "<<unres<<" maxK "<<mx<<" fallback "<<fallback<<endl;return unres?2:0;}
