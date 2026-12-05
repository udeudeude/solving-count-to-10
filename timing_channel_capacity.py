"""Physical-source audit of two-round obsolete-card timing-channel availability.

This is an EXTERNAL DIAGNOSTIC, not a playable information-sharing strategy.
It distinguishes (i) privately feasible obsolete reorders, (ii) swaps already
scheduled by a frozen policy, and (iii) source-engine counterfactual costs.

The full realized baseline trace is used ONLY to select retrospective
counterfactual sites, never passed as private information to a player's policy.
No holdout or champion claim follows from selecting the best site afterward.
"""
from collections import Counter
from random import Random
import argparse

from game import deal, play
from final_round_reservation import independent_replay, advance
from last_copy_shield_standard import paired
from dual_late_four import DualLateFour
from late_four_specialist import reference_four
from policy_conditioned_posterior import ConditionedFifth, actual_shield
from conditioned_spare_six import ConditionedSpareSix


def reference(players):
    if players == 4:
        return DualLateFour(reference_four(), 1)
    if players == 5:
        return ConditionedFifth(actual_shield(5))
    if players == 6:
        return ConditionedSpareSix(actual_shield(6), "high")
    raise ValueError("STANDARD counts 4/5/6 only")


def candidates(initial, trace):
    """Per-window physical inventory and baseline timing opportunities.

    Result entries (round, seat, a, b) are actual successive baseline plays
    whose DISTINCT values were already obsolete before the first play.
    This is an upper bound on cost-free signaling carried by an unchanged
    baseline action MULTISET: public-history-dependent opponents may react.
    """
    remain = [list(h) for h in initial]
    potential = Counter()
    baseline = []
    first_examples = {}
    for r, (target, moves, after) in enumerate(trace):
        if r+1 < len(trace) and target >= 3:
            now = dict(moves)
            subsequent = dict(trace[r+1][1])
            for seat, hand in enumerate(remain):
                if r+1 >= len(initial[seat]) or seat not in now or seat not in subsequent:
                    continue
                obsolete = sorted(v for v in set(hand) if v < target)
                if len(obsolete) >= 2:
                    potential["any_obsolete_pair_windows"] += 1
                    potential["total_unordered_pairs"] += len(obsolete)*(len(obsolete)-1)//2
                    first_examples.setdefault("any_pair", (r, seat, tuple(obsolete), target))
                if 1 in hand and 2 in hand:
                    potential["one_two_inventory_windows"] += 1
                    first_examples.setdefault("one_two", (r, seat, target))
                a,b = now[seat],subsequent[seat]
                if a != b and a < target and b < target:
                    baseline.append((r,seat,a,b))
                    potential["baseline_obsolete_windows"] += 1
                    if {a,b} == {1,2}:
                        potential["baseline_one_two_windows"] += 1
                        first_examples.setdefault("baseline_one_two", (r,seat,a,b,target))
        for seat,card in moves:
            assert card in remain[seat], ("baseline physical mismatch",r,seat,card)
            remain[seat].remove(card)
    return potential,baseline,first_examples


def swapped_run(initial, reference_policy, site, seed):
    """Diagnostic replay of one otherwise frozen policy with a forced swap.

    Site comes from an outside observer's earlier baseline replay. Hence this
    function is NOT an admissible strategy evaluation. The wrapper action
    itself sees only local hand/public history; no opponent hand is exposed.
    """
    r,seat,a,b = site

    def local_swap(hand, target, history, player, rng):
        if player == seat and len(history) == r:
            if b not in hand:
                raise AssertionError(("swap lost second card", site, hand))
            return b
        if player == seat and len(history) == r+1:
            if a not in hand:
                raise AssertionError(("swap lost first card", site, hand))
            return a
        return reference_policy(hand,target,history,player,rng)

    return play(initial,local_swap,Random(seed+10_000_000),True,1)


def frozen_action_swap_trace(initial, trace, site):
    """EXTERNAL mechanical counterfactual with every later action frozen.

    This is not a playable strategy. Physical moves are unchanged in total;
    moving the two obsolete cards between rounds preserves every target.
    """
    r,seat,a,b=site
    changed=[]
    target=1
    for i,(_,moves,_) in enumerate(trace):
        new=list(moves)
        for j,(p,v) in enumerate(new):
            if p==seat and i==r:
                assert v==a
                new[j]=(p,b)
            elif p==seat and i==r+1:
                assert v==b
                new[j]=(p,a)
        before=target
        target=advance(before,(v for _,v in new))
        changed.append((before,tuple(new),target))
        assert changed[-1][2]==trace[i][2], ("obsolete-swap target theorem failed",site,i)
    assert (independent_replay(initial,changed)>10)==(trace[-1][2]>10)
    return tuple(changed)


