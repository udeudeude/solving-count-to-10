// H543: exact original-deck FOUR/FIVE/SIX first-round fourth-rank role overlay.
// Fixed first-three-rank safe masks; only rank-four seats vary (all 2^n charts).
// Enumerates every physical hypergeometric seat allocation, NOT whole-game wins.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;
using U=unsigned __int128;
using A=array<int,6>;
static U C[31][31];
string num(U v){if(!v)return "0";string s;while(v){s+=char('0'+v%10);v/=10;}reverse(s.begin(),s.end());return s;}
void init(){for(int i=0;i<=30;i++){C[i][0]=C[i][i]=1;for(int j=1;j<i;j++)C[i][j]=C[i-1][j-1]+C[i-1][j];}}
int selected(const int *drawn,int filler,int mask){
 for(int r=0;r<4;r++)if((mask&(1<<r))&&drawn[r])return r+1;
 if(filler)return 0;
 for(int r=0;r<4;r++)if(drawn[r])return r+1;
 assert(false);return -1;
}
U exact(int n,const A&sz,const A&role,int capped){
 // capped 0: four distinct rank singleton successes; 1..4: triple occurrence.
 const int B=(capped==0?16:4);
 vector<U> dp(256*B),next(256*B);dp[255*B]=1;
 int total=30;
 for(int seat=0;seat<n;seat++){
  fill(next.begin(),next.end(),0);int h=sz[seat];
  for(int rem=0;rem<256;rem++){
   int b[4],low=0;
   for(int r=0;r<4;r++){b[r]=(rem>>(2*r))&3;low+=b[r];}
   int high=total-low;
   if(high<0||high>18)continue;
   bool live=false;for(int s=0;s<B;s++)if(dp[rem*B+s]){live=true;break;}
   if(!live)continue;
   for(int a=0;a<=min(b[0],h);a++)for(int b1=0;b1<=min(b[1],h-a);b1++)
    for(int c=0;c<=min(b[2],h-a-b1);c++)for(int d=0;d<=min(b[3],h-a-b1-c);d++){
     int v[4]={a,b1,c,d};int f=h-a-b1-c-d;
     if(f>high)continue;
     U w=C[b[0]][a]*C[b[1]][b1]*C[b[2]][c]*C[b[3]][d]*C[high][f];
     int played=selected(v,f,role[seat]);
     int newrem=rem-a-4*b1-16*c-64*d;
     if(capped==0){
       if(played==0){for(int s=0;s<16;s++)next[newrem*16+s]+=dp[rem*16+s]*w;}
       else {int bit=1<<(played-1);for(int s=0;s<16;s++)if(!(s&bit))next[newrem*16+(s|bit)]+=dp[rem*16+s]*w;}
     }else{
       int inc=int(played==capped);
       for(int s=0;s<4;s++)next[newrem*4+min(3,s+inc)]+=dp[rem*4+s]*w;
     }
    }
  }
  total-=h;dp.swap(next);
 }
 assert(total==0);
 return dp[capped?3:15];
}
int main(){
 init();
 for(int n=4;n<=6;n++){
  A sz={},roles={};
  for(int s=0;s<n;s++)sz[s]=(n==4?(s<2?8:7):30/n);
  if(n==4)roles={1,6,0,6};
  if(n==5)roles={1,1,2,4,6};
  if(n==6)roles={1,1,2,2,4,4};
  U denom=1;int rem=30;for(int s=0;s<n;s++){denom*=C[rem][sz[s]];rem-=sz[s];}
  U best=0,best_safe=0,base=0;int bestmask=-1,safemask=-1;
  for(int mask=0;mask<(1<<n);mask++){
   A full=roles;
   for(int s=0;s<n;s++)if(mask&(1<<s))full[s]|=8;
   U win=exact(n,sz,full,0);
   U death=0;for(int r=1;r<=4;r++)death+=exact(n,sz,full,r);
   if(mask==0)base=win;
   if(win>best){best=win;bestmask=mask;}
   if(!death && win>best_safe){best_safe=win;safemask=mask;}
   cout<<"H543_CHART count="<<n<<" mask="<<mask<<" success="<<num(win)
       <<" denom="<<num(denom)<<" extinctions="<<num(death)<<"\n";
  }
  cout<<fixed<<setprecision(9);
  cout<<"H543_BEST count="<<n<<" charts="<<(1<<n)<<" baseline="<<num(base)
      <<"/"<<num(denom)<<" best="<<num(best)<<"/"<<num(denom)
      <<" best_mask="<<bestmask<<" safe="<<num(best_safe)<<"/"<<num(denom)
      <<" safe_mask="<<safemask<<" best_rate="<<(double)((long double)best/(long double)denom)
      <<" safe_rate="<<(double)((long double)best_safe/(long double)denom)<<"\n";
 }
}
