"""An exact-policy-conditioned extra SIX STANDARD endgame specialist.

At the start of the fourth (penultimate) round six players hold two cards
each. The established BestValueFourthSix nominates three coordinated experts
and a fourth public specialist. This experiment assigns EXACTLY ONE of its
two otherwise unspecialized seats a new, policy-aware best response.

All nominations are common knowledge. The chooser uses only its OWN two
cards, the public attributed transcript, and the pre-agreed reference policy.
Posterior hypotheses over other hands are never real private observations.
No action is changed in the first three rounds, preserving comparable
information sets. These are expected-value interventions; a particular
physical game may regress. Do not promote from exploratory cohorts.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random

from game import deal, play
from last_copy_shield_standard import champion, paired
from advanced_early_shield_standard import AdvancedEarlyShield
from policy_conditioned_posterior import PolicyConditionedPosterior, actual_shield
from public_meta_team_six import best_public_nomination
from best_fourth_six import public_best_fourth
from final_round_reservation import independent_replay


@lru_cache(maxsize=256)
def spare_seats(history):
    """Two publicly nominated non-specialists, in numerical seat order.

    After a protected opening the old BookSix model sometimes has zero
    support. The deterministic public fallback to (4,5) is only a role
    convention, NOT a claim that the old posterior has become valid.
    """
    if len(history) != 3:
        raise ValueError("requires exactly three six-player rounds")
    try:
        _, team, _, _ = best_public_nomination(history)
        fourth, _, _ = public_best_fourth(history)
        used = set(team) | {fourth}
        unused = tuple(p for p in range(6) if p not in used)
        if len(team) != 3 or len(used) != 4 or len(unused) != 2:
            raise AssertionError(("overlapping public expert roles", team, fourth))
        return unused
    except (AssertionError, ValueError):
        # Public and deterministic, not based on anyone's hidden hand.
        return (4, 5)


@dataclass(frozen=True)
class ConditionedSpareSix:
    reference: object
    role: str = "low"

    def __post_init__(self):
        if self.role not in ("low", "high"):
            raise ValueError("role must be low or high")

    def __call__(self, hand, target, history, player, rng):
        old = self.reference(hand, target, history, player, rng)
        if (len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]
                or player != spare_seats(history)[int(self.role == "high")]):
            return old
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        if any(shown[v] == 3 for v in range(target, 11)):
            return old
        posterior = PolicyConditionedPosterior(6, self.reference, hand,
                                                history, player)
        a, b, total = posterior.scores()
        if total <= 0:
            raise AssertionError("real history had zero policy mass")
        if hand[0] == old and b > a:
            return hand[1]
        if hand[1] == old and a > b:
            return hand[0]
        return old


def cohort(start, n, audit=8):
    if n < 2:
        raise ValueError("at least two paired games required")
    baseline = champion(6)
    shield = actual_shield(6)
    arms = {
        "original": baseline,
        "shield": shield,
        "spare_low": ConditionedSpareSix(shield, "low"),
        "spare_high": ConditionedSpareSix(shield, "high"),
    }
    results = {k: bytearray(n) for k in arms}
    first = {}
    changed = Counter()
    for i in range(n):
        seed = start + i
        hands = deal(6, Random(seed))
        transcripts = {}
        for name, policy in arms.items():
            won, trace = play(hands, policy, Random(seed + 10_000_000),
                              cards_per_turn=1, trace=True)
            results[name][i] = won
            transcripts[name] = trace
            if i < audit:
                assert (independent_replay(hands, trace) > 10) == won, (
                    name, seed)
                assert all(tuple(p for p, _ in moves) == tuple(range(6))
                           for _, moves, _ in trace)
        assert not (results["original"][i] and not results["shield"][i]), (
            "previous shield pointwise theorem violated", seed)
        for name in ("spare_low", "spare_high"):
            assert transcripts[name][:3] == transcripts["shield"][:3], (
                "new policy illegally altered public opening", seed, name)
            if transcripts[name] != transcripts["shield"]:
                changed[name] += 1
            if results[name][i] and not results["shield"][i]:
                first.setdefault((name, "rescue"), seed)
            if results["shield"][i] and not results[name][i]:
                first.setdefault((name, "regression"), seed)
    print("CONDITIONED_SPARE_SIX", start, n,
          "wins", {k:sum(v) for k,v in results.items()},
          "transcript_changes", dict(changed), flush=True)
    for name in ("spare_low", "spare_high"):
        saved, lost, delta, half = paired(results[name], results["shield"])
        print("CONDITIONED_SPARE_PAIRED",start,n,name,
              "rescues",saved,"regressions",lost,
              "delta_pp",round(delta,6),"half95_pp",round(half,6),
              "first_rescue",first.get((name,"rescue")),
              "first_regression",first.get((name,"regression")), flush=True)
    return results


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=8)
    args = parser.parse_args()
    cohort(args.start, args.count, args.audit)
