"""H259: retrospective TWO-round ownership swap upstream of FOUR's forced-10 crash.

Question: In an actual H220 FOUR loss at penultimate target10 with one publicly
spent ten and both short seats compelled to play ten, could one of those short
players have played its ten ONE ROUND EARLIER, and its earlier card later?
Only physical original-card swaps of one attributed seat are enumerated, all
other already played cards frozen. These are offline counterfactual ceilings,
NOT executable strategies with opponent-response guarantees.
"""
import argparse
from collections import Counter
import json
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h220_coherent_guard_four import H220CoherentFour
from h258_slot_bias_census import classify_allocation, terminal_residual_hands
from h256_terminal_ten_public_lottery import check_original

STARTS=(1781400000,1782400000)
GAMES=1200
CUT=6
EARLIER=5
SHORT=(2,3)


def counterfactual_short_ten_swap(hands, original, seat):
    """Replay one short seat's original (earlier x, penultimate 10) as (10,x).

    Other players' actions are frozen from a previously complete champion
    game: this is an upper-bound diagnostic, not altered-posterior live play.
    """
    if seat not in SHORT or len(hands)!=4 or len(original)<=CUT:
        raise ValueError("original four player terminal failure required")
    old_early=dict(original[EARLIER][1])[seat]
    old_late=dict(original[CUT][1])[seat]
    if old_late!=10 or old_early==10:
        raise ValueError("must exchange one old non10 with compulsory ten")
    remaining=[list(h) for h in hands]
    target=1
    new=[]
    for r, (_, original_moves, _) in enumerate(original):
        moves=[]
        for p,v in original_moves:
            if p==seat and r==EARLIER:
                v=10
            elif p==seat and r==CUT:
                v=old_early
            moves.append((p,v))
        active=tuple(i for i,h in enumerate(remaining) if h)
        if tuple(p for p,_ in moves)!=active:
            raise AssertionError("active one-card seat mismatch")
        counts=Counter(v for p,v in moves)
        for p,v in moves:
            if v not in remaining[p]:
                raise AssertionError("edited move absent in original private hand")
            remaining[p].remove(v)
        old_target=target
        while target<=10 and counts[target]==1:
            target+=1
        new.append((old_target,tuple(moves),target))
        if target>10:
            break
    if (independent_replay(hands,new)>10)!=(target>10):
        raise AssertionError("independent original physical replay disagrees")
    if new[:EARLIER] != list(original[:EARLIER]):
        raise AssertionError("counterfactual changed an earlier round")
    return target>10,tuple(new)


def cohort(start,games=GAMES):
    if start not in STARTS or not 2<=games<=GAMES:
        raise ValueError("unregistered physical cohort")
    counts=Counter()
    witnesses={}
    for j in range(games):
        seed=start+j
        hands=deal(4,Random(seed))
        champion,history=play(hands,H220CoherentFour(),
                              Random(seed+10_000_000),cards_per_turn=1,trace=True)
        check_original(4,hands,history,champion)
        counts["games"]+=1
        counts["champion_wins"]+=int(champion)
        if len(history)<=CUT or history[CUT][0]!=10:
            continue
        if sum(v==10 for _,moves,_ in history[:CUT] for _,v in moves)!=1:
            continue
        counts["two_ten_target10_triggers"]+=1
        leftover=terminal_residual_hands(hands,history[:CUT])
        m=tuple(h.count(10) for h in leftover)
        kind=classify_allocation(4,m)
        counts[kind+"_triggers"]+=1
        if kind!="both_short_forced":
            continue
        if champion:
            raise AssertionError("both compulsory shorts cannot count ten")
        winners=[]
        for seat in SHORT:
            won,alternative=counterfactual_short_ten_swap(hands,history,seat)
            counts["physical_swaps_tested"]+=1
            counts["swap_win_"+str(seat)]+=int(won)
            if won:
                winners.append(seat)
                if len(alternative)>EARLIER:
                    counts["saved_with_final_target_after_early_swap"]+=int(
                        alternative[EARLIER][2]==10)
        counts["forced_short_short_losses"]+=1
        if winners:
            counts["offline_swappable_rescues"]+=1
            witnesses.setdefault("first_swappable_rescue",{"seed":seed,"seats":winners})
        else:
            counts["offline_no_swappable_rescue"]+=1
            witnesses.setdefault("first_no_rescue",seed)
    out={"players":4,"start":start,"games":games,
         "counts":dict(sorted(counts.items())),"witnesses":witnesses}
    print("H259_COMPLETE",json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int)
    ap.add_argument("games",type=int,nargs="?",default=GAMES)
    a=ap.parse_args()
    cohort(a.start,a.games)
