// Independent optimized full one-card engine for 4-player plurality experiment.
// For each deal, the select() method reads ONLY hand[seat], public used[],
// public absence deductions, target, seat and clock time. Other hands are
// accessed by the DEALER ONLY to administer simultaneous reveals.
// Input is 30 unsigned bytes per deal: a physical deck in Python shuffle order,
// cyclically dealt to four seats. Generate via plurality_deals.py.
// Compile: g++ -O3 -std=c++17 plurality_rescue_screen.cpp -o plurality_screen
// Run: ./plurality_screen deals.bin
#include <array>
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
struct Config {int plural, pub, minround, gap, prec, future, reroute; string name;};
struct Result {int win=0, rescue=0, loss=0, first_loss=-1;};
struct Game {
 int hand[4][11]{}, absent[4][11]{}, used[11]{}, target=1;
 explicit Game(const array<unsigned char,30>& cards) {
   for(int i=0;i<30;i++) hand[i%4][cards[i]]++;
 }
 int owner(int v,int t,int round,int reroute) const {
   int nominal=(v-1-round)%4;
   if(nominal<0) nominal+=4;
   if(reroute==0 || (reroute==1 && v!=t)) return nominal;
   for(int k=0;k<4;k++) {
     int player=(nominal+k)%4;
     if(!absent[player][v]) return player;
   }
   return nominal;
 }
 int select(int p,int round,const Config& cfg) const {
   int certificate=11;
   for(int v=target;v<=10 && v<target+cfg.future;v++)
     if(hand[p][v] && used[v]+hand[p][v]==3)
       certificate=min(certificate,v);
   if(certificate<=10) return certificate;
   int chosen=0,category=99;
   for(int v=1;v<=10;v++){
     if(!hand[p][v]) continue;
     bool owns=owner(v,target,round,cfg.reroute)==p;
     int tier=v>=target ? (owns?0:3) : (owns?1:2);
     if(v==target && !owns && round>=cfg.minround &&
        ((cfg.plural>0 && hand[p][v]>=cfg.plural) ||
         (cfg.pub>0 && used[v]>=cfg.pub) ||
         (cfg.gap>0 && target>=cfg.gap))){
       if(cfg.prec==0) tier=-1;
       if(cfg.prec==1) tier=1;
     }
     if(tier<category || (tier==category && v<chosen)){
       category=tier;chosen=v;
     }
   }
   if(!chosen) throw runtime_error("selected no card");
   return chosen;
 }
 bool play(const Config& cfg) {
   for(int round=0;round<8 && target<=10;round++){
     int chosen[4]{}, count[11]{};
     for(int p=0;p<4;p++){
       int size=0;for(int v=1;v<=10;v++) size+=hand[p][v];
       if(size){chosen[p]=select(p,round,cfg);count[chosen[p]]++;}
     }
     int new_absent[4][11]{};
     // Compute all public deductions BEFORE applying any simultaneous play.
     for(int p=0;p<4;p++) if(chosen[p] && chosen[p]<target)
       for(int v=target;v<=10;v++)
         if(owner(v,target,round,cfg.reroute)==p) new_absent[p][v]=1;
     for(int p=0;p<4;p++) if(chosen[p]){
       hand[p][chosen[p]]--;used[chosen[p]]++;
     }
     for(int p=0;p<4;p++) for(int v=1;v<=10;v++)
       if(new_absent[p][v]) absent[p][v]=1;
     while(target<=10 && count[target]==1) target++;
   }
   return target>10;
 }
};
int main(int argc,char** argv){
 if(argc!=2){cerr<<"Usage: plurality_screen deals.bin\n";return 2;}
 ifstream input(argv[1],ios::binary);
 if(!input){cerr<<"Cannot read deals file\n";return 2;}
 vector<Config> configs;
 configs.push_back({0,0,0,0,0,1,2,"base"});
 for(int plural:{0,2}) for(int pub:{0,1,2})
   for(int round:{0,2,4,6}) for(int precedence:{0,1}){
     if(!plural && !pub)continue;
     configs.push_back({plural,pub,round,0,precedence,1,2,
       "p"+to_string(plural)+"_c"+to_string(pub)+"_r"+
       to_string(round)+"_q"+to_string(precedence)});
   }
 for(int gap:{3,5,7}) for(int precedence:{0,1})
   configs.push_back({0,0,0,gap,precedence,1,2,
                      "gap"+to_string(gap)+"_q"+to_string(precedence)});
 int n=0;vector<Result> output(configs.size());array<unsigned char,30> deck{};
 while(input.read(reinterpret_cast<char*>(deck.data()),deck.size())){
   bool base=Game(deck).play(configs[0]);output[0].win+=base;
   for(size_t i=1;i<configs.size();i++){
     bool win=Game(deck).play(configs[i]);Result &r=output[i];
     r.win+=win;r.rescue+=win&&!base;r.loss+=base&&!win;
     if(base&&!win && r.first_loss<0)r.first_loss=n;
   }
   n++;
 }
 cout<<"N "<<n<<" BASE "<<output[0].win<<"\n";
 for(size_t i=1;i<configs.size();i++){
   const auto& r=output[i];
   double d=(r.rescue-r.loss)/(double)n;
   double p=(r.rescue+r.loss)/(double)n;
   double half=100*1.96*sqrt((p-d*d)/(n-1));
   cout<<configs[i].name<<" "<<r.win<<" "<<r.rescue<<" "<<r.loss
       <<" "<<100*d<<" "<<half<<" "<<r.first_loss<<"\n";
 }
}