def recognized_model_invalidation(exc):
    """A changed opening need not be supported by an incumbent's posterior."""
    message=str(exc).lower()
    return any(x in message for x in (
        "posterior", "observed transcript impossible", "likelihood",
        "hypothetical hands", "prior play incompatible",
        "own publicly attributed opening contradicts"))

def cohort(players,start,count,audit=16):
    if players not in (4,5,6) or count < 1:
        raise ValueError("invalid count or cohort size")
    policy=reference(players)
    stats=Counter()
    windows=Counter()
    first={}
    paired_base=[]
    paired_swap=[]
    for k in range(count):
        seed=start+k
        initial=deal(players,Random(seed))
        original,trace=play(initial,policy,Random(seed+10_000_000),True,1)
        if original:
            stats["baseline_wins"]+=1
        if k<audit:
            assert (independent_replay(initial,trace)>10)==original
            assert sorted(map(len,initial)) == (
                [7,7,8,8] if players==4 else [30//players]*players)
            assert all(tuple(p for p,_ in row)==tuple(range(players))
                       if i < 7 else tuple(p for p,_ in row)==(0,1)
                       for i,(_,row,_) in enumerate(trace))
        physical,eligible,examples=candidates(initial,trace)
        stats.update(physical)
        for key,value in examples.items():
            first.setdefault(key,(seed,value))
        if physical["any_obsolete_pair_windows"]:
            windows["deals_with_any_private_pair"]+=1
        if physical["one_two_inventory_windows"]:
            windows["deals_with_private_one_two"]+=1
        if eligible:
            windows["deals_with_scheduled_obsolete_pair"]+=1
            site=eligible[0]  # fixed earliest retrospective site, no cherry-picking
            frozen=frozen_action_swap_trace(initial,trace,site)
            assert frozen!=trace
            windows["frozen_action_swaps_verified"]+=1
            try:
                win2,trace2=swapped_run(initial,policy,site,seed)
            except AssertionError as exc:
                if not recognized_model_invalidation(exc):
                    raise
                windows["changed_opening_model_rejected"]+=1
                first.setdefault("model_rejected",(seed,site,str(exc)[:170]))
                continue
            windows["reactive_replays_completed"]+=1
            assert trace2[:site[0]]==trace[:site[0]]
            if k<audit:
                assert (independent_replay(initial,trace2)>10)==win2
            r,seat,a,b=site
            assert dict(trace2[r][1])[seat]==b
            assert trace2[r][0]==trace[r][0]
            # Swapped values are already obsolete, so IMMEDIATE progress is
            # exactly unchanged, before teammates observe the first switch.
            assert trace2[r][2]==trace[r][2]
            if len(trace2)>r+1:
                assert dict(trace2[r+1][1])[seat]==a
                if trace2[r+1][2]!=trace[r+1][2]:
                    windows["changed_next_round_progress"]+=1
                    first.setdefault("progress_change",(seed,site))
                if dict(trace2[r+1][1])!=dict(trace[r+1][1])|{seat:a}:
                    # For the comparison, replace the focal original value.
                    other_base={p:v for p,v in trace[r+1][1] if p!=seat}
                    other_new={p:v for p,v in trace2[r+1][1] if p!=seat}
                    if other_base!=other_new:
                        windows["other_seat_response_changed"]+=1
                        first.setdefault("teammate_response",(seed,site))
            paired_base.append(int(original))
            paired_swap.append(int(win2))
            if win2 and not original:
                first.setdefault("rescue",(seed,site))
            if original and not win2:
                first.setdefault("regression",(seed,site))
    print("TIMING_CAPACITY",players,start,count,
          "reference",type(policy).__name__,
          "baseline_wins",stats["baseline_wins"],
          "physical",dict(stats),
          "deal_counts",dict(windows),
          "first",first,flush=True)
    if paired_base:
        r,l,d,h=paired(paired_swap,paired_base)
        print("RETROSPECTIVE_SWAP",players,start,count,
              "completed",len(paired_base),"base_wins",sum(paired_base),
              "swapped_wins",sum(paired_swap),
              "rescues",r,"regressions",l,
              "delta_pp_among_completed_replays",round(d,6),
              "half95_pp_among_completed_replays",round(h,6),flush=True)
    else:
        print("RETROSPECTIVE_SWAP",players,start,count,
              "completed",0,"NO_REACTIVE_COUNTERFACTUAL_COMPLETED",flush=True)
    return stats,windows


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=16)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
