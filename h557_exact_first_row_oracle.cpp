// H557: exact private-deal, omniscient FIRST-ROW counting opportunity.
// NOT a legal private-information strategy and NOT complete-game wins.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;
using U = unsigned long long;

struct Oracle {
    int n, k;
    vector<int> sizes, spare;
    vector<vector<int>> allocations;
    U choose[9][4]{}, worlds=0, successes=0, states=0;

    explicit Oracle(int players, int through): n(players), k(through),
        sizes(n==4 ? vector<int>{8,8,7,7} : vector<int>(n,30/n)), spare(sizes) {
        assert(n>=4 && n<=6 && k>=1 && k<=4);
        for(int a=0;a<=8;++a) for(int b=0;b<=3;++b) {
            if(b==0)choose[a][b]=1;
            else if(b<=a)choose[a][b]=choose[a][b-1]*(a-b+1)/b;
        }
        vector<int> vec(n);
        generate(0,3,vec);
    }
    void generate(int seat,int left,vector<int>& v) {
        if(seat==n) {if(left==0)allocations.push_back(v);return;}
        for(int j=0;j<=left;++j){v[seat]=j;generate(seat+1,left-j,v);}
    }
    bool exists(int r,int seats_used,int must_use,const vector<int>& eligible) const {
        if(r==k)return (seats_used&must_use)==must_use;
        int choices=eligible[r]&~seats_used;
        for(int s=0;s<n;++s)if(choices&(1<<s))
            if(exists(r+1,seats_used|(1<<s),must_use,eligible))return true;
        return false;
    }
    bool independent_dp(const vector<int>& eligible,int must_use) const {
        // Independent subset-state matching verifier, checked on first 2,000 worlds.
        vector<int> states(1<<n,0), next(1<<n,0);
        states[0]=1;
        for(int r=0;r<k;++r){
            fill(next.begin(),next.end(),0);
            for(int used=0;used<(1<<n);++used)if(states[used]){
                for(int s=0;s<n;++s)if((eligible[r]&(1<<s)) && !(used&(1<<s)))
                    next[used|(1<<s)]=1;
            }
            states.swap(next);
        }
        for(int used=0;used<(1<<n);++used)
            if(states[used] && (used&must_use)==must_use)return true;
        return false;
    }
    void walk(int r,U multiplicity,vector<int>& eligible) {
        if(r==k){
            ++states;
            int must_use=0;
            for(int s=0;s<n;++s)if(spare[s]==0)must_use|=(1<<s);
            bool good=exists(0,0,must_use,eligible);
            if(states<=2000)assert(good==independent_dp(eligible,must_use));
            worlds+=multiplicity;
            if(good)successes+=multiplicity;
            return;
        }
        for(const auto& allocation:allocations) {
            U next=multiplicity;
            int mask=0;
            bool valid=true;
            for(int s=0;s<n;++s){
                if(allocation[s]>spare[s]){valid=false;break;}
                next*=choose[spare[s]][allocation[s]];
                if(allocation[s])mask|=1<<s;
            }
            if(!valid)continue;
            eligible[r]=mask;
            for(int s=0;s<n;++s)spare[s]-=allocation[s];
            walk(r+1,next,eligible);
            for(int s=0;s<n;++s)spare[s]+=allocation[s];
        }
    }
    static U choose_large(int n,int k){
        if(k>n)return 0;
        U result=1;
        for(int j=1;j<=k;++j)result=result*(n-j+1)/j;
        return result;
    }
    void run(){
        vector<int> eligible(k,0);
        walk(0,1,eligible);
        U expected=1;
        for(int r=0;r<k;++r) expected*=choose_large(30-3*r,3);
        assert(worlds==expected);
        cout<<"n="<<n<<" k="<<k<<" success="<<successes<<" total="<<worlds
            <<" fraction="<<setprecision(13)<<double(successes)/worlds
            <<" matrices="<<states<<"\n";
    }
};
int main(){for(int n:{4,5,6})for(int k=1;k<=4;++k)Oracle(n,k).run();}
