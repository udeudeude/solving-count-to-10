// Independent EXHAUSTIVE anonymous-terminal oracle cross-check for H95.
// Enumerate every physically possible 0..3 inventory at the two-round cut,
// and every target with a surviving required suffix. Compare cut theorem to
// an entirely separate exhaustive split enumerator and singleton simulator.
// FOUR residual 6: next rounds 4+2. FIVE residual10: 5+5. SIX12: 6+6.
// No opponents' hands are made available to any playable policy.
#include <cstdio>
#include <algorithm>
#include <cstdlib>
using namespace std;

int c[10]={}, first[10]={};
long long inventories[3]={}, eligible[3]={}, feasible[3]={}, impossible[3]={};
int first_bad[3]={};

int after(int target,const int *cards) {
    while(target<=10 && cards[target-1]==1) ++target;
    return target;
}

bool brute_split(int i,int free_slots,int first_slots,int target) {
    if(i==10) {
        if(free_slots!=0) return false;
        int second[10];
        for(int v=0;v<10;++v) second[v]=c[v]-first[v];
        int next=after(target,first);
        return next>10 || after(next,second)>10;
    }
    for(int q=0;q<=c[i] && q<=free_slots;++q) {
        first[i]=q;
        if(brute_split(i+1,free_slots-q,first_slots,target)) return true;
    }
    return false;
}

bool cut(int target,int first_slots,int final_slots) {
    int total_required=0, first_required=0;
    for(int v=target-1;v<10;++v) {
        if(c[v]==0) return false;
        total_required+=c[v];
        first_required+=c[v]-1;
    }
    int lower=total_required-final_slots;
    if(lower<=first_required && first_required<=first_slots) return true;
    for(int v=target-1;v<10;++v) {
        first_required+=2-c[v];
        if(lower<=first_required && first_required<=first_slots) return true;
    }
    return false;
}

void enumerate(int i,int count,int m,int final_slots,int id) {
    if(i==10) {
        if(count!=m+final_slots) return;
        ++inventories[id];
        for(int target=1;target<=10;++target) {
            bool survives=true;
            for(int v=target-1;v<10;++v) if(c[v]==0) survives=false;
            if(!survives) continue;
            ++eligible[id];
            bool lemma=cut(target,m,final_slots);
            bool brute=brute_split(0,m,m,target);
            if(lemma!=brute) {
                printf("CUT_CENSUS_DISAGREEMENT players=%d target=%d\n",m,target);
                exit(2);
            }
            if(lemma) ++feasible[id];
            else {
                ++impossible[id]; ++first_bad[id];
                printf("CUT_CENSUS_EXCEPTION first_slots=%d last_slots=%d target=%d counts=",
                       m, final_slots,target);
                for(int v=0;v<10;++v) printf("%d",c[v]);
                puts("");
            }
        }
        return;
    }
    if(count>m+final_slots) return;
    for(int q=0;q<=3;++q) {
        c[i]=q;
        enumerate(i+1,count+q,m,final_slots,id);
    }
}

int main() {
    const int first_slots[]={4,5,6}, last_slots[]={2,5,6};
    const long long expected_inventories[]={4455,44803,82885};
    const long long expected_eligible[]={2827,55495,137302};
    const long long expected_impossible[]={4,0,0};
    for(int id=0;id<3;++id) {
        enumerate(0,0,first_slots[id],last_slots[id],id);
        if(inventories[id]!=expected_inventories[id] ||
           eligible[id]!=expected_eligible[id] ||
           impossible[id]!=expected_impossible[id] ||
           feasible[id]+impossible[id]!=eligible[id]) {
            puts("CUT_CENSUS_UNEXPECTED_TOTAL");
            return 3;
        }
        printf("CUT_CENSUS VERIFIED players=%d inventory_vectors=%lld "
               "suffix_live_states=%lld feasible=%lld impossible=%lld\n",
               first_slots[id],inventories[id],eligible[id],
               feasible[id],impossible[id]);
    }
}
