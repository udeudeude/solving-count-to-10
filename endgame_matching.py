"""Six-player last-two-round game as a constrained edge-orientation problem.

At the start of round four every player holds two cards, representable as
an edge with two numbered endpoints. Choosing a card to RETAIN orients the
edge toward the other endpoint. If the six retained cards contain exactly
one copy of each still-needed value, then the two-round team certainly
wins, regardless of what the fourth-round reveals count.

This is a sufficient certificate, not a necessary condition: a value may
instead be successfully counted in the fourth round and be absent later.
The certificate uses ALL hands and must NEVER become a playable policy.

Independent mechanism sample: seeds 66500000..66502999.
"""
from collections import Counter
from itertools import product
from random import Random
from game import deal, play
from final_round_reservation import (
    champion, ReserveFinalOwner, advance, omniscient_two_round_possible
)
from multiplayer_results import NUMBER_OF_PLAYERS


def matching_certificate(hands, target):
    """Return the kept-index tuple if each needed value can be kept once.

    Omniscient mathematical diagnostic only. Each of six players has
    exactly two remaining cards. Does not use in-game information rules.
    """
    assert len(hands) == 6 and all(len(h) == 2 for h in hands)
    necessary = range(target, 11)
    if len(necessary) > 6:
        return None
    for kept_indices in product((0, 1), repeat=6):
        kept = Counter(hands[p][idx] for p, idx in enumerate(kept_indices))
        if all(kept[v] == 1 for v in necessary):
            return kept_indices
    return None


def certificate_replay(hands, target, kept_indices):
    assert len(hands) == 6 and len(kept_indices) == 6
    fourth = [hands[p][1 - kept_indices[p]] for p in range(6)]
    fifth = [hands[p][kept_indices[p]] for p in range(6)]
    after_fourth = advance(target, fourth)
    after_fifth = advance(after_fourth, fifth)
    return after_fourth, after_fifth


def diagnose(start=66500000, count=3000):
    NUMBER_OF_PLAYERS[0] = 6
    policy = ReserveFinalOwner(6, champion(6))
    total = Counter()
    by_target = {}
    for seed in range(start, start + count):
        hands = deal(6, Random(seed))
        won, history = play(hands, policy, Random(seed + 10000000), trace=True)
        if len(history) <= 3:
            assert won
            total["early_win"] += 1
            continue
        remaining = [list(h) for h in hands]
        for _, moves, _ in history[:3]:
            for p, v in moves:
                remaining[p].remove(v)
        target = history[2][2]
        assert all(len(h) == 2 for h in remaining)
        exact = omniscient_two_round_possible(remaining, target)
        certificate = matching_certificate(remaining, target)
        if certificate is not None:
            _, final = certificate_replay(remaining, target, certificate)
            assert final > 10, (seed, target, certificate)
            assert exact, "matching certificate cannot beat omniscient oracle"
        key = by_target.setdefault(target, Counter())
        key["deals"] += 1
        key["oracle"] += exact
        key["matching"] += certificate is not None
        key["old_win"] += won
        total["oracle"] += exact
        total["matching"] += certificate is not None
        total["old_win"] += won
        total["oracle_without_matching"] += exact and certificate is None
    print("EDGE_ORIENTATION_CERTIFICATE", start, count,
          "overall", dict(sorted(total.items())),
          "by_target", {t: dict(sorted(c.items())) for t, c in sorted(by_target.items())},
          flush=True)
    return total, by_target


if __name__ == "__main__":
    diagnose()
