"""Independent full-world and both-round replay audit of FourthFive scores."""
from collections import Counter
from math import comb
from random import Random
import unittest

from exact_belief import candidate_pairs, prior_play_compatible
from five_exact import five_champion
from fourth_five import fourth_scores, fourth_seat, public_third_table
from game import deal, play
from joint_five import public_team_plan
from third_five import third_seat


def brute_fourth_scores(hand, history, me):
    target=history[-1][2]
    base=five_champion()
    history_counts=Counter(v for _, moves, _ in history for _,v in moves)
    remaining=Counter({v:3-history_counts[v] for v in range(1,11)})
    for v in hand:
        remaining[v]-=1
    if min(remaining.values())<0 or sum(remaining.values())!=8:
        raise ValueError("impossible observer state")
    _, pair_maps, _=public_team_plan(history)
    third_map=public_third_table(history)
    third=third_seat(target)
    others=tuple(p for p in range(5) if p!=me)
    pairs=candidate_pairs([v for v,n in remaining.items() for _ in range(n)])
    options={p:tuple(x for x in pairs if prior_play_compatible(
        base,x,history,p)) for p in others}
    assignment={}
    tally=[0,0]
    normalization=0

    def advance(start, values):
        counts=Counter(values)
        while start<=10 and counts[start]==1:
            start+=1
        return start

    def rec(i, pool, weight):
        nonlocal normalization
        if i==len(others):
            if any(pool.values()):
                return
            moves={}
            for p in others:
                pair=assignment[p]
                if p in pair_maps:
                    if pair not in pair_maps[p]:
                        raise AssertionError(("missing public partner contingency",p,pair))
                    moves[p]=pair_maps[p][pair]
                elif p==third:
                    if pair not in third_map:
                        raise AssertionError(("missing third-seat contingency",pair))
                    moves[p]=third_map[pair]
                else:
                    moves[p]=base(pair,target,history,p,Random(0))
            normalization+=weight
            for k,my_card in enumerate(hand):
                played=[moves[p] if p!=me else my_card for p in range(5)]
                after=advance(target,played)
                if after<=10:
                    left=[]
                    for p in range(5):
                        pair=tuple(hand) if p==me else assignment[p]
                        chosen=my_card if p==me else moves[p]
                        left.append(pair[0] if pair[1]==chosen else pair[1])
                    after=advance(after,left)
                tally[k]+=weight*int(after>10)
            return

        p=others[i]
        for pair in options[p]:
            a,b=pair
            if pool[a]<(2 if a==b else 1) or pool[b]<1:
                continue
            nxt=pool.copy()
            nxt[a]-=1
            nxt[b]-=1
            assignment[p]=pair
            ways=comb(pool[a],2) if a==b else pool[a]*pool[b]
            rec(i+1,nxt,weight*ways)

    rec(0,remaining,1)
    return (tally[0],tally[1],normalization)


class FiveFourthBruteTests(unittest.TestCase):
    def test_independent_physical_weighted_both_round_replay(self):
        checked=0
        for seed in (87900026,87900032,87900012,87900048):
            hands=deal(5,Random(seed))
            _,trace=play(hands,five_champion(),trace=True)
            if len(trace)<5:
                continue
            history=trace[:4]
            target=history[-1][2]
            p=fourth_seat(target)
            actual=list(hands[p])
            for _,moves,_ in history:
                for seat,card in moves:
                    if seat==p:
                        actual.remove(card)
            if actual[0]==actual[1]:
                continue
            our=fourth_scores(tuple(actual),target,history,p)
            independent=brute_fourth_scores(tuple(actual),history,p)
            self.assertEqual(our,independent)
            checked+=1
            if checked==2:
                break
        self.assertEqual(checked,2)


if __name__=="__main__":
    unittest.main()
