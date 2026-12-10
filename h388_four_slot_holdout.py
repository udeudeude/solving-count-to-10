"""H388 frozen independent 2x3000 FOUR STANDARD championship holdout.

Do not tune H384 on these seeds. Every action is determined by unchanged
private-hand/public-history strategies. Full hands used only OFFLINE to deal and
audit the original physical game, never passed to a player policy.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h384_early_slot_coherent_four import H384CoherentFour, h384_plan, residual
from standard_champions import champion_standard, pre_h395_four

STARTS = (20402600000, 20402650000)
GAMES = 3000


def paired(candidate, baseline):
    if len(candidate) != len(baseline) or len(candidate) < 2:
        raise ValueError("two equal nonempty original-deal flag arrays required")
    n = len(candidate)
    rescue = sum(int(a == 1 and b == 0) for a, b in zip(candidate, baseline))
    regression = sum(int(a == 0 and b == 1) for a, b in zip(candidate, baseline))
    delta = (rescue - regression) / n
    variance = ((rescue + regression)/n - delta*delta) * n / (n-1)
    discordant = rescue + regression
    p = (min(1., 2*sum(comb(discordant,k) for k in
         range(min(rescue, regression)+1)) / 2**discordant)
         if discordant else 1.)
    return dict(rescues=rescue, regressions=regression,
                delta_pp=100*delta,
                approx_half95_pp=196*max(0., variance/n)**0.5,
                exact_p_two_sided=p)


def cohort(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("H388 holdout permits only frozen blocks, audit and counts")
    baseline, candidate = pre_h395_four(), H384CoherentFour("bayes")
    old_flags, new_flags = bytearray(games), bytearray(games)
    changes = Counter()
    first = {}
    for i in range(games):
        seed = start + i
        original = deal(4, Random(seed))
        assert tuple(map(len, original)) == (8, 8, 7, 7)
        assert Counter(v for h in original for v in h) == Counter({
            v: 3 for v in range(1,11)})
        old_win, old = play(original, baseline, Random(seed+10000000),
                            cards_per_turn=1, trace=True)
        new_win, new = play(original, candidate, Random(seed+10000000),
                            cards_per_turn=1, trace=True)
        old_flags[i], new_flags[i] = int(old_win), int(new_win)
        assert old[:min(5,len(old))] == new[:min(5,len(new))]
        for won, trace in ((old_win,old),(new_win,new)):
            assert len(trace) <= 7
            if not won:
                assert len(trace) == 7
            assert all(tuple(seat for seat,_ in moves) == (0,1,2,3)
                       for _t,moves,_u in trace)
            if i < audit:
                assert (independent_replay(original,trace)>10) == won
        changed = (old[:6] != new[:6])
        changes["first_six_changed"] += int(changed)
        if changed:
            # The private two-slot certificate proves this preexisting
            # H262 position cannot succeed without changing the forced action.
            assert not old_win, ("certificate changed an old winner", seed)
            first.setdefault("first_earlier_prefix_change", seed)
        if not changed and old != new:
            changes["different_final_on_same_prefix"] += 1
        if new_win and not old_win:
            changes["rescues_changed_prefix" if changed else
                    "rescues_same_prefix"] += 1
            first.setdefault("first_rescue", seed)
        if old_win and not new_win:
            changes["regressions_changed_prefix" if changed else
                    "regressions_same_prefix"] += 1
            first.setdefault("first_regression", seed)
        if len(new) >= 6 and new[5][2] <= 10:
            remainder = residual(original, new[:6])
            tables, info = h384_plan(tuple(new[:6]))
            assert 0 < info[0] and info[1] > 0 and 0 <= info[2] <= info[1]
            for seat in (0,1):
                assert remainder[seat] in tables[seat]
            changes["correct_original_posterior_supported"] += 1
        if (i+1)%250 == 0:
            print("H388_PROGRESS", start, i+1, flush=True)
    result = {
        "experiment":"H388", "players":4,"start":start,"games":games,
        "original_deck_and_seven_full_rounds_verified":True,
        "all_original_physical_games_independently_replayed":audit==games,
        "qualified":{"wins":sum(old_flags),"flags_hex":bytes(old_flags).hex()},
        "candidate":{"wins":sum(new_flags),"flags_hex":bytes(new_flags).hex(),
                     "paired_vs_H262":paired(new_flags,old_flags)},
        "mechanism":dict(changes), "first_witnesses":first,
        "holdout_status":"FROZEN untouched championship confirmation; no tuning after outcomes"
    }
    print("H388_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=GAMES)
    ap.add_argument("--audit",type=int,default=GAMES)
    args = ap.parse_args()
    cohort(args.start,args.games,args.audit)
