"""H414: five-player counterfactual-winning-support insurance.

A playable extension of qualified H398. At the fifth round, switch an
unchanged-bit seat from its H216 shadow action toward H396 ONLY if no
physically possible ORIGINAL deal that would produce the observed first
four rows under H216 and this seat's remaining pair can win with H216's
actual terminal policy. The hypothetical support is computed from the
public trace, not from any opponents' actual hidden hands.

This gives conditional pointwise preservation of *all H216 victories*,
NOT H398 victories. H398 remains the independently qualified champion.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass, field
from functools import lru_cache
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from game import deal, play
from h186_count_certificate_standard import CountCertificateCharter
from h216_five_portfolio import H216FivePortfolio, h216_five_plan
from h396_five_early_window import H396Five, paired, MODE
from h398_five_shadow_insurance import H398ShadowFive
from standard_champions import champion_standard, pre_h408_five

STARTS = (20405600000, 20405610000)
GAMES = 300
# A >CAP posterior is conserved as potentially winning: never assume
# absence of winning worlds from computational exhaustion.
SUPPORT_CAP = 1000


@lru_cache(maxsize=128)
def old_winning_support(public):
    """Return (winning pair sets per seat, world count, mode).

    Every admitted world respects the publicly attributable H216 opening,
    the physical three-copies-per-rank deck and complete terminal H216
    contingent tables. These are HYPOTHETICAL worlds only. For over-cap
    posteriors return None, a conservative refusal to certify safety.
    """
    public = tuple(public)
    if len(public) != 4 or any(tuple(s for s, _ in moves) != tuple(range(5))
                                for _t, moves, _a in public):
        raise ValueError("need four publicly attributable FIVE rounds")
    shown = Counter(v for _t, moves, _a in public for _s, v in moves)
    remaining = tuple(3 - shown[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 10:
        raise ValueError("not an original physical 30-card deck")
    target = public[-1][2]
    empty = tuple(frozenset() for _ in range(5))
    if target > 10 or any(remaining[r-1] == 0 for r in range(target, 11)):
        return empty, 0, "physically_dead"

    pool = [v for v in range(1, 11) for _ in range(remaining[v-1])]
    choices = candidate_pairs(pool)
    charter = CountCertificateCharter(5, MODE)
    options = tuple(tuple(pair for pair in choices
                          if prior_play_compatible(charter, pair, public, seat))
                    for seat in range(5))
    if any(not row for row in options):
        return empty, 0, "no_old_opening_support"

    @lru_cache(maxsize=None)
    def count(seat, left):
        if seat == 5:
            return int(not any(left))
        total = 0
        for a, b in options[seat]:
            if left[a-1] < (2 if a == b else 1) or left[b-1] < 1:
                continue
            nxt = list(left)
            nxt[a-1] -= 1
            nxt[b-1] -= 1
            total += count(seat+1, tuple(nxt))
        return total

    worlds = count(0, remaining)
    if worlds == 0:
        return empty, 0, "no_old_opening_support"
    if worlds > SUPPORT_CAP:
        return None, worlds, "uncertain_over_cap"

    # On these under-cap, physically viable H216 histories the frozen H216
    # table is always exact and available. No separate replacement policy is
    # substituted into the hypothetical winning-support certificate.
    old_tables, old_mass, old_info = h216_five_plan(public)
    if not old_tables or old_info[0] != worlds or old_mass <= 0:
        raise AssertionError(("H216 terminal belief mismatch", worlds, old_info))
    winning = [set() for _ in range(5)]
    picked = [None] * 5
    visited = [0]

    def enumerate_worlds(seat, left):
        if seat == 5:
            if any(left):
                raise AssertionError("incomplete original deck allocation")
            visited[0] += 1
            actions = [old_tables[s][picked[s]] for s in range(5)]
            counts = Counter(actions)
            fourth = tuple(counts[r] for r in range(1, 11))
            if win_from_fourth(target, fourth, remaining):
                for s in range(5):
                    winning[s].add(picked[s])
            return
        for a, b in options[seat]:
            if left[a-1] < (2 if a == b else 1) or left[b-1] < 1:
                continue
            nxt = list(left)
            nxt[a-1] -= 1
            nxt[b-1] -= 1
            picked[seat] = (a, b)
            enumerate_worlds(seat+1, tuple(nxt))
    enumerate_worlds(0, remaining)
    if visited[0] != worlds:
        raise AssertionError("world support count mismatch")
    return tuple(frozenset(row) for row in winning), worlds, "exact"


@dataclass
class H414SupportFive:
    """One private shadow-bit per seat; no opponents' hidden information."""
    shadow: H398ShadowFive = field(default_factory=H398ShadowFive)

    def __call__(self, hand, target, history, seat, rng):
        old = self.shadow(hand, target, history, seat, rng)
        if len(history) != 4 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        if self.shadow.changed_by_seat[seat]:
            # Changed own prefix is already handled by H398/H396.
            return old
        alternate = H396Five("bayes")(hand, target, history, seat, rng)
        if alternate == old:
            return old
        support, _worlds, _status = old_winning_support(tuple(history))
        if support is None:
            return old
        own = tuple(sorted(hand))
        # A private type absent from ALL possible old winning deals cannot
        # belong to a winning H216 deal: changing its terminal act is safe.
        if own not in support[seat]:
            return alternate
        return old


