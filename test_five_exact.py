"""Independent verification of five-player exact posterior expectation."""
from collections import Counter
from itertools import product
from math import comb
from random import Random
import unittest

from game import deal,play
from public_inference import PublicInference
from five_exact import five_scores,FiveExact,five_champion,cohort
from exact_belief import candidate_pairs,prior_play_compatible
from bayesian_endgame import advance
from final_round_reservation import independent_replay


def state(seed):
    hands=deal(5,Random(seed))
    _,hist=play(hands,five_champion(),trace=True)
    if len(hist)<5:
        return None
    current=[list(h) for h in hands]
    for _,moves,_ in hist[:4]:
        for p,v in moves:
            current[p].remove(v)
    return hands,hist[:4],current


def independent_brute(base,hand,target,history,me):
    previous=Counter(v for _, moves, _ in history for _, v in moves)
    alive=Counter({v:3-previous[v] for v in range(1,11)})
    supply=alive-Counter(hand)
    pairs=candidate_pairs(list(supply.elements()))
    others=[p for p in range(5) if p!=me]
    opts={p:[(v,w) for v,w in pairs if prior_play_compatible(
          base,(v,w),history,p)] for p in others}
    results=Counter()

    def walk(i,pool,plays,weight):
        if i==4:
            self_remaining=Counter()
            for act in hand:
                first=[act]+plays
                next_t=advance(target,first)
                fourth=Counter(first)
                forced=list((alive-fourth).elements())
                final=advance(next_t,forced)
                results[act]+=weight*int(final>10)
            results["total"]+=weight
            return
        p=others[i]
        for a,b in opts[p]:
            if pool[a]<(2 if a==b else 1) or pool[b]<1:continue
            n=comb(pool[a],2) if a==b else pool[a]*pool[b]
            rest=pool.copy();rest[a]-=1;rest[b]-=1
            move=base((a,b),target,history,p,Random(0))
            walk(i+1,rest,plays+[move],weight*n)
    walk(0,supply,[],1)
    return (results[hand[0]],results[hand[1]],results["total"])


class FivePosteriorTests(unittest.TestCase):
    def test_unequal_hands_not_invoked_as_five_endgame(self):
        base=five_champion()
        policy=FiveExact(base)
        hands=deal(4,Random(1))
        self.assertNotEqual(len(hands[0]),2)
        self.assertEqual(policy(tuple(hands[0]),1,(),0,Random(0)),
                         base(tuple(hands[0]),1,(),0,Random(0)))

    def test_matches_independent_brute_force_weighted_enumeration(self):
        checked=0
        for seed in range(82200000,82200100):
            s=state(seed)
            if s is None:continue
            _,h,left=s
            t=h[-1][2]
            me=(t-1)%5
            hand=left[me]
            if hand[0]==hand[1]:continue
            a=five_scores(five_champion(),hand,t,h,me)
            if a[2]>400:continue
            b=independent_brute(five_champion(),hand,t,h,me)
            self.assertEqual(a,b)
            checked+=1
            if checked>=3:break
        self.assertGreaterEqual(checked,2)

    def test_weak_conditional_dominance_and_legality(self):
        base=five_champion()
        improved=FiveExact(base)
        inspected=0
        for seed in range(82300000,82300050):
            s=state(seed)
            if s is None:continue
            hands,h,left=s
            t=h[-1][2]
            p=(t-1)%5
            hand=left[p]
            if hand[0]==hand[1]:continue
            old=base(hand,t,h,p,Random(0))
            new=improved(hand,t,h,p,Random(0))
            scores=five_scores(base,hand,t,h,p)
            lookup={hand[0]:scores[0],hand[1]:scores[1]}
            self.assertGreaterEqual(lookup[new],lookup[old])
            inspected+=1
        self.assertGreater(inspected,15)
        for seed in range(82300100,82300115):
            hands=deal(5,Random(seed))
            won,hist=play(hands,improved,trace=True)
            self.assertEqual(independent_replay(hands,hist)>10,won)


if __name__=="__main__":
    unittest.main()
