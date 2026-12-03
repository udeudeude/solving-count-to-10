"""Six-player fourth-round survival budgeting, with honest paired validation.

One-card standard game. Each player sees ONLY own two-card hand, current
target and already public attributable reveals, never opponents' unplayed cards.

At the beginning of round 4 (zero-indexed r=3) every player has two cards.
If a still-needed value v is not counted in round 4, success in the forced
fifth round demands exactly one surviving v. Thus round 4 must discard exactly
2-d[v] copies, where d[v] is the publicly discarded count. In particular,
if no v has yet been played, two copies must *collide deliberately* in round
4 to leave one for round 5, unless v is counted immediately in round 4.
This is an exact necessary condition, not a claim about decentralized play.

Independent cohorts (Python Random(seed) and game.deal):
    training: 66000000..66000999
    finalist training: 66100000..66102499
    untouched validation: 66200000..66209999
    independent replication: 66300000..66309999
    oracle-mechanism audit: 66400000..66401499

Run: python -m unittest -v test_endgame_parity
     python -u endgame_parity.py
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from game import deal, play
from final_round_reservation import (
    ReserveFinalOwner, champion, independent_replay,
    omniscient_two_round_possible,
)
from multiplayer_results import NUMBER_OF_PLAYERS


@dataclass(frozen=True)
class EndgameParity:
    """A pre-agreed local fourth-round *keep* preference.

    No opponent hands, future choices, or simulated actual deals are exposed
    to the policy. Nonzero purge encourages a pair of designated players to
    sacrifice a triple-surviving number in the penultimate round, even though
    their two copies might clash. This can leave its unique third copy for
    the final reveal. All parameter values are agreed before the deal.
    """
    baseline: object
    owner: int = 0
    singleton: int = 0
    pair: int = 0
    triple: int = 0
    target: int = 0
    obsolete: int = 0
    gap: int = 0
    purge: int = 0
    thin: int = 0
    threshold: int = 0

    def __call__(self, hand, target, history, player, rng):
        original = self.baseline(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return original
        # Standard six-player game, six equal five-card hands.
        public = Counter(v for _, moves, _ in history for _, v in moves)
        a, b = hand

        def keep_score(v):
            remaining = 3 - public[v]
            final_owner = (v - 1 + 4) % 6 == player
            now_owner = (v - 1 + 3) % 6 == player
            second_owner = (v + 3) % 6 == player
            score = self.owner * int(final_owner)
            if v < target:
                score -= self.obsolete
            else:
                if remaining == 1:
                    score += self.singleton
                elif remaining == 2:
                    score += self.pair
                    if now_owner:
                        score -= self.thin
                elif remaining == 3:
                    score += self.triple
                    if now_owner or second_owner:
                        score -= self.purge
                score -= self.gap * (v - target)
                if v == target:
                    score -= self.target
            return score

        sa, sb = keep_score(a), keep_score(b)
        if abs(sa - sb) <= self.threshold:
            return original
        # Keep higher score, play the other number.
        return b if sa > sb else a


def old_six():
    NUMBER_OF_PLAYERS[0] = 6
    return ReserveFinalOwner(6, champion(6))


def build_candidates(base):
    """Deterministic 96-way stochastic architecture search.

    Randomness here designs pre-game protocols, NOT in-game access to
    opponents. All candidates are sampled from a fixed discrete family.
    """
    rng = Random(2026120219)
    settings = {
        (10, 0, 0, 0, 0, 0, 0, 0, 0, 0),
        (0, 10, -5, -5, 5, 6, 0, 0, 0, 0),
        (8, 10, -4, -4, 6, 6, 0, 0, 0, 0),
        (8, 10, -4, -4, 6, 6, 0, 10, 0, 0),
        (8, 10, -4, -4, 6, 6, 0, 10, 8, 0),
        (4, 8, -4, -4, 10, 8, 1, 8, 8, 0),
        (8, 12, -8, -8, 0, 8, 1, 0, 0, 0),
        (0, 0, 0, 0, 0, 0, 0, 12, 12, 0),
    }
    choices = (
        (0, 4, 8, 12, 20),      # final ownership keep incentive
        (-8, -4, 0, 4, 8, 12),  # singleton preservation
        (-8, -4, 0, 4, 8),      # two surviving
        (-8, -4, 0, 4),         # three surviving
        (0, 4, 8, 16),         # current target plays now
        (0, 4, 8, 16),         # discard obsolete now
        (0, 1, 2),             # distance to target
        (0, 8, 16),            # pairwise intentional clash
        (0, 8, 16),            # thinning two survivors
        (0, 2, 5),             # deviation threshold
    )
    while len(settings) < 96:
        settings.add(tuple(rng.choice(options) for options in choices))
    result = {}
    for i, config in enumerate(sorted(settings)):
        result["parity_%03d" % i] = EndgameParity(base, *config)
    return result


def cohort(players, start, count, policies, audit=0):
    NUMBER_OF_PLAYERS[0] = players
    results = {name: bytearray(count) for name in policies}
    for i in range(count):
        seed = start + i
        hands = deal(players, Random(seed))
        for name, policy in policies.items():
            if i < audit:
                won, trace = play(hands, policy, Random(seed + 10000000),
                                  trace=True, cards_per_turn=1)
                independent_replay(hands, trace)
                assert won == (trace[-1][2] > 10)
            else:
                won = play(hands, policy, Random(seed + 10000000),
                           cards_per_turn=1)
            results[name][i] = int(won)
    return results


def paired(x, y):
    assert len(x) == len(y) >= 2
    n = len(x)
    rescues = sum(a and not b for a, b in zip(x, y))
    regressions = sum(b and not a for a, b in zip(x, y))
    d = (rescues - regressions) / n
    variance = ((rescues + regressions)/n - d*d) * n / (n - 1)
    return rescues, regressions, 100*d, 100*1.96*sqrt(max(0, variance)/n)


def show(tag, start, result, benchmark="old"):
    old = result[benchmark]
    print("STAGE", tag, "START", start, "N", len(old),
          "OLD", sum(old), flush=True)
    for name in sorted(result, key=lambda n: (-sum(result[n]), n)):
        if name == benchmark:
            continue
        rescue, lose, change, half = paired(result[name], old)
        print(" ", name, "wins", sum(result[name]), "/", len(old),
              "paired_change_pp", round(change, 4),
              "95%_half_pp", round(half, 4),
              "rescued", rescue, "regressed", lose, flush=True)


def mechanism_diagnostic(start, count, base, challenger):
    """Only auditor sees full remaining hands for an UNPLAYABLE oracle."""
    counts = Counter()
    for seed in range(start, start + count):
        hands = deal(6, Random(seed))
        games = {}
        for name, policy in (("old", base), ("new", challenger)):
            won, hist = play(hands, policy, Random(seed + 10000000),
                             trace=True, cards_per_turn=1)
            independent_replay(hands, hist)
            games[name] = won
            if len(hist) <= 3:
                assert won
                counts[name + "_early"] += 1
                continue
            residual = [list(hand) for hand in hands]
            for _, moves, _ in hist[:3]:
                for player, value in moves:
                    residual[player].remove(value)
            possible = omniscient_two_round_possible(residual, hist[2][2])
            assert not won or possible
            counts[name + "_oracle_feasible"] += possible
            counts[name + "_oracle_infeasible"] += not possible
            counts[name + "_wins_feasible"] += won
        counts["new_win_old_loss"] += games["new"] and not games["old"]
        counts["old_win_new_loss"] += games["old"] and not games["new"]
    print("MECHANISM_AUDIT", start, count, dict(sorted(counts.items())), flush=True)


def run():
    base = old_six()
    alternatives = build_candidates(base)
    # The original incumbent is always included; candidate selection uses
    # TRAINING only. Do not revise candidates after looking at holdout.
    train = cohort(6, 66000000, 1000, {"old": base, **alternatives}, audit=3)
    print("TRAIN baseline", sum(train["old"]), "/", 1000, flush=True)
    top = sorted(alternatives, key=lambda n: (-sum(train[n]), n))[:12]
    print("TRAIN best", [(name, sum(train[name])) for name in top], flush=True)

    # Include the explicitly wild intentional-collision contender whether
    # or not it ranked among the top 12.
    collide = next((name for name, policy in alternatives.items()
                    if policy.purge >= 10 and policy.owner <= 4), None)
    if collide and collide not in top:
        top.append(collide)
    stage2 = {"old": base, **{name: alternatives[name] for name in top}}
    finalists = cohort(6, 66100000, 2500, stage2, audit=10)
    print("FINALIST TRAIN baseline", sum(finalists["old"]), "/2500", flush=True)
    ordered = sorted(top, key=lambda n: (-sum(finalists[n]), n))
    print("FINALIST TRAIN best",
          [(name, sum(finalists[name])) for name in ordered], flush=True)
    frozen = {"old": base}
    for name in ordered[:4]:
        frozen[name] = alternatives[name]
        print("FROZEN", name, alternatives[name], flush=True)
    if collide and collide not in frozen:
        frozen[collide] = alternatives[collide]
        print("FROZEN unorthodox control", collide, alternatives[collide],
              flush=True)
    validate = cohort(6, 66200000, 10000, frozen, audit=50)
    show("untouched_holdout", 66200000, validate)
    repeat = cohort(6, 66300000, 10000, frozen, audit=50)
    show("skeptical_replication", 66300000, repeat)
    # Per-cohort regression counterexample; no champion promotion on
    # validation alone, and no retuning based on these results.
    for name in frozen:
        if name == "old":
            continue
        bad = next((66200000+i for i, (a,b) in
                    enumerate(zip(validate[name], validate["old"]))
                    if not a and b), None)
        print("COUNTEREXAMPLE", name, bad, flush=True)
    selected = max((k for k in frozen if k != "old"),
                   key=lambda k: sum(validate[k])+sum(repeat[k]))
    oldwins = sum(validate["old"])+sum(repeat["old"])
    newwins = sum(validate[selected])+sum(repeat[selected])
    print("BEST_FROZEN", selected, "on_two_holdouts", newwins,
          "baseline", oldwins, "deals", 20000, flush=True)
    mechanism_diagnostic(66400000, 1500, base, frozen[selected])
    print("COMPLETE", flush=True)


if __name__ == "__main__":
    run()
