/* H583 experimental (NOT proof): deterministic owner-swap annealer, 5 x 6.
 * Example: g++ -std=c++17 -O3 h583_hall_annealer.cpp -o h583_anneal
 *          ./h583_anneal 1 40000
 * Expected: COUNTEREXAMPLE_FOUND with full rank coverage, min 3 local menus.
 * The actual mathematical witness is independently frozen and proved in
 * h583_rainbow_hall.py and H583_RANK_COVERED_FIVE_HALL_OBSTRUCTION.md.
 */
#include <array>
#include <vector>
#include <algorithm>
#include <cmath>
#include <random>
#include <iostream>
#include <unordered_map>
#include <cstdlib>
using namespace std;
struct Menu {
    unsigned short cover=0;
    unsigned char len=0;
    unsigned short edges[15]={};
};
unordered_map<int,Menu> catalog;
Menu describe(int code) {
    int c[11]={};
    for(int r=1;r<=10;r++)c[r]=(code>>(2*(r-1)))&3;
    Menu out;
    for(int a=1;a<=10;a++)if(c[a])for(int b=a+1;b<=10;b++)if(c[b]) {
        bool allowed=true;
        for(int t=1;t<=8;t++) {
            int residual=c[t]+c[t+1]+c[t+2]
                        -(a>=t && a<=t+2)-(b>=t && b<=t+2);
            if(residual>3) {allowed=false;break;}
        }
        if(allowed) {
            int bits=(1<<(a-1))|(1<<(b-1));
            out.edges[out.len++]=bits;
            out.cover|=bits;
        }
    }
    return out;
}
int signature(const array<int,6>& hand) {
    int code=0;
    for(int rank:hand)code+=(1<<(2*(rank-1)));
    return code;
}
struct Score {
    double value;
    int matches,minimum,covered;
    array<int,5> sizes;
};
Score evaluate(const array<array<int,6>,5>& hands) {
    Menu menus[5];
    int cover=0,minimum=15,sum=0;
    array<int,5> sizes;
    for(int s=0;s<5;s++) {
        menus[s]=catalog.at(signature(hands[s]));
        cover|=menus[s].cover;
        minimum=min(minimum,(int)menus[s].len);
        sum+=menus[s].len;
        sizes[s]=menus[s].len;
    }
    int dp[1024]={1};
    if(minimum>0)for(auto &m:menus) {
        int next[1024]={};
        for(int used=0;used<1024;used++)if(dp[used])
            for(int j=0;j<m.len;j++)if(!(used&m.edges[j]))
                next[used|m.edges[j]]+=dp[used];
        copy(begin(next),end(next),begin(dp));
    }
    int matches=dp[1023];
    int covered=__builtin_popcount((unsigned)cover);
    double merit=-45*(10-covered)-32*max(0,2-minimum)
                 -6.5*log(1.0+matches)-0.35*sum;
    return {merit,matches,minimum,covered,sizes};
}
void print(const array<array<int,6>,5>& h, const Score &s) {
    cout<<"rank_coverage="<<s.covered<<" min_menu="<<s.minimum
        <<" rainbow_assignments="<<s.matches<<" menus=";
    for(int x:s.sizes)cout<<x<<",";
    cout<<" hands=";
    for(auto hand:h) {
        sort(hand.begin(),hand.end());
        for(int x:hand)cout<<x<<",";
        cout<<";";
    }
    cout<<"\n";
}
int main(int argc,char**argv) {
    for(int code=0;code<(1<<20);code++) {
        int count=0;
        for(int i=0;i<10;i++)count+=(code>>(2*i))&3;
        if(count==6)catalog.emplace(code,describe(code));
    }
    if(catalog.size()!=4455)return 2;
    array<array<int,6>,5> witness={{{
        4,4,5,6,6,7},{2,3,4,5,8,10},{1,3,5,6,8,9},
        {7,8,9,9,10,10},{1,1,2,2,3,7}}};
    array<array<int,6>,5> witness581={{{
        3,3,9,9,9,10},{2,2,2,4,4,10},{3,4,5,5,5,6},
        {1,1,1,8,8,8},{6,6,7,7,7,10}}};
    mt19937_64 rng(58312313);
    uniform_real_distribution<double> uniform(0,1);
    int restarts=argc>1?atoi(argv[1]):32;
    int steps=argc>2?atoi(argv[2]):250000;
    Score best{-1e20}; array<array<int,6>,5> besthands{};
    for(int restart=0;restart<restarts;restart++) {
        auto h=restart%4==0?witness:restart%4==1?witness581:
               restart%4==2?besthands:witness;
        if(restart%4==3) {
            vector<int> deck;
            for(int r=1;r<=10;r++)for(int j=0;j<3;j++)deck.push_back(r);
            shuffle(deck.begin(),deck.end(),rng);
            for(int i=0;i<30;i++)h[i/6][i%6]=deck[i];
        }
        Score val=evaluate(h);
        for(int i=0;i<steps;i++) {
            int a=rng()%5,b=rng()%4;
            if(b>=a)b++;
            int x=rng()%6,y=rng()%6;
            if(h[a][x]==h[b][y])continue;
            swap(h[a][x],h[b][y]);
            Score candidate=evaluate(h);
            if(candidate.covered==10 && candidate.minimum>=2
               && candidate.matches==0) {
                cout<<"COUNTEREXAMPLE_FOUND restart="<<restart
                    <<" iteration="<<i<<"\n";
                print(h,candidate);
                return 0;
            }
            if(candidate.value>best.value) {
                best=candidate;besthands=h;
            }
            double temperature=1.1+11.0*(1.0-(i%5000)/5000.0);
            if(candidate.value>=val.value ||
               uniform(rng)<exp((candidate.value-val.value)/temperature))
                val=candidate;
            else swap(h[a][x],h[b][y]);
        }
    }
    cout<<"NO_COUNTEREXAMPLE_IN_BUDGET\n";
    print(besthands,best);
    return 1;
}
