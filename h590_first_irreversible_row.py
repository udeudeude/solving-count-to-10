"""H590: offline minimum simultaneous intervention at FIRST irreversible row.

For H589-confirmed reachable yet actually lost H588 corrected histories, identify
the earliest suffix with no possible omniscient win. Enumerate how many players'
SAME-ROW actions need changing to preserve perfect-information reachability.
Absolutely no live playing policy reads opponents' private hands.
"""
import argparse
import json
from itertools import combinations, product
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h588_self_occlusion_guard import H588Guard, residual, first_change_certificate
from h589_exact_private_failure_oracle import advance, exact_suffix, independent_witness


def replace_row(stock, new_row):
    out = [list(h) for h in stock]
    for seat, v in enumerate(new_row):
        if v not in out[seat]:
            raise AssertionError(("unowned physical card", seat, v))
        out[seat].remove(v)
    return out


def minimum_changed_seats(original, prefix, actual_row, rounds_left):
    """Exhaustive minimum Hamming distance to an immediately viable row."""
    before = prefix[-1][2] if prefix else 1
    stock = residual(original, prefix)
    actual = tuple(v for seat,v in actual_row)
    assert tuple(seat for seat,v in actual_row) == tuple(range(len(stock)))
    n = len(stock)
    inspected = 0
    for distance in range(n+1):
        for subset in combinations(range(n),distance):
            options = [tuple(sorted(set(stock[seat]) - {actual[seat]}))
                       for seat in subset]
            for alternatives in product(*options):
                row = list(actual)
                for seat,v in zip(subset,alternatives):
                    row[seat] = v
                row = tuple(row)
                if len(prefix)+1 > rounds_left:
                    raise AssertionError("invalid total round limit")
                new_target = advance(before,row)
                rest = replace_row(stock,row)
                t_remain=rounds_left-len(prefix)-1
                suffix = exact_suffix(rest,new_target,t_remain)
                inspected += 1
                if suffix is not None:
                    full = list(prefix)
                    full.append((before,tuple(enumerate(row)),new_target))
                    winning_history = independent_witness(original, tuple(full), suffix)
                    return dict(minimum_changed_seats=distance,
                        changed_seats=list(subset),
                        original_actual_row=list(actual),
                        repaired_row=list(row),
                        target_before=before, target_after_repaired=new_target,
                        remaining_mathematical_rows=[list(r) for r in suffix],
                        reconstructed_winner_len=len(winning_history),
                        combinations_checked=inspected)
    return None


def investigate(players, seed, mode):
    limit={4:7,5:6,6:5}[players]
    original=deal(players,Random(seed))
    base_won,base=play(original,champion_standard(players),
                            Random(seed+10_000_000),trace=True)
    guard=H588Guard(players,mode)
    actual_won,hist=play(original,guard,
                            Random(seed+10_000_000),trace=True)
    first, changed=first_change_certificate(original,base,hist)
    assert first is not None and changed and not base_won and not actual_won
    assert len(hist)==limit
    viable_after_first = exact_suffix(
        residual(original,hist[:first+1]),hist[first][2],limit-first-1)
    assert viable_after_first is not None
    for j in range(first+1,len(hist)):
        before_prefix=hist[:j]
        before_rows=limit-len(before_prefix)
        prior_witness=exact_suffix(
             residual(original,before_prefix),hist[j][0],before_rows)
        assert prior_witness is not None, ("already impossible before tested row",j)
        next_witness=exact_suffix(
             residual(original,hist[:j+1]),hist[j][2],limit-j-1)
        if next_witness is not None:
            continue
        result=minimum_changed_seats(original,before_prefix,hist[j][1],limit)
        assert result is not None and result["minimum_changed_seats"]>=1
        output=dict(experiment="H590",players=players,seed=seed,mode=mode,
            first_H588_certified_divergence_round=first+1,
            first_irreversible_guard_round=j+1,
            baseline_wins=base_won,guard_wins=actual_won,
            guard_posterior_fallbacks=guard.fallbacks,
            mathematical_rescue_before_irreversible_round=True,
            exact_causal_row_repair=result,
            disclaimer="Offline full-hand diagnostic, not a legal private-hand strategy")
        print("H590_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
        return output
    raise AssertionError("lost history never becomes impossible")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--players",type=int,required=True)
    ap.add_argument("--seed",type=int,required=True)
    ap.add_argument("--mode",choices=("bridge","shelter"),required=True)
    a=ap.parse_args()
    investigate(a.players,a.seed,a.mode)
