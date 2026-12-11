"""H469 independent archival/tamper and physical replay audit of frozen H467.

H467 source H467_COMPLETE JSON is preserved verbatim in the archive.
This checker reads it independently, verifies binary original-game flags,
then reconstructs all 600 original 30-card physical games from frozen
seeds and replays their public attributable moves. Own-hand-only policy
signatures are unchanged. The auditor never supplies hidden opponent
hands to either live policy; actual deals are for OUTCOME VERIFICATION ONLY.
"""
import argparse
import copy
import json
import math
from collections import Counter
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h384_early_slot_coherent_four import H384CoherentFour, h384_plan
from h467_exact_global_four import H467ExactFour, exact_global_four

ARCHIVE = Path(__file__).with_name("H469_CAPTURED_H467_ORIGINAL_RECORDS.json")
STARTS = (20407840000, 20407841000)
JOBS = (149717272067, 149717271977)


def validate_archive(archive):
    assert archive["source_run_id"] == 48705313135
    assert archive["source_commit"] == "651fd0d956e9635bc6fb4b56fb92cc05cf09c362"
    blocks = archive["blocks"]
    assert len(blocks) == 2
    assert tuple(b["start"] for b in blocks) == STARTS
    assert tuple(b["source_job_id"] for b in blocks) == JOBS
    for b in blocks:
        assert b["games"] == 300 and b["players"] == 4
        assert b["standard_original"] and b["full_independent_physical_replay"]
        assert b["source_run_id"] == archive["source_run_id"]
        assert b["experiment"] == "H467"
        flags = {name: bytes.fromhex(b["flags_hex"][name])
                 for name in ("H384", "H467")}
        changed = bytes.fromhex(b["changed_hex"])
        assert len(flags["H384"]) == len(flags["H467"]) == len(changed) == 300
        assert all(x in (0, 1) for arr in (*flags.values(), changed) for x in arr)
        assert sum(flags["H384"]) == b["wins"]["H384"]
        assert sum(flags["H467"]) == b["wins"]["H467"]
        assert sum(changed) == b["changed_games"]
        r = sum(y and not x for x,y in zip(flags["H384"], flags["H467"]))
        l = sum(x and not y for x,y in zip(flags["H384"], flags["H467"]))
        assert (r,l,r-l) == (b["paired"]["rescues"], b["paired"]["regressions"], b["paired"]["net"])
        from math import comb
        m = r + l
        p = min(1.0, 2*sum(comb(m,i) for i in range(min(r,l)+1))/2**m) if m else 1.0
        assert b["paired"]["exact_two_sided_p"] == p
        assert sum(int(x != y) for x,y in zip(flags["H384"],flags["H467"])) <= sum(changed)
        assert 0 <= b["strict_posterior_improvement_positions"] <= 300
        assert b["expected_additional_wins"] >= 0
    return blocks


def tamper_tests(doc):
    """A separate archival adversary: mutate fields and DEMAND rejection."""
    mutations = [
        lambda x: x["blocks"][0]["flags_hex"].__setitem__(
            "H384", "00" + x["blocks"][0]["flags_hex"]["H384"][2:]),
        lambda x: x["blocks"][0].__setitem__("changed_games", 1),
        lambda x: x["blocks"][1]["paired"].__setitem__("net", 1),
        lambda x: x["blocks"][1].__setitem__("source_job_id", 42),
    ]
    # Seed 20407840000 genuinely won, so switching its H384 flag 01->00 is a corruption.
    assert doc["blocks"][0]["flags_hex"]["H384"][:2] == "01"
    for mutate in mutations:
        bad = copy.deepcopy(doc)
        mutate(bad)
        try:
            validate_archive(bad)
        except (AssertionError, KeyError, ValueError):
            continue
        raise AssertionError("deliberate archival tampering was undetected")


def remaining_after(hands, public):
    cards = [list(h) for h in hands]
    for _t,moves,_after in public:
        for seat,value in moves:
            cards[seat].remove(value)
    return tuple(tuple(sorted(h)) for h in cards)


