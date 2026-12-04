"""Fifth-seat Bayesian gain atlas, FIVE-player STANDARD (one card per seat).

Exploratory distributional study, NOT champion validation. Fresh cohorts:
103000000..103000499 and 103100000..103100499.
Falsifiable H40: the fifth seat's strict expected-value improvements are
concentrated at targets 5..7, rather than near the beginning/end.
The 480 earlier exploratory states contained two target-6 witnesses; these
fresh cohorts are not used for selecting or validating a new strategy.

The policy-relevant statistic integrates all other hidden hands; the engine
only supplies the designated seat's own two cards and public moves.
"""
from collections import Counter, defaultdict
from math import sqrt
from random import Random
import sys

from game import deal, play
from five_exact import five_champion
from fourth_five import FourthFive
from fifth_five import FifthFive, fifth_scores, fifth_seat


def band(target):
    if target <= 4:
        return "early_1_4"
    if target <= 7:
        return "middle_5_7"
    return "late_8_10"


def summarize(values):
    """Population estimate and conventional iid normal 95% half-width."""
    n = len(values)
    if n < 2:
        return sum(values)/n if n else 0., 0.
    mu = sum(values)/n
    var = sum((x-mu)**2 for x in values)/(n-1)
    return mu, 1.96*sqrt(var/n)


def atlas(start, n, audit=12):
    opening = five_champion()
    old, new = FourthFive(), FifthFive()
    gains = []
    strict = []
    by_band = defaultdict(list)
    eligible = Counter()
    strict_targets = Counter()
    direction = Counter()
    witnesses = []
    for i in range(n):
        seed = start + i
        hands = deal(5, Random(seed))
        _, hist = play(hands, opening, Random(seed+10000000),
                       trace=True, cards_per_turn=1)
        if i < audit:
            w0, trace0 = play(hands, old, Random(seed+10000000),
                              trace=True, cards_per_turn=1)
            w1, trace1 = play(hands, new, Random(seed+10000000),
                              trace=True, cards_per_turn=1)
            from final_round_reservation import independent_replay
            assert (independent_replay(hands,trace0)>10)==w0
            assert (independent_replay(hands,trace1)>10)==w1
            assert trace0[:4]==trace1[:4]
        gain = 0.
        t = None
        if len(hist) >= 4:
            h = hist[:4]
            t = h[-1][2]
            if t <= 10:
                seat = fifth_seat(t)
                own = list(hands[seat])
                for _, moves, _ in h:
                    for p, v in moves:
                        if p == seat:
                            own.remove(v)
                assert len(own) == 2
                own = tuple(sorted(own))
                public = Counter(v for _, moves, _ in h for _,v in moves)
                if own[0] != own[1] and all(
                        public[v]<3 for v in range(t, 11)):
                    eligible[band(t)] += 1
                    former=old(own,t,h,seat,Random(0))
                    assert former in own
                    s0,s1,total=fifth_scores(own,t,h,seat)
                    assert total>0 and 0<=s0<=total and 0<=s1<=total
                    scores={own[0]:s0,own[1]:s1}
                    better=max(own,key=lambda a:(scores[a],
                                          a==former))
                    gain=(scores[better]-scores[former])/total
                    assert gain>=0
                    if gain:
                        strict.append(gain)
                        strict_targets[t]+=1
                        direction["higher" if better>former else "lower"]+=1
                        if len(witnesses)<8:
                            witnesses.append((seed,t,seat,own,former,
                                              better,scores[better]-
                                              scores[former],total))
                        if len(strict)<=6:
                            assert new(own,t,h,seat,Random(0))==better
        gains.append(gain)
        by_band[band(t) if t is not None and t<=10 else "terminal"].append(gain)
    mean,half=summarize(gains)
    print("FIFTH_GAIN_ATLAS",start,n,"strict",len(strict),
          "gain_pp",round(mean*100,6),"approx_95_half_pp",
          round(half*100,6),flush=True)
    print("ELIGIBLE",dict(eligible),"STRICT_TARGETS",
          dict(sorted(strict_targets.items())),"DIRECTION",
          dict(direction),flush=True)
    for group,values in sorted(by_band.items()):
        mu,h=summarize(values)
        print("BAND",group,"deals",len(values),"strict",
              sum(x>0 for x in values),"conditional_mean_pp",
              round(mu*100,6),"approx_95_half_pp",
              round(h*100,6),flush=True)
    print("WITNESSES",witnesses,flush=True)
    return mean,half,dict(strict_targets)


if __name__=="__main__":
    atlas(int(sys.argv[1]) if len(sys.argv)>1 else 103000000,
          int(sys.argv[2]) if len(sys.argv)>2 else 500)
