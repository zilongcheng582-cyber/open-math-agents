// Exact GMP implementation of the arbitrary-lag tree (Python reference in lag_certificate.py).
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <chrono>
using namespace std;
using ULL=unsigned long long;
struct Search {
 int H,W,h; mpz_class mod,two,inv,order,base;
 vector<array<mpz_class,9>> f;
 vector<int> act; vector<ULL> counts; ULL unresolved=0; int maxK=0;
 Search(int HH,int WW,int hh):H(HH),W(WW),h(hh),f(H),act(h,0),counts(W+1,0){
 mpz_ui_pow_ui(mod.get_mpz_t(),5,H);mpz_ui_pow_ui(two.get_mpz_t(),2,H);
 mpz_invert(inv.get_mpz_t(),two.get_mpz_t(),mod.get_mpz_t());order=mod/5;
 mpz_class d,p;mpz_ui_pow_ui(d.get_mpz_t(),5,h);d-=1;
 int ok=mpz_invert(p.get_mpz_t(),d.get_mpz_t(),order.get_mpz_t());assert(ok);
 base=20736;mpz_class step;mpz_powm(step.get_mpz_t(),base.get_mpz_t(),p.get_mpz_t(),mod.get_mpz_t());
 for(int j=0;j<H;j++){
  f[j][4]=1;for(int k=1;k<=4;k++){f[j][4+k]=(f[j][3+k]*step)%mod;int ok2=mpz_invert(f[j][4-k].get_mpz_t(),f[j][4+k].get_mpz_t(),mod.get_mpz_t());assert(ok2);}
  mpz_powm_ui(step.get_mpz_t(),step.get_mpz_t(),5,mod.get_mpz_t());
 }
 }
 void visit(const mpz_class &u,int last,int w,int active){
  counts[w]++;
  mpz_class r=((u*inv)%mod)*two;
  string s=r.get_str();auto pos=s.rfind('0');
  int K;if(pos!=string::npos)K=int(s.size()-pos);else if(int(s.size())<H)K=int(s.size())+1;else{unresolved++;return;}
  maxK=max(maxK,K);if(K<=last+2 || w==W)return;
  int left=W-w-active;assert(left>=0);
  // At low remaining budget, only active residue classes can change.
  for(int j=last+1;j<K-1;j++){
   int z=j%h,old=act[z];if(!old&&left<2)continue;
   int lo=old?0:1,hi=(old&&left==0)?0:4;
   for(int nd=lo;nd<=hi;nd++){
    if(nd==old)continue;
    act[z]=nd;mpz_class v=(u*f[j][old-nd+4])%mod;
    visit(v,j,w+1,active+(nd!=0)-(old!=0));act[z]=old;
   }
  }
 }
 ULL run(int root0=0,int root1=3){mpz_class u=1;for(int a=0;a<4;a++){if(a>=root0&&a<=root1)visit(u,-1,0,0);u=(12*u)%mod;}ULL n=0;for(auto c:counts)n+=c;return n;}
};
int main(int argc,char**argv){if(argc!=5&&argc!=7){cerr<<"usage: lag_fast depth W h0 h1 [root0 root1]\n";return 1;}int H=stoi(argv[1]),W=stoi(argv[2]),h0=stoi(argv[3]),h1=stoi(argv[4]);assert(H>=2&&W>=2&&h0>=1&&h1>=h0);ULL total=0,unres=0;int mx=0;auto start=chrono::steady_clock::now();for(int h=h0;h<=h1;h++){Search s(H,W,h);ULL n=s.run(argc==7?stoi(argv[5]):0,argc==7?stoi(argv[6]):3);total+=n;unres+=s.unresolved;mx=max(mx,s.maxK);cout<<"h= "<<h<<" nodes= "<<n<<" maxK= "<<s.maxK<<" unresolved= "<<s.unresolved<<" elapsed= "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;}cout<<"TOTAL lag nodes "<<total<<" unresolved "<<unres<<" maxK "<<mx<<endl;return unres?2:0;}