def audit_block(b):
    start = b["start"]
    flags = {name:bytes.fromhex(b["flags_hex"][name])
             for name in ("H384", "H467")}
    change_bits = bytes.fromhex(b["changed_hex"])
    found_gain = []
    expected_gain = 0.0
    table_peak = 0
    tally = Counter()
    for i in range(300):
        seed = start+i
        hands = deal(4, Random(seed))
        assert tuple(map(len,hands)) == (8,8,7,7)
        assert Counter(v for h in hands for v in h) == Counter({r:3 for r in range(1,11)})
        got = {}
        for name,policy in (("H384",H384CoherentFour("bayes")),("H467",H467ExactFour())):
            won,history = play(hands,policy,Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
            assert int(won) == flags[name][i], (seed,name,"outcome mismatch")
            assert (independent_replay(hands,history)>10) == won, (seed,name,"physical replay")
            assert len(history) <= 7
            assert all(tuple(seat for seat,_rank in moves) == (0,1,2,3)
                       for _t,moves,_a in history)
            if not won: assert len(history) == 7
            got[name] = history
        old, new = got["H384"], got["H467"]
        assert old[:6] == new[:6], (seed,"modified forbidden early play")
        assert int(old != new) == change_bits[i], (seed,"changed history bit mismatch")
        if len(old)==7:
            chosen,stats = exact_global_four(old[:6])
            h384_table, reference = h384_plan(old[:6])
            assert (stats["worlds"],stats["mass"],stats["incumbent"]) == tuple(reference)
            assert stats["global_best"] >= stats["incumbent"]
            table_peak = max(table_peak,stats["possible_seat1_tables"])
            expected_gain += stats["exact_expected_gain"]
            if stats["global_best"] > stats["incumbent"]:
                own = remaining_after(hands, old[:6])
                changes = []
                for seat in (0,1):
                    for hand in h384_table[seat]:
                        if chosen[seat][hand] != h384_table[seat][hand]:
                            changes.append((seat, hand, h384_table[seat][hand],
                                            chosen[seat][hand]))
                assert changes and old == new, (seed,"observed altered trace")
                realized_changed = any(
                    chosen[seat][own[seat]] != h384_table[seat][own[seat]]
                    for seat in (0,1))
                assert not realized_changed, (seed,"gain on actual hand")
                found_gain.append({
                    "seed":seed,
                    "posterior_score_increase":stats["global_best"]-stats["incumbent"],
                    "posterior_mass":stats["mass"],
                    "worlds":stats["worlds"],
                    "actual_private_residual":own,
                    "modified_counterfactual_hand_types":changes,
                    "original_outcome":bool(flags["H384"][i])
                })
        tally["games"] += 1
        tally["champion_wins"] += flags["H384"][i]
        tally["challenger_wins"] += flags["H467"][i]
        tally["changed_games"] += change_bits[i]
    assert tally["champion_wins"] == b["wins"]["H384"]
    assert tally["challenger_wins"] == b["wins"]["H467"]
    assert tally["changed_games"] == b["changed_games"]
    assert len(found_gain) == b["strict_posterior_improvement_positions"]
    assert math.isclose(expected_gain,b["expected_additional_wins"],abs_tol=1e-12)
    assert table_peak == b["max_enumerated_seat1_tables"]
    if b["witnesses"].get("strict_posterior_gain"):
        assert found_gain[0]["seed"] == b["witnesses"]["strict_posterior_gain"]
    return {"start":start,**tally,"positive_gain_positions":len(found_gain),
            "expected_additional_wins":expected_gain,
            "counterfactual_gain_witnesses":found_gain}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--start",type=int,choices=STARTS,default=None)
    parser.add_argument("--archive-only",action="store_true")
    a=parser.parse_args()
    doc=json.loads(ARCHIVE.read_text())
    blocks=validate_archive(doc)
    tamper_tests(doc)
    print("H469_ARCHIVE_AND_TAMPER_PASS source_jobs",JOBS,flush=True)
    if not a.archive_only:
        for b in blocks:
            if a.start is None or b["start"] == a.start:
                print("H469_INDEPENDENT_PHYSICAL_PASS "+json.dumps(
                    audit_block(b),sort_keys=True),flush=True)


if __name__ == "__main__":
    main()
