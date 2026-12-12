// Independent PHYSICAL 30-card enumeration, not weighted multiset code.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
using namespace std;
int main() {
  array<int64_t,10> present{},gross{},invisible{},visible{};
  int64_t hands=0;
  for(int a=0;a<25;++a) for(int b=a+1;b<26;++b)
  for(int c=b+1;c<27;++c) for(int d=c+1;d<28;++d)
  for(int e=d+1;e<29;++e) for(int f=e+1;f<30;++f) {
    int idx[]={a,b,c,d,e,f};
    int count[10]={};
    for(int x:idx)++count[x/3];
    bool usableRank[10]={};
    bool any=false;
    for(int i=0;i<10;++i)if(count[i])
    for(int j=i+1;j<10;++j)if(count[j]) {
      bool good=true;
      for(int t=0;t<8;++t) {
        int sum=0;
        for(int r=t;r<t+3;++r)sum+=count[r]-(r==i)-(r==j);
        if(sum>3){good=false;break;}
      }
      if(good){any=true;usableRank[i]=usableRank[j]=true;}
    }
    ++hands;
    for(int r=0;r<10;++r)if(count[r]) {
      ++present[r];
      if(!any)++gross[r];
      else if(!usableRank[r])++invisible[r];
      else ++visible[r];
    }
  }
  assert(hands==593775);
  int64_t expectedInvisible[]={2520,2160,1800,1800,1800,1800,1800,1800,2160,2520};
  int64_t expectedGross[]={83,165,247,247,247,247,247,247,165,83};
  for(int r=0;r<10;++r) {
    assert(present[r]==297765);
    assert(invisible[r]==expectedInvisible[r]);
    assert(gross[r]==expectedGross[r]);
    assert(invisible[r]+gross[r]+visible[r]==present[r]);
    cout<<(r+1)<<" "<<present[r]<<" "<<invisible[r]<<" "<<gross[r]<<"\n";
  }
  cout<<"PHYSICAL_CENSUS_PASS "<<hands<<"\n";
}
