"""Frozen skeptical confirmation of the training-selected six-player parity policy.

No parameter search or retuning here. The candidate parity_055 was the best
of 13 finalists on *separate* second-stage training (66100000..66102499).
Previous two 10,000-deal held-out cohorts (66200000 and 66300000) yielded
+14 and +21 wins versus final-round reservation. Confirm on fresh
20,000-deal cohorts 66600000 and 66700000 before champion promotion.

Run: python -u confirm_parity.py
"""
from random import Random
from game import deal, play
from endgame_parity import old_six, build_candidates, paired, cohort
from final_round_reservation import independent_replay


def frozen_candidate(base):
    chosen = build_candidates(base)["parity_055"]
    signature = (chosen.owner, chosen.singleton, chosen.pair, chosen.triple,
                 chosen.target, chosen.obsolete, chosen.gap, chosen.purge,
                 chosen.thin, chosen.threshold)
    assert signature == (12, -8, -8, 4, 0, 4, 0, 8, 16, 5), signature
    return chosen


def run():
    old = old_six()
    new = frozen_candidate(old)
    # Independence control: the owner-only candidate is EXACTLY the same
    # as the previously verified final-round-reservation champion.
    same = build_candidates(old)["parity_054"]
    for seed in range(68000000, 68001000):
        hands = deal(6, Random(seed))
        assert play(hands, old) == play(hands, same)
    print("CONTROL: owner-only exactly matches incumbent on 1000 separate deals",
          flush=True)
    all_old = bytearray()
    all_new = bytearray()
    for start in (66600000, 66700000):
        n = 20000
        obs = cohort(6, start, n, {"old": old, "new": new}, audit=100)
        prior, altered = obs["old"], obs["new"]
        all_old.extend(prior)
        all_new.extend(altered)
        rescue, regress, delta, half = paired(altered, prior)
        bad = next((start+i for i,(a,b) in enumerate(zip(altered,prior))
                    if not a and b), None)
        print("UNTOUCHED", start, "N", n,
              "old", sum(prior), "new", sum(altered),
              "paired_gain_pp", round(delta,4),
              "95%_half_pp", round(half,4),
              "rescues", rescue, "regressions", regress,
              "counterexample", bad, flush=True)
    rescue, regress, delta, half = paired(all_new, all_old)
    print("COMBINED_CONFIRMATION", "N", len(all_old),
          "old", sum(all_old), "new", sum(all_new),
          "paired_gain_pp", round(delta,4),
          "95%_interval_pp", round(delta-half,4), round(delta+half,4),
          "rescues", rescue, "regressions", regress, flush=True)
    print("COMPLETE FROZEN skeptical confirmation", flush=True)


if __name__ == "__main__":
    run()
