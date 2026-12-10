"""H370: rank extinction clock from attributable public actions, no hidden information."""
from collections import Counter
from random import Random
import json
from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay

STARTS = {4: 20243660000, 5: 20253660000, 6: 20263660000}
ROUNDS = {4: 7, 5: 6, 6: 5}

def public_deaths(history):
    """Each first-time rank extinction from public spent-card counts alone."""
    spent = Counter()
    events = []
    for index, (before, moves, after) in enumerate(history, 1):
        new = Counter(value for _seat, value in moves)
        prior = spent.copy()
        spent.update(new)
        newly = (r for r in range(after, 11)
                 if prior[r] < 3 and spent[r] == 3) if after <= 10 else ()
        for r in newly:
            assert 1 <= new[r] <= 3 and prior[r] + new[r] == 3
            events.append({"round": index, "rank": r, "before_target": before,
                           "after_target": after, "previously_public": prior[r],
                           "played_in_fatal_round": new[r],
                           "kind": ("premature_future" if r > before
                                    else "current_target_collision")})
    return events

def audit(players, offset=0, count=100):
    assert players in STARTS and offset in (0, 10000) and count == 100
    cutoff = ROUNDS[players] - 2
    tallies = Counter()
    witnesses = {}
    for j in range(count):
        seed = STARTS[players] + offset + j
        physical = deal(players, Random(seed))
        win, history = play(physical, champion_standard(players),
                            Random(seed + 7500000), trace=True,
                            cards_per_turn=1)
        assert (independent_replay(physical, history) > 10) == win
        assert len(history) <= ROUNDS[players]
        if not win:
            assert len(history) == ROUNDS[players]
        exposures = Counter(value for _before, moves, _after in history
                            for _seat, value in moves)
        for r in range(1, 11):
            assert sum(hand.count(r) for hand in physical) == 3
            assert 0 <= exposures[r] <= 3
        events = public_deaths(history)
        tallies["games"] += 1
        tallies["actual_wins"] += win
        if win:
            assert not events, (seed, events)
            continue
        if not events:
            tallies["loss_no_rank_extinction_by_game_end"] += 1
            witnesses.setdefault("no_death", seed)
            continue
        first_round = events[0]["round"]
        first_events = [e for e in events if e["round"] == first_round]
        scope = "early" if first_round <= cutoff else "late"
        tallies["loss_irrecoverably_dead_at_two_round_cutoff" if scope == "early"
                else "loss_first_death_during_final_two_rounds"] += 1
        tallies["first_death_multiple_ranks_same_round"] += len(first_events) > 1
        representative = min(first_events, key=lambda e: e["rank"])
        tallies["representative_%s_rank_%d" % (scope, representative["rank"])] += 1
        tallies["representative_%s_spend_%d" % (scope, representative["played_in_fatal_round"])] += 1
        tallies["representative_%s_%s" % (scope, representative["kind"])] += 1
        for e in first_events:
            tallies["all_first_row_%s_deaths_rank_%d" % (scope, e["rank"])] += 1
            tallies["all_first_row_%s_deaths_spend_%d" % (scope, e["played_in_fatal_round"])] += 1
        witness = {"seed": seed, "fatal_round": first_round,
                   "first_fatal_events": first_events,
                   "public_target_sequence": [row[2] for row in history],
                   "public_fatal_row": list(history[first_round-1][1])}
        witnesses.setdefault(scope, witness)
        if (scope == "early" and representative["kind"] == "premature_future"
                and representative["played_in_fatal_round"] == 1):
            witnesses.setdefault("early_singleton_future", witness)
    assert (tallies["actual_wins"]
            + tallies["loss_irrecoverably_dead_at_two_round_cutoff"]
            + tallies["loss_first_death_during_final_two_rounds"]
            + tallies["loss_no_rank_extinction_by_game_end"]) == count
    return {"players": players, "start": STARTS[players] + offset,
            "cutoff_rounds": cutoff, "stats": dict(sorted(tallies.items())),
            "first_witnesses": witnesses,
            "caveat": "public-only diagnostic of existing champions, not a new policy"}

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--offset", required=True, type=int, choices=(0, 10000))
    args = p.parse_args()
    for n in (4, 5, 6):
        print(json.dumps(audit(n, args.offset), sort_keys=True), flush=True)
