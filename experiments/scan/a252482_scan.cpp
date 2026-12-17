// Compile: g++ -O3 -std=c++17 -pthread a252482_scan.cpp -o scan
// Run: ./scan 100000000
#include <boost/multiprecision/cpp_int.hpp>
#include <array>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <thread>
#include <vector>
using boost::multiprecision::cpp_int;
constexpr uint32_t BASE=1000000000; constexpr unsigned K=24;
bool ok3[1000];
cpp_int pmod(uint64_t n,unsigned digits){cpp_int mod=1;for(unsigned i=0;i<digits;++i)mod*=10;cpp_int r=1,b=12;while(n){if(n&1)r=r*b%mod;n>>=1;if(n)b=b*b%mod;}return r;}
struct Result{uint64_t a,b,checked=0;std::vector<uint64_t> pass;std::array<uint64_t,K> counts{};};
void scan(Result &out){std::array<uint32_t,K>x{};auto r=pmod(out.a,9*K);for(auto &v:x){v=(r%BASE).convert_to<uint32_t>();r/=BASE;}
for(uint64_t n=out.a;n<=out.b;++n){++out.checked;unsigned j=0;for(;j<K;++j){uint32_t v=x[j];if(!ok3[v%1000]||!ok3[(v/1000)%1000]||!ok3[v/1000000])break;++out.counts[j];}if(j==K)out.pass.push_back(n);
uint64_t carry=0;for(auto &v:x){uint64_t t=uint64_t(v)*12+carry;carry=t/BASE;v=uint32_t(t-carry*BASE);}}}
int main(int argc,char **argv){uint64_t N=argc>1?std::stoull(argv[1]):100000000;unsigned nt=4;for(int v=0;v<1000;++v)ok3[v]=(v%10 && v/10%10 && v/100);cpp_int x=1;for(uint64_t n=0;n<=std::min<uint64_t>(N,199);++n){if(x.str().find('0')==std::string::npos)std::cout<<n<<" ";x*=12;}std::cout<<" (exact powers 0.."<<std::min<uint64_t>(N,199)<<")"<<std::endl;
if(N<200)return 0;std::vector<Result>res(nt);std::vector<std::thread>threads;uint64_t count=N-199;for(unsigned i=0;i<nt;++i){res[i].a=200+count*i/nt;res[i].b=199+count*(i+1)/nt;threads.emplace_back(scan,std::ref(res[i]));}for(auto &t:threads)t.join();std::array<uint64_t,K>totals{};uint64_t checked=0;for(auto &r:res){std::cout<<"Range ["<<r.a<<","<<r.b<<"] checked="<<r.checked<<" no-zero 216-digit suffixes="<<r.pass.size()<<"\n";checked+=r.checked;for(unsigned i=0;i<K;++i)totals[i]+=r.counts[i];for(auto n:r.pass){std::cout<<"216-digit survivor n="<<n;std::string s;if(n<927){cpp_int a=1;for(uint64_t j=0;j<n;++j)a*=12;s=a.str();}else{s=pmod(n,1000).str();if(s.size()<1000)s=std::string(1000-s.size(),'0')+s;}if(s.find('0')!=std::string::npos)std::cout<<" eliminated by exact test\n";else std::cout<<" UNRESOLVED by suffix tests\n";}}
std::cout<<"Total checked="<<checked<<"\n";for(unsigned i=0;i<K;++i)std::cout<<9*(i+1)<<" digits: "<<totals[i]<<"\n";}
