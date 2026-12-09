/* H356 exact 4-rank collateral baseline and prior-claimant slack theorem.
 * Starting seats 8/8/7/7, 6x5, 5x6. Rank1..4 priority, private >=2
 * copies or public singleton nominee. Others play a held >=5 card.
 * Exact FIRST REVEAL ONLY; never claim game victories or hidden-hand access.
 */
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using L=long long;
struct World {array<unsigned char,6> c{};};
struct Results {L through3=0, through4=0, four_unique=0, four_double=0, four_triple=0, baseline_through4=0, baseline_rank4triple=0, rescue=0, regression=0;};
L C[31][4];
vector<World> comps(int n){
 vector<World> out;
 for(int a=0;a<n;a++)for(int b=a;b<n;b++)for(int c=b;c<n;c++){
   World w;w.c[a]++;w.c[b]++;w.c[c]++;out.push_back(w);
 }
 return out;
}
void run(int n){
 array<unsigned char,6> cap{};
 for(int i=0;i<n;i++)cap[i]=(n==4?(i<2?8:7):30/n);
 const int first=n==4?2:0, second=n==4?0:1;
 const unsigned third=n==4?((1u<<1)|(1u<<2)):((1u<<2)|(1u<<3));
 vector<World> ws=comps(n);
 array<Results,6> out{};
 L total=0,validworlds=0;
 for(const auto &a:ws){
   array<unsigned char,6> r1=cap;L w1=1;bool ok=true;
   for(int i=0;i<n;i++){
     if(a.c[i]>r1[i]){ok=false;break;}
     w1*=C[r1[i]][a.c[i]];r1[i]-=a.c[i];
   }
   if(!ok)continue;
   for(const auto &b:ws){
     array<unsigned char,6> r2=r1;L w2=w1;ok=true;
     for(int i=0;i<n;i++){
       if(b.c[i]>r2[i]){ok=false;break;}
       w2*=C[r2[i]][b.c[i]];r2[i]-=b.c[i];
     }
     if(!ok)continue;
     for(const auto &c:ws){
       array<unsigned char,6> r3=r2;L w3=w2;ok=true;
       for(int i=0;i<n;i++){
         if(c.c[i]>r3[i]){ok=false;break;}
         w3*=C[r3[i]][c.c[i]];r3[i]-=c.c[i];
       }
       if(!ok)continue;
       unsigned occupied=0;int rank_claims[4]{};
       for(int i=0;i<n;i++){
         if(a.c[i]>=2||(a.c[i]&&i==first)){
           occupied|=1u<<i;rank_claims[1]++;
         } else if(b.c[i]>=2||(b.c[i]&&i==second)){
           occupied|=1u<<i;rank_claims[2]++;
         } else if(c.c[i]>=2||(c.c[i]&&(third&(1u<<i)))){
           occupied|=1u<<i;rank_claims[3]++;
         }
       }
       const bool through3=rank_claims[1]==1&&rank_claims[2]==1&&rank_claims[3]==1;
       for(const auto &d:ws){
         array<unsigned char,6> r4=r3;L w4=w3;ok=true;
         for(int i=0;i<n;i++){
           if(d.c[i]>r4[i]){ok=false;break;}
           w4*=C[r4[i]][d.c[i]];r4[i]-=d.c[i];
         }
         if(!ok)continue;
         total+=w4;validworlds++;
         unsigned certificate=0,singleton=0,present=0;
         for(int i=0;i<n;i++)if(!(occupied&(1u<<i))){
           if(d.c[i]>0)present|=1u<<i;
           if(d.c[i]>=2)certificate|=1u<<i;
           else if(d.c[i]==1)singleton|=1u<<i;
         }
         for(int owner=0;owner<n;owner++){
           int claims=__builtin_popcount(certificate)
                  +((singleton&(1u<<owner))!=0);
           // Original H352/H353 filler takes rank4 whenever ANY remaining
           // seat privately holds it, before any higher-numbered filler.
           int baseline=__builtin_popcount(present);
           out[owner].through3+=w4*through3;
           out[owner].through4+=w4*(through3&&claims==1);
           out[owner].four_unique+=w4*(claims==1);
           out[owner].four_double+=w4*(claims==2);
           out[owner].four_triple+=w4*(claims>=3);
           out[owner].baseline_through4+=w4*(through3&&baseline==1);
           out[owner].baseline_rank4triple+=w4*(baseline==3);
           out[owner].rescue+=w4*(through3&&claims==1&&baseline!=1);
           out[owner].regression+=w4*(through3&&claims!=1&&baseline==1);
         }
       }
     }
   }
 }
 const L expected=C[30][3]*C[27][3]*C[24][3]*C[21][3];
 assert(total==expected);
 cout<<"H355_COUNT "<<n<<" MASS "<<total<<" WORLDS "<<validworlds
     <<" FIRST "<<first<<" SECOND "<<second<<" THIRD_MASK "<<third<<"\n";
 for(int i=0;i<n;i++){
   const auto &r=out[i];assert(r.four_triple==0);
   cout<<"H355_SEAT "<<n<<" "<<i<<" THROUGH3 "<<r.through3
       <<" THROUGH4 "<<r.through4<<" FOUR_UNIQUE "<<r.four_unique
       <<" FOUR_DOUBLE "<<r.four_double
       <<" FOUR_TRIPLE "<<r.four_triple
       <<" BASELINE_THROUGH4 "<<r.baseline_through4
       <<" BASELINE_RANK4TRIPLE "<<r.baseline_rank4triple
       <<" RESCUE "<<r.rescue
       <<" REGRESSION "<<r.regression<<"\n";
 }
}
int main(){
 for(int i=0;i<=30;i++){
   C[i][0]=1;
   for(int j=1;j<=3;j++)
     C[i][j]=(j>i?0:(i==j?1:C[i-1][j-1]+C[i-1][j]));
 }
 for(int n:{4,5,6})run(n);
}
