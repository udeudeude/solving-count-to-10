"""H353 independently implemented 40,000-original-deal physical shuffle auditor.

Neither imports H352/H353 enumerators nor uses their private-hand chooser.
Verifies the 8/8/7/7 original FOUR deck, seat legality, and paired first-three
rank chain; this is NOT a complete-game winner comparison.
"""
import argparse
import json
from collections import Counter
from random import Random

SEED = 14652000000
N = 40000
D = 24036012000
EXPECTED = {
    "baseline": 7939460816 / D,
    "reversed": 8075654944 / D,
}
CHARTS = {
    "baseline": (0, 1, (0, 2)),
    "reversed": (2, 0, (1, 2)),
}


def original_chooser(hand, seat, roles):
    first, second, third = roles
    counts = Counter(hand)
    for rank, owners in ((1, (first,)), (2, (second,)), (3, third)):
        if counts[rank] >= 2 or (counts[rank] and seat in owners):
            return rank
    fillers = sorted(x for x in hand if x >= 4)
    if not fillers:
        raise AssertionError("Five-or-more-card hand must contain a low duplicate")
    return fillers[0]


def audit(seed=SEED, games=N):
    if games <= 0 or games > N:
        raise ValueError("positive independent physical shuffle sample required")
    totals = Counter()
    for i in range(games):
        deck = [rank for rank in range(1, 11) for _ in range(3)]
        Random(seed + i).shuffle(deck)
        hands = [deck[seat::4] for seat in range(4)]
        assert tuple(map(len, hands)) == (8, 8, 7, 7)
        assert Counter(card for hand in hands for card in hand) == Counter(
            {rank: 3 for rank in range(1, 11)})
        scored = {}
        for label, roles in CHARTS.items():
            plays = [original_chooser(hand, seat, roles)
                     for seat, hand in enumerate(hands)]
            assert all(move in hands[seat] for seat, move in enumerate(plays))
            counts = Counter(plays)
            assert all(counts[rank] <= 2 for rank in (1, 2, 3))
            scored[label] = int(all(counts[rank] == 1 for rank in (1, 2, 3)))
            totals[label+"_through3"] += scored[label]
            totals[label+"_rank1"] += int(counts[1] == 1)
            totals[label+"_first2"] += int(counts[1] == counts[2] == 1)
        totals["reversal_rescues"] += int(scored["reversed"] and not scored["baseline"])
        totals["reversal_regressions"] += int(scored["baseline"] and not scored["reversed"])
    if games >= 10000:
        for label in CHARTS:
            observed = totals[label+"_through3"] / games
            assert abs(observed - EXPECTED[label]) < .01, (label, observed)
    record = {
        "games": games, "start_seed": seed,
        "physical_rules": "FOUR initial 8/8/7/7, one simultaneous original held card",
        "comparison": "first-turn count through rank3 ONLY, not game wins",
        "counts": dict(sorted(totals.items())),
        "exact_expected_probabilities": EXPECTED,
        "independently_implemented": True,
    }
    print("H353_INDEPENDENT_PHYSICAL "+json.dumps(record,sort_keys=True),flush=True)
    return record


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--games",type=int,default=N)
    parser.add_argument("--start",type=int,default=SEED)
    a=parser.parse_args()
    audit(a.start,a.games)
