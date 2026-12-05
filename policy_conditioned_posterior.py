"""Physical-card posterior conditioned on the ACTUAL modified team policy.

FIVE and SIX STANDARD, exactly one public attributable card per active player.
This is not an omniscient policy: hypothesis hands are reconstructed only from
the decision-maker's remaining pair and the complete public transcript.

Earlier exact fifth/sixth-round responders conditioned on the *unmodified*
opening convention. A mathematically safe early shield can change that
convention. Its old posterior may even accept a transcript while excluding
the actual possible world. This module repairs the likelihood model by
replaying the full modified policy separately for each hypothetical seat.

Exact factorization theorem: for a deterministic policy with per-seat inputs
(own hand, current target, public history, seat), conditional likelihood of a
full hypothetical deal is 1 exactly when EVERY seat would have made their
publicly attributed choices. Given the public sequence, no other private
information is needed for this test. Conditional prior weight is the product
of physical-card binomial choices for each remaining private pair.

All new candidate decisions keep the other seats' prearranged policy frozen.
They are expected-value best responses, NOT pointwise no-regret interventions.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from fifth_five import FifthFive, fifth_seat
from game import deal, play
from last_copy_shield_standard import paired, champion
from advanced_early_shield_standard import AdvancedEarlyShield
from private_blocker_shield_standard import PrivateBlockerShield
from final_round_reservation import independent_replay


def actual_shield(players):
    """Confirmed prearranged advanced policies; no opponents' hands used."""
    if players == 5:
        return PrivateBlockerShield(AdvancedEarlyShield(5, FifthFive(), "obsolete"))
    if players == 6:
        return AdvancedEarlyShield(6, champion(6), "safe")
    raise ValueError("only five- and six-player STANDARD")


class PolicyConditionedPosterior:
    def __init__(self, players, policy, hand, history, me):
        expected_rounds = {5: 4, 6: 3}
        if players not in expected_rounds or len(history) != expected_rounds[players]:
            raise ValueError("requires public penultimate-round history")
        if not 0 <= me < players or len(hand) != 2:
            raise ValueError("requires one private residual pair")
        if any(len(moves) != players or tuple(p for p, _ in moves) != tuple(range(players))
               for _, moves, _ in history):
            raise ValueError("requires one attributable play from each seat")
        self.players, self.policy, self.hand, self.history, self.me = (
            players, policy, tuple(hand), tuple(history), me)
        self.target = history[-1][2]
        self.others = tuple(p for p in range(players) if p != me)
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        self.surviving = tuple(3 - shown[v] for v in range(1, 11))
        owned = Counter(hand)
        self.counts = tuple(self.surviving[i] - owned[i + 1] for i in range(10))
        if min(self.counts) < 0 or sum(self.counts) != 2 * (players - 1):
            raise ValueError("private hand contradicts public physical deck")
        pool = [v for v in range(1, 11) for _ in range(self.counts[v - 1])]
        candidates = candidate_pairs(pool)
        self.options = []
        for p in self.others:
            choices = []
            for pair in candidates:
                if not prior_play_compatible(policy, pair, history, p):
                    continue
                try:
                    action = policy(pair, self.target, history, p, Random(0))
                except AssertionError as exc:
                    # A nested Bayesian teammate may discover that a locally
                    # compatible hypothetical pair has ZERO globally feasible
                    # worlds under the public opening. It can never contribute
                    # to this outer posterior. Skip ONLY that precise failure;
                    # do not catch malformed actions or other genuine defects.
                    if "actual policy makes observed transcript impossible" in str(exc):
                        continue
                    raise
                if action not in pair:
                    raise AssertionError("hypothetical action outside hypothetical hand")
                choices.append((pair, action))
            self.options.append(tuple(choices))

        @lru_cache(maxsize=None)
        def count(i, left):
            if i == len(self.others):
                return int(not any(left))
            total = 0
            for (a, b), _ in self.options[i]:
                x, y = a - 1, b - 1
                if left[x] < (2 if x == y else 1) or left[y] < 1:
                    continue
                weight = comb(left[x], 2) if x == y else left[x] * left[y]
                remaining = list(left)
                remaining[x] -= 1
                remaining[y] -= 1
                total += weight * count(i + 1, tuple(remaining))
            return total

        self._count = count
        self.total = count(0, self.counts)
        bound = {5: 2520, 6: 113400}[players]
        if not 0 < self.total <= bound:
            raise AssertionError(("actual policy makes observed transcript impossible",
                                  players, me, self.total))

    def supports(self, actual_remaining):
        """AUDIT ONLY: verify the focal seat AND each hypothetical peer.

        An old mismatched model may still normalize across hypothetical
        opponents when the focal player's OWN observed past moves have
        zero likelihood under it. Omitting this check hides silent drift.
        """
        if not prior_play_compatible(self.policy, tuple(sorted(self.hand)),
                                      self.history, self.me):
            return False
        for i, p in enumerate(self.others):
            h = tuple(sorted(actual_remaining[p]))
            if not any(pair == h for pair, _ in self.options[i]):
                return False
        return True

    def scores(self):
        """Exact weighted victory numerators for the two cards in own hand.

        Other seats retain the same policy, including all protective shields.
        The hypothetical final round is compulsory, handled by conservation.
        """
        if self.hand[0] == self.hand[1]:
            return 0, 0, self.total

        @lru_cache(maxsize=None)
        def visit(i, left, revealed):
            if i == len(self.others):
                if any(left):
                    return 0, 0, 0
                out = []
                for my_action in self.hand:
                    counts = list(revealed)
                    counts[my_action - 1] += 1
                    out.append(int(win_from_fourth(
                        self.target, tuple(counts), self.surviving)))
                return out[0], out[1], 1
            totals = [0, 0, 0]
            for (a, b), action in self.options[i]:
                x, y = a - 1, b - 1
                if left[x] < (2 if x == y else 1) or left[y] < 1:
                    continue
                weight = comb(left[x], 2) if x == y else left[x] * left[y]
                following = list(left)
                following[x] -= 1
                following[y] -= 1
                counts = list(revealed)
                counts[action - 1] += 1
                sub = visit(i + 1, tuple(following), tuple(counts))
                for j in range(3):
                    totals[j] += weight * sub[j]
            return tuple(totals)

        wins_a, wins_b, norm = visit(0, self.counts, (0,) * 10)
        if norm != self.total:
            raise AssertionError(("independent posterior normalizations disagree",
                                  norm, self.total))
        return wins_a, wins_b, norm


