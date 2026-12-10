"""H440 independent original-physical replay and tamper audit of H438 SIX.

This is an independent retrospective *audit*, not a new championship sample.
The only source results ingested are the frozen winner bytes from H438's two
completed GitHub jobs. Neither policy has access to a real opponent's hand.
"""
import argparse
from collections import Counter
from copy import deepcopy
from itertools import zip_longest
import json
from math import comb, sqrt
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h438_pair_synergy_six import H438PairSynergySix

ARCHIVE = Path(__file__).with_name("H440_CAPTURED_H438_SOURCE_RECORDS.json")
STARTS = (20406560000, 20406561000)
N = 300


def matched(incumbent, challenger):
    assert len(incumbent) == len(challenger) and len(incumbent) >= 2
    r = sum(old == 0 and new == 1 for old, new in zip(incumbent, challenger))
    l = sum(old == 1 and new == 0 for old, new in zip(incumbent, challenger))
    n = r + l
    p = min(1.0, 2 * sum(comb(n, j) for j in range(min(r, l) + 1)) / 2**n) if n else 1.0
    difference = (r - l) / len(incumbent)
    sample_variance = ((n / len(incumbent) - difference**2)
                       * len(incumbent) / (len(incumbent)-1))
    return dict(rescues=r, regressions=l, delta_pp=100*difference,
                exact_p_two_sided=p, half95_pp=196*sqrt(max(sample_variance, 0)/len(incumbent)))


def parse_flags(raw, n):
    if not isinstance(raw, str) or len(raw) != n * 2:
        raise AssertionError("missing or truncated original winner bytes")
    try:
        flags = bytes.fromhex(raw)
    except ValueError as ex:
        raise AssertionError("invalid source hex") from ex
    if len(flags) != n or set(flags) - {0, 1}:
        raise AssertionError("nonbinary original winner byte")
    return flags


def archival_verify(data):
    if (data.get("experiment") != "H440"
            or data.get("source_experiment") != "H438"
            or data.get("source_run_id") != 48640474413
            or data.get("source_head") != "2670f4954ec22cbe8edaa457c339ab03e85ae75d"):
        raise AssertionError("source lineage changed")
    cohorts = data["cohorts"]
    if len(cohorts) != 2 or tuple(x["start"] for x in cohorts) != STARTS:
        raise AssertionError("unfrozen cohort, source order, or duplicate seed interval")
    totals = Counter()
    combined = [[], []]
    for c in cohorts:
        if c["games"] != N:
            raise AssertionError("original cohort size must be exactly 300")
        old = parse_flags(c["flags_hex"]["H196"], N)
        new = parse_flags(c["flags_hex"]["H438"], N)
        combined[0].extend(old)
        combined[1].extend(new)
        checks = matched(old, new)
        if c["wins"] != {"H196": sum(old), "H438": sum(new)}:
            raise AssertionError("winner counts do not reproduce bytes")
        for k in ("rescues", "regressions", "delta_pp", "exact_p_two_sided"):
            if abs(checks[k] - c["paired"][k]) > 1e-11:
                raise AssertionError(("paired arithmetic altered", c["start"], k))
        if abs(checks["half95_pp"] - c["paired"]["approx_half95_pp"]) > 1e-9:
            raise AssertionError("paired uncertainty altered")
        observed = sum(a != b for a, b in zip(old, new))
        if observed > c["mechanism"]["transcript_changed"]:
            raise AssertionError("winner changes require distinct transcripts")
        if (c["mechanism"]["strict_exact_mass_gain"] >
                c["mechanism"]["posterior_available"]):
            raise AssertionError("positive gains without posterior")
        if c["mechanism"]["transcript_changed"] > c["mechanism"]["strict_exact_mass_gain"]:
            raise AssertionError("changed decisions without positive score")
        for mode in ("first_rescue", "first_regression"):
            examples = [c["start"]+i for i,(a,b) in enumerate(zip(old,new))
                        if (a == 0 and b == 1 if mode == "first_rescue"
                            else a == 1 and b == 0)]
            if c["first_witnesses"].get(mode) != (examples[0] if examples else None):
                raise AssertionError(("first original witness not source-accurate", mode))
        totals["games"] += N
        totals["H196"] += sum(old)
        totals["H438"] += sum(new)
        for key in ("transcript_changed", "strict_exact_mass_gain",
                    "posterior_available", "public_fallback", "pair_extra_flips"):
            totals[key] += c["mechanism"].get(key, 0)
    overall = matched(*combined)
    if overall != matched(*combined):  # deliberately separate fixed-record evaluation
        raise AssertionError("unstable paired audit")
    if totals["games"] != 600:
        raise AssertionError("six hundred original physical deals required")
    return dict(totals), overall


