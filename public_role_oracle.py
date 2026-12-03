"""Public-information-only seat nomination: diagnostic omniscient ceilings.

STANDARD Count to 10, one card per active player. Freeze the first six,
four, or three rounds for 4/5/6 players respectively. The nomination is a
DETERMINISTIC function of the attributable PUBLIC transcript, and never
reads any hidden hand. Separately, an intentionally UNPLAYABLE oracle may
inspect the hidden cards to decide the nominated seats' actual actions.
This disentangles information for *choosing seats* from execution ability.

Research status: exploratory public features, NOT a legal new champion.
"""
from collections import Counter
from itertools import product
from math import sqrt
from random import Random
import sys

from game import deal, play
from final_round_reservation import independent_replay
from seat_control_oracle import (
    OPENING_ROUNDS, SPECIALISTS, opening_policy, nomination,
    minimum_control, remaining_after_opening, two_round_win,
)

MODES = (
    "fixed", "reverse", "book_owner", "recent_low", "recent_high",
    "played_low", "played_high", "productive", "collided",
    "noncollided", "future_spent", "future_saved",
)


def public_nominations(players, history, mode):
    """Rank every seat using only the public three/four/six-round history.

    A fixed rotating order resolves all ties. In particular, the nominee
    can be calculated BEFORE anyone consults their unplayed cards.
    """
    if players not in (4, 5, 6):
        raise ValueError("only standard 4, 5 and 6 players")
    if len(history) != OPENING_ROUNDS[players] or mode not in MODES:
        raise ValueError("complete public opening and known mode required")
    target = history[-1][2]
    fixed = nomination(players, target)
    if players == 4:
        return fixed  # Only the 8-card seats have penultimate freedom.
    tie = {p:i for i,p in enumerate(fixed)}
    if mode == "fixed":
        return fixed
    if mode == "reverse":
        return (fixed[0],) + tuple(reversed(fixed[1:]))
    if mode == "book_owner" and players == 6:
        from evolved_codebook import BOOK
        owner = BOOK[3][min(target,10)-1]
        return tuple(sorted(range(players),
                            key=lambda p: ((p-owner)%players, tie[p])))
    moves = [[v for _, played, _ in history for seat,v in played
              if seat == p] for p in range(players)]
    if mode == "recent_low":
        score = [vals[-1] for vals in moves]
        return tuple(sorted(range(players), key=lambda p:(score[p],tie[p])))
    if mode == "recent_high":
        score = [vals[-1] for vals in moves]
        return tuple(sorted(range(players), key=lambda p:(-score[p],tie[p])))
    if mode == "played_low":
        score = [sum(vals) for vals in moves]
        return tuple(sorted(range(players), key=lambda p:(score[p],tie[p])))
    if mode == "played_high":
        score = [sum(vals) for vals in moves]
        return tuple(sorted(range(players), key=lambda p:(-score[p],tie[p])))
    by_round = [Counter(v for _,v in played) for _,played,_ in history]
    productive = [0]*players
    collided = [0]*players
    future = [0]*players
    for (before, played, after), cnt in zip(history,by_round):
        for p,v in played:
            productive[p] += int(cnt[v] == 1 and before <= v < after)
            collided[p] += int(cnt[v] > 1)
            future[p] += int(v > before)
    if mode == "productive":
        score = [-s for s in productive]
    elif mode == "collided":
        score = [-s for s in collided]
    elif mode == "noncollided":
        score = collided
    elif mode == "future_spent":
        score = [-s for s in future]
    elif mode == "future_saved":
        score = future
    elif mode == "book_owner":
        return fixed  # BookSix owners only apply to six-player policy.
    else:
        raise AssertionError(mode)
    return tuple(sorted(range(players),key=lambda p:(score[p],tie[p])))


