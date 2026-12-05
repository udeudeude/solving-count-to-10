"""H96: offline last-opening local repair audit (4/5/6 STANDARD only).

FULL INFORMATION IS FOR OUTSIDE AUDITORS. Players' actual hidden cards
never enter a playable strategy: champion_standard is entirely unchanged.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
import argparse

from game import deal, play
from standard_champions import champion_standard, pre_h97_four
from final_round_reservation import independent_replay
from terminal_cut_balance_standard import (
    CUT_ROUNDS, CAPACITIES, advance, state_from_prefix,
    full_information_possible, cut_possible, first_public_death)


def evaluate_replacement(pre_hands, target, actions):
    """Is there an omniscient winning two-round ending after these moves?"""
    if len(actions) != len(pre_hands):
        raise ValueError("one opening action per active seat required")
    residual = []
    for hand, value in zip(pre_hands, actions):
        if value not in hand:
            raise ValueError("physical card absent from hand")
        left = list(hand)
        left.remove(value)
        residual.append(tuple(left))
    after = advance(target, actions)
    return after > 10 or full_information_possible(tuple(residual), after)


def local_distance(pre_hands, target, old, radius=2):
    """Minimum changed seats 0/1/2, else None for radius <=2 only.

    Physical witnesses are (seat,alternative value) tuples. Distinct VALUES
    matter, not which physical duplicate of a value was played.
    """
    if radius not in (1,2):
        raise ValueError("supported exact search radii: 1 and 2")
    if evaluate_replacement(pre_hands,target,old):
        return 0,(),()
    alternatives=[tuple(v for v in sorted(set(h)) if v!=old[p])
                  for p,h in enumerate(pre_hands)]
    singles=[]
    for p,values in enumerate(alternatives):
        for v in values:
            trial=list(old)
            trial[p]=v
            if evaluate_replacement(pre_hands,target,trial):
                singles.append(((p,v),))
    if singles:
        return 1,singles[0],tuple(singles)
    if radius==1:
        return None,(),()
    for a,b in combinations(range(len(old)),2):
        for x,y in product(alternatives[a],alternatives[b]):
            trial=list(old)
            trial[a],trial[b]=x,y
            if evaluate_replacement(pre_hands,target,trial):
                return 2,((a,x),(b,y)),()
    return None,(),()


def cohort(players,start,n,audit=24):
    if players not in (4,5,6) or n<2:
        raise ValueError("4/5/6 STANDARD, at least two deals")
    cut=CUT_ROUNDS[players]
    champion=pre_h97_four() if players==4 else champion_standard(players)
    counts,by_cause,first=Counter(),Counter(),{}
    for seed in range(start,start+n):
        hands=deal(players,Random(seed))
        won,history=play(hands,champion,Random(seed+10_000_000),
                         trace=True,cards_per_turn=1)
        counts["deals"]+=1
        counts["champion_wins"]+=int(won)
        if seed-start<audit:
            assert (independent_replay(hands,history)>10)==won
            for r,(_t,moves,_a) in enumerate(history):
                expected=tuple(p for p,h in enumerate(hands) if len(h)>r)
                assert tuple(p for p,_v in moves)==expected
        if won:
            continue
        counts["losses"]+=1
        assert len(history)>cut
        before,old_target=state_from_prefix(hands,history[:cut-1])
        original=tuple(v for _p,v in history[cut-1][1])
        assert len(original)==players and old_target==history[cut-1][0]
        after,terminal_target=state_from_prefix(hands,history[:cut])
        cc=Counter(v for h in after for v in h)
        anonymous=cut_possible(terminal_target,tuple(cc[v] for v in range(1,11)),
                               *CAPACITIES[players])
        physical=full_information_possible(after,terminal_target)
        death=first_public_death(history[:cut])
        if death:
            assert not anonymous and not physical
            cause="exhaustion"
            counts["first_death_round_"+str(death[0])]+=1
        elif not anonymous:
            assert players==4 and not physical
            cause="capacity"
        elif not physical:
            cause="ownership"
        else:
            cause="coordination"
        by_cause[(cause,"loss")]+=1
        if physical:
            counts["physical_terminal_win_possible"]+=1
            continue
        counts["terminal_impossible"]+=1
        if death is not None and death[0]<cut:
            counts["death_before_last_opening"]+=1
            by_cause[(cause,"not_rescuable_from_cut")]+=1
            continue
        distance,witness,singles=local_distance(before,old_target,original)
        assert distance!=0
        kind={1:"one_seat",2:"two_seats",None:"no_rescue_with_two"}[distance]
        counts[kind]+=1
        by_cause[(cause,kind)]+=1
        first.setdefault((cause,kind),(seed,witness,old_target,terminal_target))
        if distance==1:
            counts["rescuing_seat_"+str(witness[0][0])]+=1
            counts["winning_single_substitutions"]+=len(singles)
        if seed-start<audit and distance in (1,2):
            trial=list(original)
            for p,v in witness:
                assert v in before[p] and v!=original[p]
                trial[p]=v
            assert evaluate_replacement(before,old_target,trial)
    assert counts["deals"]==counts["champion_wins"]+counts["losses"]
    assert counts["losses"]==sum(x for (c,k),x in by_cause.items() if k=="loss")
    assert counts["terminal_impossible"]==(counts["death_before_last_opening"]+
        counts["one_seat"]+counts["two_seats"]+counts["no_rescue_with_two"])
    print("H96_LAST_OPENING_RESCUE",players,start,n,
          "counts",dict(counts),"by_cause",
          {str(k):v for k,v in by_cause.items()},
          "witnesses",{str(k):v for k,v in first.items()},flush=True)
    return counts,by_cause,first


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("n",type=int)
    parser.add_argument("--audit",type=int,default=24)
    args=parser.parse_args()
    cohort(args.players,args.start,args.n,args.audit)
