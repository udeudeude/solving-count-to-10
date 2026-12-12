// H578: exhaustive finite certificate for the K5 reciprocal-swap theorem.
// Exact enumeration: 945 parent rank pairings * 6^5 source patterns = 7,348,320.
// One card per player, six rows; this is a full-information oracle, NEVER
// a legal private-hand policy. Compile: g++ -O3 -std=c++17 h578_ten_swap_atlas.cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using Pair = array<int,2>;
constexpr array<Pair,10> E = {Pair{0,1},{0,2},{0,3},{0,4},
                              {1,2},{1,3},{1,4},{2,3},{2,4},{3,4}};
int bits(unsigned x){return __builtin_popcount(x);}

bool row_coloring_exists(const array<uint8_t,10>& lists){
    array<int,10> chosen; chosen.fill(-1);
    array<uint16_t,10> conflict{};
    for(int i=0;i<10;i++)for(int j=0;j<10;j++)
        if(i!=j && (E[i][0]==E[j][0] || E[i][0]==E[j][1]
                  || E[i][1]==E[j][0] || E[i][1]==E[j][1]))
            conflict[i] |= 1u<<j;
    auto search = [&](auto&& self, uint16_t remaining)->bool{
        if(!remaining)return true;
        int next=-1, best=7; uint8_t options=0;
        for(int i=0;i<10;i++)if(remaining&(1u<<i)){
            uint8_t used=0;
            for(int j=0;j<10;j++)
                if((conflict[i]&(1u<<j)) && chosen[j]>=0)
                    used |= 1u<<chosen[j];
            uint8_t available=lists[i] & ~used;
            int n=bits(available);
            if(!n)return false;
            if(n<best){best=n;next=i;options=available;}
        }
        while(options){
            int row=__builtin_ctz(options);options &= options-1;
            chosen[next]=row;
            if(self(self,remaining & ~(1u<<next)))return true;
        }
        chosen[next]=-1;
        return false;
    };
    return search(search,1023);
}
void enumerate_matchings(vector<int> free,vector<Pair>& current,
                          vector<array<Pair,5>>& result){
    if(free.empty()){
        array<Pair,5> pairs{};
        copy(current.begin(),current.end(),pairs.begin());
        result.push_back(pairs);
        return;
    }
    int a=free[0];
    for(size_t j=1;j<free.size();j++){
        vector<int> rest;
        for(size_t k=1;k<free.size();k++)if(k!=j)rest.push_back(free[k]);
        current.push_back({a,free[j]});
        enumerate_matchings(rest,current,result);
        current.pop_back();
    }
}
uint16_t first_six_row_cut(const array<Pair,5>& pairs){
    // Exhaustively find a five-cut chronological separation of every pair.
    for(uint16_t mask=0;mask<512;mask++)if(bits(mask)==5){
        bool okay=true;
        for(auto pair:pairs){
            bool separated=false;
            for(int gap=pair[0];gap<pair[1];gap++)
                if(mask&(1u<<(gap-1)))separated=true;
            if(!separated){okay=false;break;}
        }
        if(okay)return mask;
    }
    return 0;
}
int main(int argc,char** argv){
    long long limit=argc>1?stoll(argv[1]):-1;
    vector<array<Pair,5>> matchings;vector<Pair> current;
    enumerate_matchings({1,2,3,4,5,6,7,8,9,10},current,matchings);
    assert(matchings.size()==945);
    array<int,5> degree{};
    array<array<int,4>,5> incident{};
    for(int e=0;e<10;e++)for(int seat:E[e])
        incident[seat][degree[seat]++]=e;
    for(int d:degree)assert(d==4);
    array<int,6> patterns{};int p=0;
    for(int mask=0;mask<16;mask++)if(bits(mask)==2)patterns[p++]=mask;
    assert(p==6);
    long long checked=0,failed=0;
    for(int m=0;m<945;m++){
        const auto& pairs=matchings[m];
        uint16_t cuts=first_six_row_cut(pairs);
        if(!cuts){cerr<<"No chronological cut for matching "<<m<<"\n";return 2;}
        array<int,11> time{};
        for(int r=1;r<=10;r++)
            time[r]=bits(cuts&((1u<<(r-1))-1));
        array<array<array<uint8_t,4>,6>,5> forbidden{};
        for(int seat=0;seat<5;seat++)
            for(int choice=0;choice<6;choice++)
                for(int k=0;k<4;k++){
                    bool sends_lower=(patterns[choice]>>k)&1;
                    forbidden[seat][choice][k]=
                        time[pairs[seat][sends_lower?1:0]];
                }
        // Automorphism group of K5 is all S5, so one assignment of each
        // rank pair to an indexed seat represents every labeled placement.
        for(int index=0;index<7776;index++){
            int q=index;array<uint8_t,10> lists{};lists.fill(63);
            for(int seat=0;seat<5;seat++){
                int choice=q%6;q/=6;
                for(int k=0;k<4;k++){
                    int edge=incident[seat][k];
                    lists[edge] &=
                        (uint8_t)~(1u<<forbidden[seat][choice][k]);
                }
            }
            for(auto list:lists)assert(bits(list)>=4);
            ++checked;
            if(!row_coloring_exists(lists)){
                ++failed;
                cerr<<"COUNTEREXAMPLE matching="<<m
                    <<" source_patterns="<<index<<" cuts="<<cuts<<"\n";
                return 1;
            }
            if(limit>0 && checked>=limit){
                cout<<"H578_PARTIAL "<<checked<<" pass\n";
                return 0;
            }
        }
    }
    assert(checked==945LL*7776);
    cout<<"H578_COMPLETE exact_cases="<<checked
        <<" impossible_colorings="<<failed<<" matching_classes=945\n";
}