def success_masks(hands, baseline, history, players):
    """All winning fourth/seventh/fifth-round deviation masks for ONE deal.

    This separate omniscient auditor gets actual remaining hands. It is
    never called from public_nominations or any legal card-playing policy.
    """
    rounds=OPENING_ROUNDS[players]
    if len(history)<=rounds:
        return (0,)  # Already won: no intervention required.
    prefix=history[:rounds]
    target=prefix[-1][2]
    left=remaining_after_opening(hands,prefix,rounds)
    base=[baseline(hand,target,prefix,p,Random(0))
          for p,hand in enumerate(left)]
    assert all(a in h for a,h in zip(base,left))
    options=[tuple(sorted(set(h))) for h in left]
    masks=set()
    for chosen in product(*options):
        if two_round_win(target,left,chosen):
            masks.add(sum(1<<p for p,(c,b) in enumerate(zip(chosen,base))
                          if c!=b))
    return tuple(sorted(masks))


def oracle_possible(masks, nominees):
    mask=sum(1<<p for p in nominees)
    return int(any(m & ~mask == 0 for m in masks))


def paired(a,b):
    n=len(a)
    rescue=sum(x and not y for x,y in zip(a,b))
    regress=sum(y and not x for x,y in zip(a,b))
    difference=(rescue-regress)/n
    variance=((rescue+regress)/n-difference*difference)*n/(n-1)
    return rescue,regress,100*difference,196*sqrt(max(variance,0)/n)


def cohort(players,start,n,audit=24):
    base=opening_policy(players)
    k=SPECIALISTS[players]
    results={mode:bytearray(n) for mode in MODES}
    results["full"]=bytearray(n)
    masks_count=Counter()
    witnesses={}
    for i in range(n):
        hands=deal(players,Random(start+i))
        _, history=play(hands,base,trace=True,cards_per_turn=1)
        if i<audit:
            assert (independent_replay(hands,history)>10) == (history[-1][2]>10)
        masks=success_masks(hands,base,history,players)
        full=bool(masks)
        results["full"][i]=full
        masks_count[len(masks)]+=1
        # A victory before the usual penultimate round needs no nominees.
        # The truncated public history cannot yet support role selection.
        if len(history)<=OPENING_ROUNDS[players]:
            assert full and masks==(0,)
            for mode in MODES:
                results[mode][i]=1
            continue
        for mode in MODES:
            nominees=public_nominations(players,history[:OPENING_ROUNDS[players]],mode)
            assert len(nominees)==players if players!=4 else len(nominees)==2
            outcome=oracle_possible(masks,nominees[:k])
            assert not outcome or full
            results[mode][i]=outcome
        if i<audit and len(history)>OPENING_ROUNDS[players]:
            exact=(minimum_control(hands,base,history[:OPENING_ROUNDS[players]],
                                   players)<=(2 if players==4 else players))
            assert exact==full
            fixed=(minimum_control(hands,base,history[:OPENING_ROUNDS[players]],
                                   players)<=k)
            assert bool(results["fixed"][i]) == fixed
        for mode in MODES:
            if results[mode][i]!=results["fixed"][i]:
                witnesses.setdefault((mode,bool(results[mode][i])),start+i)
    print("PUBLIC_NOMINATION",players,start,"N",n,
          "fixed",sum(results["fixed"]),"full",sum(results["full"]),
          "mask_count_types",dict(masks_count),flush=True)
    for mode in MODES:
        rescue,regress,delta,half=paired(results[mode],results["fixed"])
        print("PUBLIC_MODE",players,start,mode,"wins",sum(results[mode]),
              "fixed",sum(results["fixed"]),"rescue",rescue,
              "regress",regress,"difference_pp",round(delta,4),
              "95_half_pp",round(half,4),
              "gain_witness",witnesses.get((mode,True)),
              "loss_witness",witnesses.get((mode,False)),flush=True)
    return results


if __name__=="__main__":
    p=int(sys.argv[1]) if len(sys.argv)>1 else 6
    seed=int(sys.argv[2]) if len(sys.argv)>2 else 93000000
    n=int(sys.argv[3]) if len(sys.argv)>3 else 300
    if p not in (4,5,6) or n<2:
        raise SystemExit("STANDARD 4/5/6; at least two games")
    cohort(p,seed,n)
