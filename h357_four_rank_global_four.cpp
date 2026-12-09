/* H357: independent exact global search across 640 original physical FOUR
 * first-rank 1..4 nominee charts. Prescribed rank1/2 singleton nominees,
 * rank3 one or two nominees, rank4 one nominee, private >=2 certificates.
 * Count through fourth rank on the FIRST simultaneous four-seat reveal only.
 * Exact hypergeometric summation over rank4 among the 21 unused low-rank slots.
 */
#include <algorithm>
#include <array>
#include <cassert>
#include <iomanip>
#include <iostream>
#include <tuple>
#include <vector>
using namespace std;
using L=long long;
struct World {array<int,4> a{};};
struct Chart {int one,two,thirdmask,four;L all3,all4;};
L choose[31][4];
vector<World> comps(){
 vector<World> out;
 for(int i=0;i<4;i++)for(int j=i;j<4;j++)for(int k=j;k<4;k++){
  World w;w.a[i]++;w.a[j]++;w.a[k]++;out.push_back(w);
 }
 return out;
}
int main(){
 for(int i=0;i<=30;i++){
   choose[i][0]=1;
   for(int j=1;j<=3;j++)
     choose[i][j]=j>i?0:(j==i?1:choose[i-1][j-1]+choose[i-1][j]);
 }
 const auto cs=comps();
 vector<Chart> results;
 const array<int,4> cap{8,8,7,7};
 for(int p1=0;p1<4;p1++)for(int p2=0;p2<4;p2++)
 for(int mask=1;mask<16;mask++){
  if(__builtin_popcount((unsigned)mask)>2)continue;
  L counts[4]{},through3=0;
  for(const auto& aa:cs){
   array<int,4> ra=cap;L wa=1;bool ok=true;
   for(int i=0;i<4;i++){if(aa.a[i]>ra[i]){ok=false;break;}
     wa*=choose[ra[i]][aa.a[i]];ra[i]-=aa.a[i];}
   if(!ok)continue;
   for(const auto& bb:cs){
    array<int,4> rb=ra;L wb=wa;ok=true;
    for(int i=0;i<4;i++){if(bb.a[i]>rb[i]){ok=false;break;}
      wb*=choose[rb[i]][bb.a[i]];rb[i]-=bb.a[i];}
    if(!ok)continue;
    for(const auto& cc:cs){
     array<int,4> rc=rb;L wc=wb;ok=true;
     for(int i=0;i<4;i++){if(cc.a[i]>rc[i]){ok=false;break;}
       wc*=choose[rc[i]][cc.a[i]];rc[i]-=cc.a[i];}
     if(!ok)continue;
     int free=-1;int cnt[4]{};
     for(int i=0;i<4;i++){
      if(aa.a[i]>=2||(aa.a[i]&&i==p1))cnt[1]++;
      else if(bb.a[i]>=2||(bb.a[i]&&i==p2))cnt[2]++;
      else if(cc.a[i]>=2||(cc.a[i]&&(mask&(1<<i))))cnt[3]++;
      else free=i;
     }
     if(cnt[1]!=1||cnt[2]!=1||cnt[3]!=1)continue;
     assert(free>=0);
     const int m=rc[free];
     const L any=choose[21][3]-choose[21-m][3];
     const L pair=choose[m][2]*(21-m)+choose[m][3];
     through3+=wc*choose[21][3];
     for(int owner=0;owner<4;owner++)
       counts[owner]+=wc*(owner==free?any:pair);
    }
   }
  }
  for(int p4=0;p4<4;p4++)
    results.push_back({p1,p2,mask,p4,through3,counts[p4]});
 }
 assert(results.size()==640);
 sort(results.begin(),results.end(),[](const Chart&a,const Chart&b){
   if(a.all4!=b.all4)return a.all4>b.all4;
   return tie(a.one,a.two,a.thirdmask,a.four)<
          tie(b.one,b.two,b.thirdmask,b.four);
 });
 const L D=choose[30][3]*choose[27][3]*choose[24][3]*choose[21][3];
 cout<<"H357_EXACT_D "<<D<<" CHARTS "<<results.size()<<"\n";
 int tied=0;
 for(const auto &r:results)if(r.all4==results[0].all4)tied++;
 cout<<"H357_BEST_SCORE "<<results[0].all4<<" TIED "<<tied<<"\n";
 for(int i=0;i<12;i++){
  const auto &r=results[i];
  cout<<"H357_TOP "<<i+1<<" NOMINEES "<<r.one<<" "<<r.two<<" "
      <<r.thirdmask<<" "<<r.four<<" ALL3 "<<r.all3
      <<" ALL4 "<<r.all4<<" P4 "<<fixed<<setprecision(5)
      <<100.0*r.all4/D<<"\n";
 }
 for(const auto &r:results)if(r.one==2&&r.two==0&&
                                 r.thirdmask==6&&r.four==3)
  cout<<"H357_H353_BASE "<<r.all3<<" "<<r.all4<<"\n";
}
