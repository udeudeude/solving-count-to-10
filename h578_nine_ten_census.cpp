// H578 exact nine/ten-swap inverse census (FIVE one-card STANDARD).
// Enumerates each orientation from the canonical pure-monopoly parent,
// then counts all inverse pure-monopoly parents by directed-arc exact cover.
// Each 9-edge graph is K5 minus one edge; K5 is the complete 10-edge graph.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
using namespace std;
using Edge=array<int,2>;
using Matrix=array<array<uint8_t,5>,10>;
constexpr array<Edge,10> FULL={Edge{0,1},{0,2},{0,3},{0,4},
                              {1,2},{1,3},{1,4},{2,3},{2,4},{3,4}};
int bits(unsigned x){return __builtin_popcount(x);}
int directed(int s,int t){return s*4+t-(t>s);}
int inverse_count(const Matrix& hand, int missing){
    uint32_t expected=(1u<<20)-1;
    if(missing>=0){
        int u=FULL[missing][0],v=FULL[missing][1];
        expected &= ~(1u<<directed(u,v));
        expected &= ~(1u<<directed(v,u));
    }
    array<array<uint32_t,3>,10> choices{};
    array<int,10> n{};
    for(int r=0;r<10;r++){
        int major=-1, total=0;
        for(int s=0;s<5;s++){
            total+=hand[r][s];
            if(hand[r][s]==2){assert(major<0);major=s;}
        }
        assert(total==3);
        for(int s=0;s<5;s++)if(hand[r][s] && (major<0||major==s)){
            uint32_t arcs=0;
            for(int t=0;t<5;t++)if(t!=s && hand[r][t])
                arcs |= 1u<<directed(s,t);
            assert(bits(arcs)==(major<0?2:1));
            choices[r][n[r]++]=arcs;
        }
        assert(n[r]==(major<0?3:1));
    }
    int result=0;
    auto dfs=[&](auto&& self,int r,uint32_t used)->void{
        if(r==10){if(used==expected)++result;return;}
        for(int k=0;k<n[r];k++){
            uint32_t arcs=choices[r][k];
            if(!(arcs&used) && !(arcs&~expected))
                self(self,r+1,used|arcs);
        }
    };
    dfs(dfs,0,0);
    return result;
}
int main(){
    for(int size=10;size>=9;size--){
        map<int,int> histogram;
        set<Matrix> distinct;
        const int start=size==10?-1:0, stop=size==10?0:10;
        for(int missing=start;missing<stop;missing++){
            array<Edge,10> graph{};int count=0;
            for(int e=0;e<10;e++)if(e!=missing)graph[count++]=FULL[e];
            assert(count==size);
            array<int,5> degree{};
            array<array<int,4>,5> incident{};
            for(int e=0;e<count;e++)for(int seat:graph[e])
                incident[seat][degree[seat]++]=e;
            array<array<int,6>,5> patterns{};
            for(int seat=0;seat<5;seat++){
                int n=0;
                for(int mask=0;mask<(1<<degree[seat]);mask++)
                    if(bits(mask)==2 || (degree[seat]==3 && bits(mask)==1))
                        patterns[seat][n++]=mask;
                assert(n==6);
            }
            for(int selection=0;selection<7776;selection++){
                int q=selection;Matrix result{};
                for(int seat=0;seat<5;seat++){
                    int mask=patterns[seat][q%6];q/=6;
                    result[2*seat][seat]=3;
                    result[2*seat+1][seat]=3;
                    for(int k=0;k<degree[seat];k++){
                        int edge=incident[seat][k];
                        int to=graph[edge][0]+graph[edge][1]-seat;
                        int rank=2*seat+((mask>>k)&1);
                        result[rank][seat]--;
                        result[rank][to]++;
                    }
                }
                assert(q==0);
                int origins=inverse_count(result,missing);
                if(origins<1){
                    cerr<<"Missing inverse parent "<<missing<<" "<<selection<<"\n";
                    return 1;
                }
                histogram[origins]++;
                distinct.insert(result);
            }
        }
        long long expected=7776LL*(size==10?1:10);
        assert((long long)distinct.size()==expected);
        cout<<"H578_INVERSE_CENSUS swaps="<<size
            <<" descriptions="<<expected
            <<" distinct_per_parent="<<distinct.size()<<"\n";
        for(auto [parents,number]:histogram)
            cout<<"inverse_parents="<<parents
                <<" descriptions="<<number<<"\n";
    }
}
