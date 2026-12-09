"""H304: classify the FIRST irreversible loss of an uncounted rank.

All strategies are legal own-hand-only original STANDARD policies. Full hands
are used only AFTER their games as a forbidden retrospective audit. Reuse the
completed H303 diagnostic cohorts, NOT untouched champion holdouts.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h303_terminal_oracle_gap import CUT, STARTS, GAMES, audit_game


def first_extinction(hands, trace):
    """Exact first round at which an uncounted rank has no unplayed copy.

    The public move sequence alone certifies the extinction. Original hands
    are used ONLY to verify that every played card physically existed.
    """
    initial = [Counter(h) for h in hands]
    remaining = [Counter(h) for h in hands]
    spent = Counter()
    target = 1
    events = []
    for round_index, (before, moves, after) in enumerate(trace, 1):
        if before != target:
            raise AssertionError("Inconsistent public target")
        expected = tuple(s for s, h in enumerate(hands)
                         if len(h) >= round_index)
        if tuple(s for s, _ in moves) != expected:
            raise AssertionError("One card per active seat, including short FOUR")
        prior = Counter(spent)
        quantities = Counter(v for _, v in moves)
        for seat, v in moves:
            if not 1 <= v <= 10 or remaining[seat][v] <= 0:
                raise AssertionError("Retrospective physical card mismatch")
            remaining[seat][v] -= 1
            spent[v] += 1
        check = before
        while check <= 10 and quantities[check] == 1:
            check += 1
        if check != after:
            raise AssertionError("Incorrect simultaneous uniqueness/count advance")
        # Any depleted rank BELOW after has already been counted, not lost.
        newly = [v for v in range(after, 11)
                 if prior[v] < 3 and spent[v] == 3]
        for v in newly:
            participants = [s for s, played in moves if played == v]
            public_last = prior[v] == 2
            # These alternatives were held by the actual seat at decision
            # time. This is a LOCAL avoidability certificate, not a win proof.
            could_keep = (public_last and
                          len(hands[participants[0]]) >= round_index + 1)
            events.append({
                "round": round_index, "rank": v,
                "target_before": before, "target_after": after,
                "prior_public_copies": prior[v],
                "copies_played_this_round": quantities[v],
                "type": ("public_last" if public_last else
                         "two_at_once" if prior[v] == 1 else "three_at_once"),
                "holder_had_alternative": bool(could_keep),
                "seat": participants[0] if public_last else None,
            })
        target = after
    if any(h and sum(h.values()) for h in remaining) and target <= 10:
        raise AssertionError("A nonwinning game ended with cards unplayed")
    if target > 10 and events:
        raise AssertionError("Winning game had an uncounted permanently lost rank")
    if target <= 10 and not events:
        raise AssertionError("Lost game without a first extinct required rank")
    return tuple(events)


def pair_p(rescues, regressions):
    n = rescues + regressions
    if not n:
        return 1.
    return min(1., 2 * sum(comb(n, j) for j in
                          range(min(rescues, regressions) + 1)) / (2**n))


def cohort(players, start, games=GAMES, audit=GAMES):
    if players not in CUT or start not in STARTS[players]:
        raise ValueError("H304 uses ONLY H303's registered diagnostic seeds")
    if not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("Invalid diagnostic cohort size")
    arms = {"champion": champion_standard(players)}
    if players == 5:
        from h295_posterior_repair import H295PosteriorRepair
        from h302_reconditioned_five import H302ReconditionedFive
        arms.update(H295=H295PosteriorRepair(5), H302=H302ReconditionedFive())
    totals = {name: Counter() for name in arms}
    examples = {name: {} for name in arms}
    paired = Counter()
    for k in range(games):
        seed = start + k
        cards = deal(players, Random(seed))
        assert tuple(map(len, cards)) == {
            4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6
        }[players]
        wins, histories = {}, {}
        for label, policy in arms.items():
            won, trace = play(cards, policy, Random(seed + 10000000),
                              cards_per_turn=1, trace=True)
            wins[label], histories[label] = won, trace
            if k < audit:
                assert (independent_replay(cards, trace) > 10) == won
            events = first_extinction(cards, trace)
            terminal = audit_game(cards, won, trace, players, independent=False)
            stat = totals[label]
            stat["games"] += 1
            stat["actual_wins"] += int(won)
            stat["oracle_wins_at_cut"] += int(terminal["possible"])
            stat["missing_at_cut"] += int(terminal["missing"])
            stat["impossible_at_cut"] += int(not terminal["possible"])
            stat["physically_salvageable_at_cut"] += int(
                terminal["possible"] and not won)
            if not won:
                first = events[0]
                stat["death_round_" + str(first["round"])] += 1
                stat["death_rank_" + str(first["rank"])] += 1
                stat["death_type_" + first["type"]] += 1
                stat["death_before_or_at_cut"] += int(
                    first["round"] <= CUT[players])
                stat["first_public_last_with_alternative"] += int(
                    first["type"] == "public_last" and
                    first["holder_had_alternative"])
                stat["first_public_last_with_alternative_by_cut"] += int(
                    first["type"] == "public_last" and
                    first["holder_had_alternative"] and
                    first["round"] <= CUT[players])
                key = ("public_last_avoidable" if
                       first["holder_had_alternative"] else
                       "first_" + first["type"])
                examples[label].setdefault(key, {"seed": seed, **first})
                if not terminal["possible"] and not terminal["missing"]:
                    examples[label].setdefault("geometric_no_missing",
                                               {"seed": seed, **first})
            else:
                stat["early_completed_by_cut"] += int(terminal["early_win"])
            if (not won) != bool(events):
                raise AssertionError("Win/extinction partition violation")
        if players == 5:
            if histories["H295"][:4] != histories["H302"][:4]:
                raise AssertionError("H302 altered its registered H295 opening")
            if wins["H302"] and not wins["champion"]:
                paired["H302_rescue_vs_H216"] += 1
                examples["H302"].setdefault("rescue_vs_H216", {"seed": seed})
            if wins["champion"] and not wins["H302"]:
                paired["H302_regression_vs_H216"] += 1
                examples["H302"].setdefault("regression_vs_H216", {"seed": seed})
            if wins["H302"] and not wins["H295"]:
                paired["H302_rescue_vs_H295"] += 1
            if wins["H295"] and not wins["H302"]:
                paired["H302_regression_vs_H295"] += 1
    output = {
        "players": players, "start": start, "games": games,
        "counts": {label: dict(sorted(c.items())) for label, c in totals.items()},
        "paired": dict(sorted(paired.items())),
        "paired_p_H302_vs_H216": pair_p(
            paired["H302_rescue_vs_H216"],
            paired["H302_regression_vs_H216"]) if players == 5 else None,
        "examples": examples,
        "interpretation": "retrospective diagnosis, NOT a playable oracle or a promotion holdout",
    }
    print("H304_COMPLETE " + json.dumps(output, sort_keys=True), flush=True)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=sorted(CUT))
    parser.add_argument("start", type=int)
    parser.add_argument("games", nargs="?", type=int, default=GAMES)
    parser.add_argument("--audit", type=int, default=GAMES)
    args = parser.parse_args()
    cohort(args.players, args.start, args.games, args.audit)
