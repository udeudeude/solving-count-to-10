// H350 independent physical-slot exhaustive enumeration.
//
// Implements NO H350 Python helpers: instead iterates each distinct choice
// of three rank-1 and three rank-2 deck slots, mapping slot j to player
// (j % players) under game.deal's original physical deck distribution.
// Check 11,875,500 equally likely slot assignments for FOUR/FIVE/SIX.
// C++17; independent cross-check, not a playable policy.
#include <iostream>
using namespace std;

int census(int players) {
    long long total=0, singleJoint=0, pairJoint=0;
    long long singleDouble=0, pairDouble=0;
    for (int i=0;i<30;i++)
    for (int j=i+1;j<30;j++)
    for (int k=j+1;k<30;k++) {
        int rankOne[6]={};
        ++rankOne[i%players]; ++rankOne[j%players]; ++rankOne[k%players];
        bool firstClaim[6]={};
        int firstCount=0;
        for (int p=0;p<players;p++) {
            firstClaim[p]=(rankOne[p]>=2||(p==0&&rankOne[p]==1));
            firstCount+=firstClaim[p];
        }
        for (int a=0;a<30;a++) {
            if (a==i||a==j||a==k) continue;
            for (int b=a+1;b<30;b++) {
                if (b==i||b==j||b==k) continue;
                for (int c=b+1;c<30;c++) {
                    if (c==i||c==j||c==k) continue;
                    int rankTwo[6]={};
                    ++rankTwo[a%players]; ++rankTwo[b%players]; ++rankTwo[c%players];
                    int oneNomineeClaims=0,twoNomineeClaims=0;
                    for (int p=0;p<players;p++) {
                        if (firstClaim[p]) continue;
                        oneNomineeClaims+=(rankTwo[p]>=2||
                            (p==1&&rankTwo[p]==1));
                        const bool additional=(players==6?p==2:p==0);
                        twoNomineeClaims+=(rankTwo[p]>=2||
                            ((p==1||additional)&&rankTwo[p]==1));
                    }
                    ++total;
                    singleJoint+=(firstCount==1&&oneNomineeClaims==1);
                    pairJoint+=(firstCount==1&&twoNomineeClaims==1);
                    singleDouble+=(oneNomineeClaims==2);
                    pairDouble+=(twoNomineeClaims==2);
                }
            }
        }
    }
    cout<<players<<" "<<total<<" "<<singleJoint<<" "<<pairJoint
        <<" "<<singleDouble<<" "<<pairDouble<<"\n";
    const long long expectedSingle[7]={0,0,0,0,6285300,5353640,4449000};
    const long long expectedPair[7]={0,0,0,0,6145300,5346440,4644750};
    const long long expectedSingleDouble[7]={0,0,0,0,976864,831600,637000};
    const long long expectedPairDouble[7]={0,0,0,0,2255456,2226960,2594500};
    return (total==11875500 && singleJoint==expectedSingle[players] &&
            pairJoint==expectedPair[players] &&
            singleDouble==expectedSingleDouble[players] &&
            pairDouble==expectedPairDouble[players])?0:1;
}

int main() {
    int failed=0;
    for (int n=4;n<=6;n++) failed|=census(n);
    return failed;
}
