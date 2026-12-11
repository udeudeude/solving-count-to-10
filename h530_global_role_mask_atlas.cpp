// H530 exhaustive exact original-deck rank1..3 priority-mask atlas.
// Full population of every predeal three-bit seat role, modulo permutations
// of equal-length seats. Returns exact integer numerators over 24036012000.
// Scope: FIRST simultaneous one-card round, not eventual game victory.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
using A=array<int,6>;
struct Scenario {array<unsigned char,6> status; U weight;};
static U C[31][4];
void init(){
 for(int n=0;n<=30;n++){
  C[n][0]=1;
  for(int k=1;k<=3;k++)
   C[n][k]=(k<=n ? (k==n ? 1 : (n ? C[n-1][k-1]+C[n-1][k] : 0)) : 0);
 }
}
vector<A> allocations(int n){
 vector<A> out;
 for(int x=0;x<n;x++)for(int y=x;y<n;y++)for(int z=y;z<n;z++){
  A a{};a[x]++;a[y]++;a[z]++;out.push_back(a);
 }
 return out;
}
vector<Scenario> physical(int n,A sizes,U &denom){
 auto al=allocations(n);
 vector<Scenario> scenarios;
 denom=C[30][3]*C[27][3]*C[24][3];
 U total=0;
 for(const auto&a:al){
  U w1=1;A rem1{};
  for(int i=0;i<n;i++){w1*=C[sizes[i]][a[i]];rem1[i]=sizes[i]-a[i];}
  for(const auto&b:al){
   bool ok=true;U w2=w1;A rem2{};
   for(int i=0;i<n;i++){
    if(b[i]>rem1[i]){ok=false;break;}
    w2*=C[rem1[i]][b[i]];rem2[i]=rem1[i]-b[i];
   }
   if(!ok)continue;
   for(const auto&c:al){
    ok=true;U w=w2;Scenario sc{};
    for(int i=0;i<n;i++){
     if(c[i]>rem2[i]){ok=false;break;}
     w*=C[rem2[i]][c[i]];
     int bits=int(a[i]>0)+2*int(b[i]>0)+4*int(c[i]>0);
     int nohigh=int(rem2[i]-c[i]==0);
     sc.status[i]=bits+8*nohigh;
    }
    if(!ok)continue;
    sc.weight=w;total+=w;scenarios.push_back(sc);
   }
  }
 }
 assert(total==denom);
 return scenarios;
}
int action[16][8];
void prepare(){
 for(int state=0;state<16;state++)for(int mask=0;mask<8;mask++){
  int bits=state&7,attempt=bits&mask;
  if(!attempt && (state&8))attempt=bits;
  int move=0;
  for(int rank=1;rank<=3;rank++)
   if(attempt&(1<<(rank-1))){move=rank;break;}
  action[state][mask]=move;
 }
}
struct Result {U through2=0, success=0, death=0;};
Result evaluate(const vector<Scenario>&scenarios,int n,const A&chart){
 Result out{};
 for(const auto&sc:scenarios){
  int counts[4]={0,0,0,0};
  for(int i=0;i<n;i++)counts[action[sc.status[i]][chart[i]]]++;
  bool first=counts[1]==1 && counts[2]==1;
  out.through2+=sc.weight*first;
  out.success+=sc.weight*(first && counts[3]==1);
  out.death+=sc.weight*(counts[1]==3 || counts[2]==3 || counts[3]==3);
 }
 return out;
}
void display(int n,const char*label,const A&chart,const Result&r,U denom){
 cout<<"count="<<n<<" "<<label<<" roles=";
 for(int i=0;i<n;i++)cout<<chart[i]<<(i+1<n?",":"");
 cout<<" success="<<r.success<<"/"<<denom<<"="<<double(r.success)/denom;
 cout<<" death="<<r.death<<"/"<<denom<<"="<<double(r.death)/denom;
 cout<<" through2="<<double(r.through2)/denom<<"\n";
}
void exhaust(int n,const vector<Scenario>&scenarios,U denom,const A&baseline){
 A chart{},best_chart{},safe_chart{},risk_chart{};
 U best=0,best_safe=0,best_score=0;
 int classes=0,zero_death=0,best_ties=0,safe_ties=0;
 auto visit=[&](const A&x){
  classes++;
  Result r=evaluate(scenarios,n,x);
  if(r.success>best){best=r.success;best_chart=x;best_ties=1;}
  else if(r.success==best)best_ties++;
  if(r.death==0){
   zero_death++;
   if(r.success>best_safe){best_safe=r.success;safe_chart=x;safe_ties=1;}
   else if(r.success==best_safe)safe_ties++;
  }
  U score=r.success>=r.death?r.success-r.death:0;
  if(score>best_score){best_score=score;risk_chart=x;}
 };
 if(n==4){
  // Equal-length seats 0 and 1 may be interchanged, as may seats 2 and 3.
  for(int a=0;a<8;a++)for(int b=a;b<8;b++)
   for(int c=0;c<8;c++)for(int d=c;d<8;d++){
    chart[0]=a;chart[1]=b;chart[2]=c;chart[3]=d;visit(chart);
   }
 } else {
  // FIVE/SIX have equal hand lengths; masks are classified by multisets.
  auto rec=[&](auto&&self,int at,int low)->void{
   if(at==n){visit(chart);return;}
   for(int m=low;m<8;m++){chart[at]=m;self(self,at+1,m);}
  };
  rec(rec,0,0);
 }
 assert(classes==(n==4?1296:n==5?792:1716));
 assert(best==(n==4?5714768304ULL:n==5?5128018480ULL:4697167500ULL));
 assert(best_safe==(n==4?5694276000ULL:n==5?4703462400ULL:4539013000ULL));
 assert(zero_death==(n==4?324:n==5?54:50));
 cout<<"NUM_CLASSES="<<classes<<" NUM_ZERO_DEATH="<<zero_death
     <<" TOTAL_SCENARIOS="<<scenarios.size()
     <<" TIES="<<best_ties<<" SAFE_TIES="<<safe_ties<<"\n";
 display(n,"reference",baseline,evaluate(scenarios,n,baseline),denom);
 display(n,"global_prefix_best",best_chart,evaluate(scenarios,n,best_chart),denom);
 display(n,"global_zero_low_death_best",safe_chart,evaluate(scenarios,n,safe_chart),denom);
 display(n,"global_prefix_minus_death_best",risk_chart,evaluate(scenarios,n,risk_chart),denom);
}
int main(){
 init();prepare();
 for(int n=4;n<=6;n++){
  A sizes{};
  for(int i=0;i<n;i++)sizes[i]=(n==4?(i<2?8:7):30/n);
  A baseline{};
  if(n==4)baseline={1,4,2,2,0,0};
  if(n==5)baseline={1,2,2,4,4,0};
  if(n==6)baseline={1,1,2,2,4,4};
  U denom=0;
  auto scenarios=physical(n,sizes,denom);
  assert(denom==24036012000ULL);
  exhaust(n,scenarios,denom,baseline);
 }
}
