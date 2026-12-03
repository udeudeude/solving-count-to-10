"""Six-player Bayesian endgame research: posterior samples are HYPOTHETICAL.

At round four each participant knows their own two cards, the public prior
attributable reveals and the common protocol, but no opponent's hidden hand.
Construct hypothetical allocations of the other ten remaining cards, score
each of the two legal actions by a two-round simulation, and compare with a
fixed, independently validated research champion.

This is approximate Bayesian decision-making, not a proof of optimality:
the proposal distribution enforces public card counts and sound absences but
does NOT exactly condition on the entire prior choice protocol. Models
other players as the incumbent, including when all players use the candidate.

Training seed 76000000; frozen independent cohorts 76100000, 76200000.
Run: python -m unittest -v test_bayesian_endgame
     python -u bayesian_endgame.py
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from game import deal, play
from endgame_parity import old_six, build_candidates
from final_round_reservation import independent_replay


def champion():
    return build_candidates(old_six())["parity_055"]


def absences_from_public(history, n=6):
    """Provable negative facts under champion's unchanged first 3 rounds.

    An obsolete play cannot occur if the player holds an assigned uncounted
    card, since those rank ahead of all obsolete cards. Certification can
    only outrank assigned future numbers, never cause an obsolete reveal.
    The absence persists because no cards are drawn.
    """
    absent = [set() for _ in range(n)]
    for r, (target, choices, _) in enumerate(history):
        for player, played in choices:
            if played < target:
                for v in range(target, 11):
                    if (v - 1 + r) % n == player:
                        absent[player].add(v)
    return absent


def public_pool(hand, history):
    used = Counter(v for _, moves, _ in history for _, v in moves)
    own = Counter(hand)
    pool = []
    for v in range(1, 11):
        left = 3 - used[v] - own[v]
        if left < 0:
            raise AssertionError("public/private card conservation violated")
        pool.extend([v] * left)
    if len(pool) != 10:
        raise AssertionError("six players must have two cards each in round four")
    return pool


def sample_hidden(pool, player, absences, rng, constrained=True):
    """Produce a hypothetical allocation consistent with public arithmetic.

    Try uniform random allocations with rejection of provable absent values.
    Fall back to randomized exact backtracking if the constraint is rare.
    Neither path has access to the real hidden cards.
    """
    other = [p for p in range(6) if p != player]
    for _ in range(15):
        cards = list(pool)
        rng.shuffle(cards)
        candidate = {p: cards[2*i:2*i+2] for i, p in enumerate(other)}
        if not constrained or all(not (set(candidate[p]) & absences[p])
                                  for p in other):
            return candidate
    remaining = Counter(pool)
    assignment = {p: [] for p in other}
    slots = other * 2
    # Sort by allowed-option count (hardest slots first), randomizing ties.
    rng.shuffle(slots)
    slots.sort(key=lambda p: sum(remaining[v] for v in remaining
                                if not constrained or v not in absences[p]))
    def search(index):
        if index == len(slots):
            return True
        p = slots[index]
        candidates = [v for v, count in remaining.items()
                      if count and (not constrained or v not in absences[p])]
        rng.shuffle(candidates)
        for v in candidates:
            remaining[v] -= 1
            assignment[p].append(v)
            if search(index + 1):
                return True
            assignment[p].pop()
            remaining[v] += 1
        return False
    if not search(0):
        raise AssertionError("publicly inferred absence contradicts conservation")
    return assignment


def advance(target, cards):
    counts = Counter(cards)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


@dataclass(frozen=True)
class BeliefEndgame:
    baseline: object
    seat_mode: str = "all"       # all, zero, target
    samples: int = 12
    objective: str = "win"      # win, progress, hybrid
    use_absences: bool = True
    decision_margin: float = 0.0

    def __call__(self, hand, target, history, player, rng):
        old = self.baseline(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        if self.seat_mode == "zero" and player != 0:
            return old
        if self.seat_mode == "target" and player != (target-1) % 6:
            return old
        a, b = hand
        pool = public_pool(hand, history)
        absences = absences_from_public(history) if self.use_absences else [set() for _ in range(6)]
        # No reference to actual opponents; deterministic seed from own
        # observation gives consistent paired counterfactual randomness.
        seed = 1931 + player * 1013 + target * 10007 + a * 1901 + b * 7919
        for _, moves, after in history:
            seed = (seed * 1664525 + 1013904223 + after
                    + sum(37*p+v for p,v in moves)) % (2**32)
        sampler = Random(seed)
        totals = {a: 0.0, b: 0.0}
        for _ in range(self.samples):
            imagined = sample_hidden(pool, player, absences, sampler,
                                     constrained=self.use_absences)
            hypothetical = {player: [a, b], **imagined}
            others = {p: self.baseline(tuple(hypothetical[p]), target,
                                       history, p, sampler)
                      for p in range(6) if p != player}
            for move in (a, b):
                fourth = [others[p] if p != player else move for p in range(6)]
                t4 = advance(target, fourth)
                if t4 > 10:
                    result = 11
                else:
                    last = []
                    for p in range(6):
                        two = hypothetical[p]
                        current_move = fourth[p]
                        last.append(two[0] if two[1] == current_move else two[1])
                    result = advance(t4, last)
                if self.objective == "progress":
                    score = result - target
                elif self.objective == "hybrid":
                    score = 12.0 * (result == 11) + (result - target)
                else:
                    score = float(result == 11)
                totals[move] += score
        new = a if totals[a] > totals[b] else b
        if totals[new] - totals[old] <= self.decision_margin * self.samples:
            return old
        return new


def cohort(start, n, policies, audit=0):
    outputs = {name: bytearray(n) for name in policies}
    for i in range(n):
        seed = start + i
        hands = deal(6, Random(seed))
        for name, policy in policies.items():
            if i < audit:
                won, trace = play(hands, policy, Random(seed + 10000000), trace=True)
                assert (independent_replay(hands, trace) > 10) == won
            else:
                won = play(hands, policy, Random(seed + 10000000))
            outputs[name][i] = int(won)
    return outputs


def paired(a, b):
    n = len(a)
    rescued = sum(x and not y for x, y in zip(a,b))
    regressed = sum(y and not x for x, y in zip(a,b))
    delta = (rescued - regressed) / n
    var = ((rescued + regressed)/n - delta*delta)*n/(n-1)
    return rescued, regressed, 100*delta, 196*sqrt(max(0, var)/n)


def report(tag, seed, samples, baseline="old"):
    old = samples[baseline]
    print("STAGE", tag, "SEED", seed, "N", len(old), "old_wins", sum(old), flush=True)
    for name, data in samples.items():
        if name == baseline:
            continue
        rescued, regressed, difference, half = paired(data, old)
        witness = next((seed+i for i,(a,b) in enumerate(zip(data,old))
                        if not a and b), None)
        print(name, "wins", sum(data), "delta_pp", round(difference,4),
              "paired95half_pp", round(half,4), "rescues", rescued,
              "regressions", regressed, "regression_seed", witness, flush=True)


def run():
    old = champion()
    options = {
        "seat_zero_win": BeliefEndgame(old, "zero", 16, "win", True),
        "seat_target_win": BeliefEndgame(old, "target", 16, "win", True),
        "all_win": BeliefEndgame(old, "all", 16, "win", True),
        "all_hybrid": BeliefEndgame(old, "all", 16, "hybrid", True, 0.0),
        "all_progress": BeliefEndgame(old, "all", 16, "progress", True, 0.0),
        "all_win_no_absence": BeliefEndgame(old, "all", 16, "win", False),
        "all_win_margin": BeliefEndgame(old, "all", 16, "win", True, 0.125),
    }
    training = cohort(76000000, 1200, {"old": old, **options}, audit=20)
    report("TRAIN_ONLY", 76000000, training)
    ranked = sorted(options, key=lambda name: (-sum(training[name]), name))
    selected = ranked[:2]
    print("FROZEN", selected, flush=True)
    # Always include a seat-limited and unconstrained ablation in the
    # untouched cohorts, even if neither was a finalist.
    frozen = {"old": old}
    for name in selected + ["seat_zero_win", "all_win_no_absence"]:
        frozen[name] = options[name]
    val = cohort(76100000, 10000, frozen, audit=50)
    report("UNTOUCHED", 76100000, val)
    rep = cohort(76200000, 10000, frozen, audit=50)
    report("SKEPTICAL", 76200000, rep)
    for name in frozen:
        if name != "old":
            a = val[name] + rep[name]
            b = val["old"] + rep["old"]
            print("COMBINED", name, "wins", sum(a), "old_wins", sum(b),
                  "n", len(a), "paired_stats", paired(a,b), flush=True)
    print("COMPLETE", flush=True)


if __name__ == "__main__":
    run()
