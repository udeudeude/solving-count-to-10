// Independent exploratory reopening of ONLY the first three rows of BookSix.
// Existing later rows 3-4 remain immutable; all six seats use only private
// hands and public discards. This is development research, not confirmation.
// Reproducible commands: see .github/workflows/early-book-research.yml.
// Hypothesis: the original BookSix was optimized for simple play before the
// subsequent Bayesian team coordination was discovered; its early ownership
// code might have an overlooked local basin. Training and development are
// distinct and no test/holdout seeds are inspected here.
// Seeded starting book: 5x10 table from evolved_codebook.py.
// NOTE: candidate policies must not be fed to BookSix posterior machinery
// without recalibrating all prior-action likelihoods.
// Search updates use existing codebook_search.cpp algorithm, so any apparent
// advantage on training/development is SELECTION-BIASED.
//
// Evolutionary discovery of asymmetric number/round seat assignments
// for the STANDARD six-player one-card game.
//
// Reproduce (Python 3 and C++17):
//   python codebook_deals.py 6 81100000 12000 training.bin
//   python codebook_deals.py 6 81200000 10000 development.bin
//   c++ -O3 -std=c++17 codebook_search.cpp -o codebook_search
//   ./codebook_search training.bin development.bin 2000 17
// The 5 x 10 table printed to stdout becomes BOOK in evolved_codebook.py.
// Seed cohorts 81500000 and 81600000 are NOT used in discovery.
//
// This fast simulator never gives a playing seat other players' remaining
// cards. The game driver is permitted to see all hands only to perform
// simultaneous reveals and count a win.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
#include <fstream>
#include <string>
#include <iostream>
using namespace std;

struct Book { uint8_t own[5][10]; };

vector<array<uint8_t,30>> load(const char* path) {
    vector<array<uint8_t,30>> out;
    ifstream f(path, ios::binary);
    array<uint8_t,30> a;
    while (f.read((char*)a.data(), 30)) out.push_back(a);
    return out;
}

Book established() {
    Book b{};
    const int table[5][10] = {
        {0,1,2,5,4,4,5,5,2,3},
        {1,2,3,4,5,2,1,5,3,4},
        {3,4,5,5,0,1,2,3,4,5},
        {0,2,3,2,1,3,3,4,5,2},
        {5,4,1,2,1,3,1,2,5,2}
    };
    for (int r=0; r<5; ++r)
        for (int v=0; v<10; ++v)
            b.own[r][v]=table[r][v];
    return b;
}

Book forward() {
    Book b{};
    for(int r=0;r<5;r++)
        for(int v=1;v<=10;v++)
            b.own[r][v-1] = (v-1+r)%6;
    return b;
}

// The strategy's only mutable information consists of its OWN counts,
// publicly revealed counts, the prearranged codebook and the round number.
bool play(const array<uint8_t,30>& deck, const Book& b, int horizon=3) {
    int hand[6][11] = {};
    for(int i=0;i<30;i++) hand[i%6][deck[i]]++;
    int public_discards[11] = {}, target=1;

    for(int r=0; r<5 && target<=10; r++) {
        int choices[6], frequency[11]={};
        for(int p=0; p<6; p++) {
            int chosen=0;
            // An actual private copy monopoly outranks ownership.
            for(int v=target; v<=10 && v<target+horizon; v++)
                if(hand[p][v] && hand[p][v]+public_discards[v]==3) {
                    chosen=v; break;
                }
            if(!chosen)
                for(int v=target;v<=10;v++)
                    if(hand[p][v] && b.own[r][v-1]==p) {
                        chosen=v;break;
                    }
            if(!chosen)
                for(int v=1;v<target;v++)
                    if(hand[p][v] && b.own[r][v-1]==p) {
                        chosen=v;break;
                    }
            if(!chosen)
                for(int v=1;v<target;v++)
                    if(hand[p][v]) {chosen=v;break;}
            if(!chosen)
                for(int v=target;v<=10;v++)
                    if(hand[p][v]) {chosen=v;break;}
            if(!chosen) abort();
            choices[p]=chosen;
            frequency[chosen]++;
        }
        for(int p=0;p<6;p++) {
            hand[p][choices[p]]--;
            public_discards[choices[p]]++;
        }
        while(target<=10 && frequency[target]==1) target++;
    }
    return target>10;
}

int score(const vector<array<uint8_t,30>>& data, const Book& b) {
    int wins=0;
    for(const auto& deal:data) wins += play(deal,b);
    return wins;
}

void output(const Book& b) {
    for(int r=0;r<5;r++) {
        for(int v=0;v<10;v++)
            printf("%d%s",b.own[r][v],v==9?"":" ");
        puts("");
    }
}

int main(int argc,char**argv) {
    if(argc<5) {
        cerr << "usage: codebook_search train.bin develop.bin iterations seed\n";
        return 2;
    }
    const auto train=load(argv[1]), development=load(argv[2]);
    if(train.empty() || development.empty()) return 2;
    mt19937 rng((unsigned)stoul(argv[4]));
    Book incumbent=established(), best=incumbent;
    int train_score=score(train,incumbent);
    int dev_score=score(development,incumbent);
    int best_dev=dev_score,best_train=train_score;
    fprintf(stderr,"FROZEN_BOOK_BASELINE train=%d/%zu development=%d/%zu\n",
            train_score,train.size(),dev_score,development.size());

    uniform_int_distribution<int> pick_value(0,9),pick_round(0,2),
                                  pick_owner(0,5),kind(0,4);
    const int iterations=stoi(argv[3]);
    for(int i=0;i<iterations;i++) {
        Book proposal=incumbent;
        const int changes = (i%7==0 ? 2 : 1);
        for(int j=0;j<changes;j++) {
            int r=pick_round(rng),v=pick_value(rng);
            if(kind(rng)==0) {
                int w=pick_value(rng);
                swap(proposal.own[r][v],proposal.own[r][w]);
            } else proposal.own[r][v]=(uint8_t)pick_owner(rng);
        }
        int train_result=score(train,proposal);
        // This is training/development optimization, not holdout inference.
        if(train_result>=train_score) {
            int dev_result=score(development,proposal);
            if(train_result>train_score ||
               (train_result==train_score && dev_result>=dev_score)) {
                incumbent=proposal;
                train_score=train_result;
                dev_score=dev_result;
            }
            if(dev_result>best_dev) {
                best=proposal;
                best_dev=dev_result;
                best_train=train_result;
                fprintf(stderr,"BEST step=%d train=%d development=%d\n",
                        i,train_result,dev_result);
            }
        }
    }
    fprintf(stderr,"FINAL selected_train=%d selected_dev=%d\n",
            best_train,best_dev);
    output(best);
    return 0;
}
