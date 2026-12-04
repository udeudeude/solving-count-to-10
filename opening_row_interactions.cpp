// Exhaustive 2x2x2 factorial analysis of the FIRST THREE public ownership rows.
// STANDARD six-player, exactly one card per player each turn. The last two
// rows stay frozen. The driver observes cards for dealing/scoring only; each
// seat chooses using its own remaining counts, public discards, public target,
// public round, and the pre-agreed table. No after-deal communication.
// Compile: c++ -O3 -std=c++17 opening_row_interactions.cpp -o opening_rows
// Input:   python codebook_deals.py 6 SEED COUNT deals.bin
// Run:     ./opening_rows deals.bin
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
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

bool play(const Deal &deal,int mask) {
 int hands[6][11]={},discarded[11]={},target=1;
 for(int i=0;i<30;i++){
   if(deal[i]<1||deal[i]>10) abort();
   hands[i%6][deal[i]]++;
 }
 for(int round=0;round<5 && target<=10;round++){
   int freq[11]={};int selected[6]={};
   const int* owners=(round<3 && ((mask>>round)&1))
       ? REBALANCED[round] : ORIGINAL[round];
   for(int p=0;p<6;p++){
     int chosen=0;
     // A privately certified numeric monopoly outranks public ownership.
     for(int v=target;v<=10 && v<target+3;v++)
       if(hands[p][v] && hands[p][v]+discarded[v]==3) {chosen=v;break;}
     if(!chosen)for(int v=target;v<=10;v++)
       if(hands[p][v] && owners[v-1]==p) {chosen=v;break;}
     if(!chosen)for(int v=1;v<target;v++)
       if(hands[p][v] && owners[v-1]==p) {chosen=v;break;}
     if(!chosen)for(int v=1;v<target;v++)
       if(hands[p][v]) {chosen=v;break;}
     if(!chosen)for(int v=target;v<=10;v++)
       if(hands[p][v]) {chosen=v;break;}
     if(!chosen) abort();
     selected[p]=chosen;freq[chosen]++;
   }
   for(int p=0;p<6;p++){
     hands[p][selected[p]]--;discarded[selected[p]]++;
   }
   while(target<=10 && freq[target]==1) target++;
 }
 return target>10;
}

int main(int argc,char**argv){
 if(argc!=2){cerr<<"Usage: opening_rows dealfile.bin\n";return 2;}
 ifstream f(argv[1],ios::binary);if(!f){cerr<<"Failed to open deals\n";return 2;}
 uint64_t n=0,wins[8]={},rescue0[8]={},regress0[8]={},
          rescue7[8]={},regress7[8]={};
 long long sum_nonadd=0,sum2_nonadd=0,sum_triple=0,sum2_triple=0;
 Deal deal{};
 while(f.read((char*)deal.data(),30)){
   bool w[8];for(int mask=0;mask<8;mask++)w[mask]=play(deal,mask);
   for(int mask=0;mask<8;mask++){
     wins[mask]+=w[mask];
     rescue0[mask]+=(w[mask]&&!w[0]);regress0[mask]+=(!w[mask]&&w[0]);
     rescue7[mask]+=(w[mask]&&!w[7]);regress7[mask]+=(!w[mask]&&w[7]);
   }
   int nonadd=int(w[7])-int(w[4])-int(w[2])-int(w[1])+2*int(w[0]);
   int triple=int(w[7])-int(w[6])-int(w[5])-int(w[3])
              +int(w[4])+int(w[2])+int(w[1])-int(w[0]);
   sum_nonadd+=nonadd;sum2_nonadd+=nonadd*nonadd;
   sum_triple+=triple;sum2_triple+=triple*triple;
   n++;
 }
 if(n<2){cerr<<"Need at least 2 full deals\n";return 2;}
 if(f.gcount()!=0){cerr<<"Trailing partial deal\n";return 2;}
 printf("FACTORIAL_SAMPLE %llu\n",(unsigned long long)n);
 for(int mask=0;mask<8;mask++){
   double d=(double(rescue0[mask])-double(regress0[mask]))/n;
   double var=((double(rescue0[mask]+regress0[mask])/n)-d*d)*n/(n-1);
   printf("MASK %d wins %llu base_rescue %llu base_regression %llu "
          "gain_pp %.6f half_pp %.6f full_rescue %llu full_regression %llu\n",
     mask,(unsigned long long)wins[mask],(unsigned long long)rescue0[mask],
     (unsigned long long)regress0[mask],100*d,
     196*sqrt(max(0.0,var/n)),(unsigned long long)rescue7[mask],
     (unsigned long long)regress7[mask]);
 }
 long long triple=(long long)wins[7]-wins[6]-wins[5]-wins[3]
                +wins[4]+wins[2]+wins[1]-wins[0];
 long long nonadd=(long long)wins[7]-wins[4]-wins[2]-wins[1]+2*wins[0];
 double triple_var=(sum2_triple-double(sum_triple)*sum_triple/n)/(n-1);
 double nonadd_var=(sum2_nonadd-double(sum_nonadd)*sum_nonadd/n)/(n-1);
 printf("CONTRAST triple_pp %.6f triple_half_pp %.6f "
        "nonadditive_total_pp %.6f nonadd_half_pp %.6f\n",
   100.0*triple/n,196*sqrt(triple_var/n),
   100.0*nonadd/n,196*sqrt(nonadd_var/n));
 for(int r=0;r<3;r++){
   int a=1<<r,others=7^a,lo=others&-others,hi=others^lo;
   double shapley=(
        ((long long)wins[a]-(long long)wins[0])/3.0
      + ((long long)wins[a|lo]-(long long)wins[lo])/6.0
      + ((long long)wins[a|hi]-(long long)wins[hi])/6.0
      + ((long long)wins[7]-(long long)wins[others])/3.0)*100/n;
   printf("SHAPLEY round %d contribution_pp %.6f "
          "conditional_full_gain_pp %.6f\n",
     r+1,shapley,100.0*((long long)wins[7]-(long long)wins[others])/n);
 }
}