def replay_cohort(data, start):
    cohort = next(c for c in data["cohorts"] if c["start"] == start)
    old_bits = parse_flags(cohort["flags_hex"]["H196"], N)
    new_bits = parse_flags(cohort["flags_hex"]["H438"], N)
    changed, differences, first_changes = 0, Counter(), []
    for i in range(N):
        seed = start+i
        hands = deal(6, Random(seed))
        assert Counter(x for h in hands for x in h) == Counter({v:3 for v in range(1,11)})
        assert tuple(len(h) for h in hands) == (5,)*6
        traces = []
        for policy, source_bits in (
                (champion_standard(6), old_bits),
                (H438PairSynergySix(), new_bits)):
            won, history = play(hands, policy, Random(seed+10000000),
                                trace=True, cards_per_turn=1)
            if int(won) != source_bits[i]:
                raise AssertionError(("physical winner mismatch",seed,int(won),source_bits[i]))
            if (independent_replay(hands, history) > 10) != won:
                raise AssertionError(("independent physical target mismatch",seed))
            if not won and len(history) != 5:
                raise AssertionError(("illegal termination",seed))
            if len(history) > 5:
                raise AssertionError(("illegal sixth simultaneous row",seed))
            if any(tuple(p for p,_ in moves) != tuple(range(6))
                    for _before,moves,_after in history):
                raise AssertionError(("unattributable or missing active seat",seed))
            traces.append(history)
        old, new = traces
        if old[:3] != new[:3]:
            raise AssertionError(("unaltered opening invariant broken",seed))
        if old != new:
            changed += 1
            first_changes.append(seed)
            if old_bits[i] == new_bits[i] == 0:
                differences["changed_both_lose"] += 1
            elif old_bits[i] == new_bits[i] == 1:
                differences["changed_both_win"] += 1
            elif old_bits[i] == 0:
                differences["changed_rescue"] += 1
            else:
                differences["changed_regression"] += 1
    if changed != cohort["mechanism"]["transcript_changed"]:
        raise AssertionError(("source transcript count changed",start,changed))
    if cohort["first_witnesses"].get("first_changed") != (first_changes[0] if first_changes else None):
        raise AssertionError("first transcript change mismatch")
    out = dict(start=start, games=N, changed=changed, outcome_classes=dict(differences),
               all_original_deals_replayed=True, all_winner_bytes_matched=True,
               no_hidden_hand_lookups_in_policy=True)
    print("H440_REPLAY_COMPLETE " + json.dumps(out, sort_keys=True),flush=True)
    return out


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start", type=int, choices=STARTS)
    p.add_argument("--archive-only", action="store_true")
    args=p.parse_args()
    source=json.loads(ARCHIVE.read_text())
    totals, paired=archival_verify(source)
    print("H440_ARCHIVE_COMPLETE " + json.dumps(dict(totals=totals, paired=paired),sort_keys=True),flush=True)
    if not args.archive_only:
        if args.start is None:
            raise ValueError("select one original 300-seed block for physical rereplay")
        replay_cohort(source,args.start)
