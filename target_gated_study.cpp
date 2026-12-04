// Public-target conditional switching between two PRE-AGREED ownership books.
// Development search froze the candidate BEFORE inspecting 998/999 holdouts.
// All six seats see only their own hand and public history/target.
// Also reproduce the original 20k-seed training-only threshold sweep.
// Run: target_gated_study search training.bin development.bin
// Run: target_gated_study confirm holdout.bin FIRST_SEED
// Python codebook_deals.py generates binary files with the exact canonical deals.
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Deal=array<uint8_t,30>;
constexpr int ORIGINAL[5][10] = {
 {0,1,2,5,4,4,5,5,2,3},
 {1,2,3,4,5,2,1,5,3,4},
 {3,4,5,5,0,1,2,3,4,5},
 {0,2,3,2,1,3,3,4,5,2},
 {5,4,1,2,1,3,1,2,5,2}
};
constexpr int REBALANCED[5][10] = {
 {0,4,2,5,1,5,5,5,2,3},
 {0,2,5,1,3,2,1,5,3,4},
 {5,1,1,4,2,1,0,3,4,5},
 {0,2,3,2,1,3,3,4,5,2},
 {5,4,1,2,1,3,1,2,5,2}
};
struct Spec {int first,t2,t3,dir2,dir3;};
// dir=0 means switch when public target>=threshold; dir=1: target<=threshold.
// When playing round 0 no public target information exists yet.
bool play(const Deal& deal,Spec s){
 int hand[6][11]={},disc[11]={},target=1;
 for(int i=0;i<30;i++){
   if(deal[i]<1||deal[i]>10) abort();
   hand[i%6][deal[i]]++;
 }
 for(int round=0;round<5 && target<=10;round++){
   int choice[6]={},freq[11]={};
   bool change=(round==0?s.first:
      round==1?(s.dir2?target<=s.t2:target>=s.t2):
      round==2?(s.dir3?target<=s.t3:target>=s.t3):false);
   const int* own=change?REBALANCED[round]:ORIGINAL[round];
   for(int p=0;p<6;p++){
     int v=0;
     for(int x=target;x<=10 && x<target+3;x++)
       if(hand[p][x] && hand[p][x]+disc[x]==3){v=x;break;}
     if(!v)for(int x=target;x<=10;x++)
       if(hand[p][x] && own[x-1]==p){v=x;break;}
     if(!v)for(int x=1;x<target;x++)
       if(hand[p][x] && own[x-1]==p){v=x;break;}
     if(!v)for(int x=1;x<target;x++)
       if(hand[p][x]){v=x;break;}
     if(!v)for(int x=target;x<=10;x++)
       if(hand[p][x]){v=x;break;}
     if(!v)abort();
     choice[p]=v;freq[v]++;
   }
   for(int p=0;p<6;p++){hand[p][choice[p]]--;disc[choice[p]]++;}
   while(target<=10 && freq[target]==1)target++;
 }
 return target>10;
}
vector<Deal> load(const char* name){
 ifstream f(name,ios::binary);vector<Deal> out;Deal d{};
 while(f.read((char*)d.data(),30))out.push_back(d);
 if(!f.eof()||f.gcount()!=0)abort();
 return out;
}
int score(const vector<Deal>& data,Spec s){
 int total=0;for(const auto& d:data)total+=play(d,s);return total;
}
constexpr Spec BASE{0,11,11,0,0};
constexpr Spec FULL{1,1,1,0,0};
constexpr Spec SECOND{0,1,11,0,0};
constexpr Spec FROZEN{0,0,5,0,1};

int main(int argc,char**argv){
 if(argc!=4){cerr<<"usage: target_gated_study search TRAIN DEV"
                   " | confirm DEALS SEED\n";return 2;}
 if(string(argv[1])=="search"){
   auto train=load(argv[2]),development=load(argv[3]);
   if(train.size()!=20000||development.size()!=20000)abort();
   int best=-1,ties=0;Spec winner{};
   // 1152 (2*2*2*12*12) fixed alternatives, selection based on TRAIN ONLY.
   for(int first=0;first<2;first++)
    for(int d2=0;d2<2;d2++)
     for(int d3=0;d3<2;d3++)
      for(int t2=0;t2<=11;t2++)
       for(int t3=0;t3<=11;t3++){
         Spec s{first,t2,t3,d2,d3};
         int n=score(train,s);
         if(n>best){best=n;winner=s;ties=1;}
         else if(n==best)ties++;
       }
   printf("TRAIN_SELECTED %d/20000 first %d t2 %d t3 %d d2 %d d3 %d tied %d\n",
    best,winner.first,winner.t2,winner.t3,winner.dir2,winner.dir3,ties);
   if(winner.first!=FROZEN.first||winner.t2!=FROZEN.t2||
      winner.t3!=FROZEN.t3||winner.dir2!=FROZEN.dir2||
      winner.dir3!=FROZEN.dir3)abort();
   printf("DEVELOPMENT BookSix %d Rebalanced %d SecondOnly %d TargetGated %d /20000\n",
     score(development,BASE),score(development,FULL),
     score(development,SECOND),score(development,FROZEN));
   return 0;
 }
 if(string(argv[1])!="confirm")return 2;
 auto data=load(argv[2]);long long start=atoll(argv[3]);
 const Spec specs[4]={BASE,FULL,SECOND,FROZEN};
 const char* names[4]={"BookSix","RebalancedSix","SecondOnly","TargetGatedSix"};
 int wins[4]={},rescues[4]={},regressions[4]={};
 long long firstrescue[4],firstregression[4];
 for(int j=0;j<4;j++)firstrescue[j]=firstregression[j]=-1;
 for(size_t i=0;i<data.size();i++){
   bool outcome[4];
   for(int j=0;j<4;j++){outcome[j]=play(data[i],specs[j]);wins[j]+=outcome[j];}
   for(int j=0;j<3;j++){
     if(outcome[3]&&!outcome[j]){
       rescues[j]++;if(firstrescue[j]<0)firstrescue[j]=start+i;
     }
     if(!outcome[3]&&outcome[j]){
       regressions[j]++;if(firstregression[j]<0)firstregression[j]=start+i;
     }
   }
 }
 const double n=data.size();if(n<2)return 2;
 printf("PUBLIC_TARGET_COHORT seed %lld deals %.0f\n",start,n);
 for(int j=0;j<4;j++)
   printf("POLICY %s wins %d win_pp %.6f\n",names[j],wins[j],100*wins[j]/n);
 for(int j=0;j<3;j++){
   double d=(rescues[j]-regressions[j])/n;
   double var=((rescues[j]+regressions[j])/n-d*d)*n/(n-1);
   printf("PAIRED target_vs_%s rescues %d regressions %d gain_pp %.6f "
          "half95_pp %.6f rescue_seed %lld regression_seed %lld\n",
      names[j],rescues[j],regressions[j],100*d,
      196*sqrt(var/n),firstrescue[j],firstregression[j]);
 }
 return 0;
}