@dataclass(frozen=True)
class ConditionedFifth:
    """One exactly conditioned fifth-seat best response to the shielded team.

    The reference team remains unchanged for all earlier rounds and all
    other fifth-round seats. Strict improvement in conditional expected
    wins is necessary before changing the fifth-seat action.
    """
    reference: object

    def __call__(self, hand, target, history, player, rng):
        old = self.reference(hand, target, history, player, rng)
        if (len(history) != 4 or len(hand) != 2 or hand[0] == hand[1]
                or player != fifth_seat(target)):
            return old
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        if any(shown[v] == 3 for v in range(target, 11)):
            return old
        posterior = PolicyConditionedPosterior(5, self.reference, hand,
                                               history, player)
        a, b, _ = posterior.scores()
        if hand[0] == old and b > a:
            return hand[1]
        if hand[1] == old and a > b:
            return hand[0]
        return old


def cohort(players, start, n, audit=15, optimize=False):
    """Prospective paired deals; actual hands used ONLY by outside auditor."""
    original = champion(players)
    shield = actual_shield(players)
    arms = {"original": original, "shield": shield}
    if players == 5 and optimize:
        arms["conditioned"] = ConditionedFifth(shield)
    results = {name: bytearray(n) for name in arms}
    first = {}
    counts = Counter()
    cutoff = {5: 4, 6: 3}[players]
    for i in range(n):
        seed = start + i
        initial = deal(players, Random(seed))
        transcripts = {}
        for name, policy in arms.items():
            won, h = play(initial, policy, Random(seed+10_000_000),
                          trace=True, cards_per_turn=1)
            results[name][i] = won
            transcripts[name] = h
            if i < audit:
                assert (independent_replay(initial, h)>10) == won
        if results["original"][i] and not results["shield"][i]:
            raise AssertionError(("certified shield regressed", players, seed))
        h = transcripts["shield"]
        if len(h) <= cutoff or h[cutoff-1][2] > 10:
            continue
        prefix = h[:cutoff]
        residual = [list(pair) for pair in initial]
        for _, moves, _ in prefix:
            for p, v in moves:
                residual[p].remove(v)
        modified = transcripts["original"][:cutoff] != prefix
        counts["endgames"] += 1
        if modified:
            counts["altered_openings"] += 1
            first.setdefault("altered", seed)
        if i >= audit and not modified:
            continue
        base_opening = __import__("five_exact").five_champion() if players == 5 else __import__("evolved_codebook").BookSix()
        drift = any(not prior_play_compatible(base_opening,
                    tuple(sorted(residual[p])), prefix, p)
                    for p in range(players))
        if modified:
            counts["actual_world_excluded_by_old_opening"] += int(drift)
            if drift:
                first.setdefault("excluded", seed)
        if modified or i < audit:
            focal = (fifth_seat(prefix[-1][2]) if players == 5
                     else (prefix[-1][2]-1) % 6)
            current_pair = tuple(residual[focal])
            corrected = PolicyConditionedPosterior(players, shield,
                        current_pair, prefix, focal)
            assert corrected.supports(residual), (
                "modified policy posterior discarded actual physical deal", seed)
            counts["conditioned_checked"] += 1
            if modified:
                counts["corrected_support_total"] += corrected.total
                try:
                    stale = PolicyConditionedPosterior(players, base_opening,
                                                       current_pair, prefix, focal)
                except AssertionError:
                    counts["stale_zero_support"] += 1
                else:
                    counts["stale_nonzero_support"] += 1
                    if not stale.supports(residual):
                        counts["stale_nonzero_but_true_world_excluded"] += 1
                        first.setdefault("silent_drift", seed)
                    counts["stale_support_total"] += stale.total
        if players == 5 and optimize:
            if results["conditioned"][i] and not results["shield"][i]:
                first.setdefault("rescue", seed)
            if results["shield"][i] and not results["conditioned"][i]:
                first.setdefault("regression", seed)
    print("POLICY_CONDITIONED", players, start, n, "counts", dict(counts),
          "first_seeds", first, flush=True)
    for name in arms:
        print("POLICY_CONDITIONED_ARM", players, name, sum(results[name]),
              flush=True)
        if name != "original":
            print("POLICY_CONDITIONED_PAIRED", players, name, "vs_original",
                  paired(results[name], results["original"]), flush=True)
    if optimize:
        print("POLICY_CONDITIONED_PAIRED", players, "conditioned_vs_shield",
              paired(results["conditioned"], results["shield"]), flush=True)
    return results, counts


if __name__ == "__main__":
    import argparse
    a = argparse.ArgumentParser()
    a.add_argument("players", type=int, choices=(5, 6))
    a.add_argument("start", type=int)
    a.add_argument("count", type=int)
    a.add_argument("--audit", type=int, default=12)
    a.add_argument("--optimize", action="store_true")
    args = a.parse_args()
    cohort(args.players, args.start, args.count, args.audit, args.optimize)
