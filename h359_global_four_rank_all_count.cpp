/* Independent original rank1..4 private-chart optimization; C++17 */
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <tuple>
#include <vector>
using namespace std;
using L=long long;
struct C3 { array<int,6> c{}; };
struct Chart {int r1,r2,r3,r4;L success;};
L choose[31][4];
vector<C3> comps(int n){vector<C3> out;for(int i=0;i<n;i++)for(int j=i;j<n;j++)for(int k=j;k<n;k++){C3 a;a.c[i]++;a.c[j]++;a.c[k]++;out.push_back(a);}return out;}
L rank4count(const array<int,6>&rem,int n,int free_mask,int nominee){
 const int full=21;const bool is_free=(free_mask&(1<<nominee))!=0;const int mnom=is_free?rem[nominee]:0;
 L result=is_free?choose[full][3]-choose[full-mnom][3]:0;
 for(int j=0;j<n;j++)if((free_mask&(1<<j))&&j!=nominee){
   const int m=rem[j];
   result+=choose[m][2]*(full-m-mnom)+choose[m][3];
   if(is_free)result-=mnom*choose[m][2];
 }
 assert(result>=0&&result<=choose[21][3]);return result;
}
void solve(int n){
 const auto comps3=comps(n);array<int,6> cap{};for(int i=0;i<n;i++)cap[i]=n==4?(i<2?8:7):30/n;
 vector<Chart> result;L total0=0;
 for(int r1=0;r1<(n==4?n:1);r1++)for(int r2=0;r2<n;r2++)for(int r3=1;r3<(1<<n);r3++){
   if(__builtin_popcount((unsigned)r3)>2)continue;
   array<L,6> gains{};L mass3=0;
   for(const auto &a:comps3){
    array<int,6> r=cap;L wa=1;bool ok=true;
    for(int i=0;i<n;i++){if(a.c[i]>r[i]){ok=false;break;}wa*=choose[r[i]][a.c[i]];r[i]-=a.c[i];}
    if(!ok)continue;
    for(const auto &b:comps3){
     array<int,6> rb=r;L wb=wa;ok=true;
     for(int i=0;i<n;i++){if(b.c[i]>rb[i]){ok=false;break;}wb*=choose[rb[i]][b.c[i]];rb[i]-=b.c[i];}
     if(!ok)continue;
     for(const auto &c:comps3){
      array<int,6> rc=rb;L wc=wb;ok=true;
      for(int i=0;i<n;i++){if(c.c[i]>rc[i]){ok=false;break;}wc*=choose[rc[i]][c.c[i]];rc[i]-=c.c[i];}
      if(!ok)continue;
      int count[4]{},free_mask=0;
      for(int i=0;i<n;i++){
       if(a.c[i]>=2||(a.c[i]&&i==r1))count[1]++;
       else if(b.c[i]>=2||(b.c[i]&&i==r2))count[2]++;
       else if(c.c[i]>=2||(c.c[i]&&(r3&(1<<i))))count[3]++;
       else free_mask|=(1<<i);
      }
      if(count[1]!=1||count[2]!=1||count[3]!=1)continue;
      mass3+=wc*choose[21][3];
      for(int j=0;j<n;j++)gains[j]+=wc*rank4count(rc,n,free_mask,j);
     }
    }
   }
   for(int r4=0;r4<n;r4++)result.push_back({r1,r2,r3,r4,gains[r4]});
   total0+=mass3;
 }
 sort(result.begin(),result.end(),[](const Chart&a,const Chart&b){if(a.success!=b.success)return a.success>b.success;return tie(a.r1,a.r2,a.r3,a.r4)<tie(b.r1,b.r2,b.r3,b.r4);});
 const L D=choose[30][3]*choose[27][3]*choose[24][3]*choose[21][3];
 const L best=result[0].success;int tied=0;for(auto &r:result)if(r.success==best)tied++;
 cout<<"H359_COUNT "<<n<<" CHARTS "<<result.size()<<" DENOM "<<D<<" MAX "<<best<<" PERCENT "<<fixed<<setprecision(8)<<100.0*best/D<<" TIES "<<tied<<"\n";
 for(int i=0;i<min(12,(int)result.size());i++){auto r=result[i];cout<<"H359_TOP "<<n<<" "<<i+1<<" ROLE "<<r.r1<<" "<<r.r2<<" "<<r.r3<<" "<<r.r4<<" MASS "<<r.success<<"\n";}
 const int p1=n==4?2:0,p2=n==4?0:1,pm=n==4?6:12,p4=n==4?3:4;
 for(auto &r:result)if(r.r1==p1&&r.r2==p2&&r.r3==pm&&r.r4==p4)cout<<"H359_H355_FIXED "<<n<<" "<<r.success<<"\n";
}
int main(){for(int i=0;i<=30;i++){choose[i][0]=1;for(int j=1;j<=3;j++)choose[i][j]=j>i?0:i==j?1:choose[i-1][j-1]+choose[i-1][j];}for(int n:{4,5,6})solve(n);}
