"""H372: offline one-seat counterfactual repairs of first public rank deaths.

No action here is a playable policy: full private hands are used only AFTER
replaying an actual champion game, to enumerate what a single seat *could*
have chosen from its own hand. Others' already-made simultaneous moves are fixed.
"""
from collections import Counter
from random import Random
import json

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h370_public_extinction_clock import public_deaths

STARTS = {4: 20243660000, 5: 20253660000, 6: 20263660000}
ROUNDS = {4: 7, 5: 6, 6: 5}
EXPECTED_EARLY = {4: (12, 12), 5: (24, 22), 6: (52, 57)}


def independent_row(before, moves, previous):
    """Independent rank-count and first-death recomputation for one full row."""
    counts = Counter(rank for _seat, rank in moves)
    target = before
    while target <= 10 and counts[target] == 1:
        target += 1
    newly_dead = tuple(rank for rank in range(target, 11)
                       if previous[rank] < 3 and previous[rank] + counts[rank] == 3)
    return target, newly_dead


def private_certified_filler(own_hand, before, previous, rank):
    """PUBLIC+OWN safety of this card against *its own* same-row extinction.

    Obsolete ranks are never again required. If at least two copies of this
    rank are currently in the acting player's hand and at most one was
    publicly played, at most one other player can have this rank, hence this
    single play cannot spend all three original copies in the current row.
    This is an invariant, not a prediction about other seats' choices.
    """
    return rank < before or (own_hand.count(rank) >= 2 and previous[rank] <= 1)


def reconstruct_before_row(physical, history, index):
    """Full hands are visible solely to the OFFLINE auditor, never to policy."""
    hands = [list(hand) for hand in physical]
    previous = Counter()
    for _before, row, _after in history[:index]:
        for seat, rank in row:
            assert rank in hands[seat]
            hands[seat].remove(rank)
            previous[rank] += 1
    return hands, previous


def one_seat_repair(physical, history, first_index):
    """Enumerate all legal one-seat changes to cards that caused first death."""
    before, moves, after = history[first_index]
    hands, previous = reconstruct_before_row(physical, history, first_index)
    original_after, original_deaths = independent_row(before, moves, previous)
    assert original_after == after and original_deaths
    suspects = [(seat, rank) for seat, rank in moves if rank in original_deaths]
    assert suspects
    candidates = []
    for seat, original in suspects:
        assert original in hands[seat]
        for alternative in sorted(set(hands[seat]) - {original}):
            new_moves = tuple((s, alternative if s == seat else r) for s, r in moves)
            new_after, new_dead = independent_row(before, new_moves, previous)
            candidates.append({
                "seat": seat, "original": original, "alternative": alternative,
                "after": new_after, "dead": new_dead,
                "avoids_all_deaths": not new_dead,
                "no_progress_loss": new_after >= after,
                "certified_filler": private_certified_filler(
                    tuple(hands[seat]), before, previous, alternative),
                "obsolete_filler": alternative < before,
            })
    assert all(c["original"] in original_deaths for c in candidates)
    # The first-death-row condition guarantees these are the first uncounted
    # necessary-rank deaths. No other rank can have died in prior rows.
    return original_deaths, candidates, previous