def cohort(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("only preregistered original FIVE development seeds")
    names = ("H216", "H398", "H396", "H414")
    flags = {name: bytearray(games) for name in names}
    stats = Counter()
    first = {}
    for k in range(games):
        seed = start + k
        physical = deal(5, Random(seed))
        assert tuple(map(len, physical)) == (6,)*5
        assert Counter(v for h in physical for v in h) == Counter(
            {r: 3 for r in range(1, 11)})
        policies = {"H216": pre_h408_five(), "H398": champion_standard(5),
                    "H396": H396Five("bayes"), "H414": H414SupportFive()}
        traces = {}
        for name in names:
            won, history = play(physical, policies[name], Random(seed+10000000),
                                cards_per_turn=1, trace=True)
            traces[name] = history
            flags[name][k] = int(won)
            assert len(history) <= 6
            assert won or len(history) == 6
            assert all(tuple(s for s, _ in moves) == tuple(range(5))
                       for _t, moves, _a in history)
            if k < audit:
                assert (independent_replay(physical, history) > 10) == won
        old, shadow, evolved = (traces[x] for x in ("H216", "H398", "H414"))
        assert evolved[:4] == shadow[:4] == traces["H396"][:4]
        assert old[:3] == evolved[:3]
        # Full H216 pathwise nonregression, not an assumption about H398.
        if flags["H216"][k]:
            assert evolved == old, ("H414 modified H216 winning transcript", seed)
        if evolved != shadow:
            stats["changed_shadow_transcript"] += 1
            first.setdefault("first_changed", seed)
        if flags["H414"][k] and not flags["H398"][k]:
            first.setdefault("rescued_H398", seed)
        if flags["H398"][k] and not flags["H414"][k]:
            first.setdefault("regressed_H398", seed)
        if (k+1) % 50 == 0:
            print("H414_PROGRESS", start, k+1, flush=True)
    result = dict(experiment="H414", players=5, start=start, games=games,
                  all_arms_independently_replayed=(audit == games),
                  wins={name: sum(x) for name, x in flags.items()},
                  flags_hex={name: bytes(x).hex() for name, x in flags.items()},
                  paired_vs_H398={name: paired(flags[name], flags["H398"])
                                   for name in ("H216", "H396", "H414")},
                  H414_vs_H216=paired(flags["H414"], flags["H216"]),
                  mechanism=dict(stats), first_witnesses=first,
                  caveat="Original physical FIVE development only; theoretical H216 safety does not prove H398 safety. No championship holdouts used.")
    print("H414_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, required=True)
    ap.add_argument("--games", type=int, default=GAMES)
    ap.add_argument("--audit", type=int, default=GAMES)
    args = ap.parse_args()
    cohort(args.start, args.games, args.audit)
