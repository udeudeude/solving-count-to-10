"""Independent exhaustive payoff check for the coordinated third six-player seat.

Unlike third_six.third_scores, this checker enumerates complete fourth-round
possible-world assignments and actually replays BOTH remaining rounds with a
separate count-forward routine. No score memoization or win_from_fourth used.
"""
from collections import Counter
from math import comb
from random import Random
import unittest

from exact_belief import candidate_pairs, prior_play_compatible
from evolved_codebook import BookSix
from game import deal, play
from joint_six import public_team_plan
from third_six import third_scores, third_seat


def brute_scores(hand, history, player):
    target=history[-1][2]
    played=Counter(v for _,moves,_ in history for _,v in moves)
    available=Counter({v:3-played[v] for v in range(1,11)})
    for v in hand:
        available[v]-=1
    if min(available.values())<0 or sum(available.values())!=10:
        raise ValueError("invalid private/public state")
    _, maps, _=public_team_plan(history)
    if not maps:
        raise ValueError("use a live public state")

    base=BookSix()
    others=tuple(p for p in range(6) if p!=player)
    pairs=candidate_pairs([v for v,n in available.items() for _ in range(n)])
    options={p:tuple(pair for pair in pairs
                     if prior_play_compatible(base,pair,history,p))
             for p in others}
    assignments={}
    scores=[0,0]
    mass=0

    def count_forward(start, reveals):
        counts=Counter(reveals)
        while start<=10 and counts[start]==1:
            start+=1
        return start

    def enumerate_hands(i,left,weight):
        nonlocal mass
        if i==len(others):
            if any(left.values()):
                return
            mass+=weight
            for k,card in enumerate(hand):
                actions=[]
                remaining=[]
                for p in range(6):
                    pair=tuple(hand) if p==player else assignments[p]
                    choice=(card if p==player else
                            maps[p][pair] if p in maps else
                            base(pair,target,history,p,Random(0)))
                    actions.append(choice)
                    remaining.append(pair[0] if choice==pair[1] else pair[1])
                after=count_forward(target,actions)
                if after<=10:
                    after=count_forward(after,remaining)
                scores[k]+=weight*int(after>10)
            return

        p=others[i]
        for pair in options[p]:
            a,b=pair
            if left[a]<(2 if a==b else 1) or left[b]<1:
                continue
            ways=comb(left[a],2) if a==b else left[a]*left[b]
            nxt=left.copy()
            nxt[a]-=1
            nxt[b]-=1
            assignments[p]=pair
            enumerate_hands(i+1,nxt,weight*ways)

    enumerate_hands(0,available,1)
    return scores[0],scores[1],mass


class IndependentThirdSixBruteTests(unittest.TestCase):
    def test_full_two_round_bruteforce_matches_dynamic_program(self):
        tested=0
        # These are development hand histories, disjoint from both reserved
        # independent confirmation cohorts.
        for seed in (87000001,87000012,87000005,87000015):
            hands=deal(6,Random(seed))
            _, trace=play(hands,BookSix(),trace=True)
            if len(trace)<4:
                continue
            prefix=trace[:3]
            p=third_seat(prefix[-1][2])
            pair=list(hands[p])
            for _,moves,_ in prefix:
                for seat,value in moves:
                    if seat==p:
                        pair.remove(value)
            if pair[0]==pair[1]:
                continue
            scored=third_scores(tuple(pair),prefix[-1][2],prefix,p)
            self.assertEqual(brute_scores(tuple(pair),prefix,p),scored)
            tested+=1
            if tested>=2:
                break
        self.assertEqual(tested,2)


if __name__=="__main__":
    unittest.main()