def audit(players, offset=0, count=100):
    assert players in STARTS and offset in (0, 10000) and count == 100
    stats = Counter()
    witnesses = {}
    cutoff = ROUNDS[players] - 2
    for k in range(count):
        seed = STARTS[players] + offset + k
        physical = deal(players, Random(seed))
        assert Counter(x for hand in physical for x in hand) == Counter(
            {r: 3 for r in range(1, 11)})
        won, hist = play(physical, champion_standard(players),
                         Random(seed + 7500000), trace=True, cards_per_turn=1)
        assert (independent_replay(physical, hist) > 10) == won
        assert len(hist) <= ROUNDS[players]
        if not won:
            assert len(hist) == ROUNDS[players]
        stats["games"] += 1
        stats["actual_wins"] += int(won)
        deaths = public_deaths(hist)
        if won:
            assert not deaths
            continue
        if not deaths:
            stats["losses_without_public_death"] += 1
            continue
        index = deaths[0]["round"] - 1
        if index >= cutoff:
            stats["first_death_in_final_two_rounds"] += 1
            continue
        stats["early_first_death"] += 1
        original, candidates, previous = one_seat_repair(physical, hist, index)
        assert original == tuple(e["rank"] for e in deaths
                                 if e["round"] == index + 1)
        before, row, after = hist[index]
        representatives = [e for e in deaths if e["round"] == index + 1]
        representative = min(representatives, key=lambda e: e["rank"])
        stats["early_representative_" + representative["kind"]] += 1
        spend = representative["played_in_fatal_round"]
        stats["early_representative_spend_" + str(spend)] += 1
        if len(representatives) > 1:
            stats["early_multiple_simultaneously_dead_ranks"] += 1
        if candidates:
            stats["early_rows_with_some_legal_one_seat_alternative"] += 1

        no_deaths = [c for c in candidates if c["avoids_all_deaths"]]
        preserved = [c for c in no_deaths if c["no_progress_loss"]]
        certified = [c for c in preserved if c["certified_filler"]]
        obsolete = [c for c in preserved if c["obsolete_filler"]]
        for flag, options in [
            ("any_one_seat_rank_repair", no_deaths),
            ("progress_preserving_one_seat_rank_repair", preserved),
            ("own_public_certified_progress_preserving_repair", certified),
            ("obsolete_progress_preserving_repair", obsolete),
        ]:
            if options:
                stats["early_" + flag] += 1
                choice = options[0]
                witnesses.setdefault(flag, {
                    "seed": seed, "round": index + 1,
                    "before_target": before, "actual_after": after,
                    "first_dead_ranks": list(original),
                    "actual_public_row": list(map(list, row)),
                    "changed_seat": choice["seat"],
                    "original_card": choice["original"],
                    "replacement": choice["alternative"],
                    "counterfactual_after": choice["after"],
                    "counterfactual_newly_dead": list(choice["dead"]),
                    "prior_public_counts": dict(sorted(previous.items())),
                })
        if not no_deaths:
            witnesses.setdefault("not_repairable_by_one_seat", {
                "seed": seed, "round": index + 1,
                "first_dead_ranks": list(original), "target": before,
                "actual_public_row": list(map(list, row)),
                "legal_alternatives": len(candidates)})
        is_single_future = (representative["kind"] == "premature_future"
                            and spend == 1)
        if is_single_future:
            stats["early_representative_single_future"] += 1
            reps = [c for c in candidates
                    if c["original"] == representative["rank"]]
            obsoletes = [c for c in reps if c["obsolete_filler"]]
            if obsoletes:
                stats["single_future_with_obsolete_own_card"] += 1
                # Exact ex-post dominance proof: deleting a lone future card
                # that DID NOT count, replacing it with an obsolete card,
                # cannot change after-target or newly kill a required rank.
                for c in obsoletes:
                    assert c["after"] == after
                    assert representative["rank"] not in c["dead"]
                witnesses.setdefault("single_future_obsolete", {
                    "seed": seed, "round": index + 1, "before_target": before,
                    "after_target": after, "original": representative["rank"],
                    "replacement": obsoletes[0]["alternative"],
                    "remaining_deaths": list(obsoletes[0]["dead"])})
            if len(original) == 1:
                stats["single_future_sole_early_death"] += 1
                if obsoletes:
                    assert any(c["avoids_all_deaths"] for c in obsoletes)
                    stats["single_future_sole_death_with_dominating_obsolete"] += 1

    assert stats["early_first_death"] == EXPECTED_EARLY[players][offset // 10000], (
        players, offset, stats["early_first_death"])
    assert (stats["actual_wins"] + stats["early_first_death"]
            + stats["first_death_in_final_two_rounds"]
            + stats["losses_without_public_death"]) == count
    assert (stats["early_representative_spend_1"]
            + stats["early_representative_spend_2"]
            + stats["early_representative_spend_3"]) == stats["early_first_death"]
    assert (stats["early_representative_premature_future"]
            + stats["early_representative_current_target_collision"]
            ) == stats["early_first_death"]
    assert (stats["early_obsolete_progress_preserving_repair"]
            <= stats["early_own_public_certified_progress_preserving_repair"]
            <= stats["early_progress_preserving_one_seat_rank_repair"]
            <= stats["early_any_one_seat_rank_repair"])
    return {
        "experiment": "H372", "players": players,
        "start": STARTS[players] + offset, "count": count,
        "source": "same published original H366/H370 development seeds",
        "stats": dict(sorted(stats.items())), "first_witnesses": witnesses,
        "restriction": "retrospective one-seat changes with other row actions fixed; NOT a legal distributed intervention or complete-game outcome",
    }


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--offset", type=int, required=True, choices=(0, 10000))
    args = parser.parse_args()
    for n in (4, 5, 6):
        print(json.dumps(audit(n, args.offset), sort_keys=True), flush=True)
