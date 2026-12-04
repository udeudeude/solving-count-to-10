"""Phase-dependent private monopoly certificates in 4/5/6 STANDARD.

Question: Is a constant certificate horizon suboptimal because early rounds
need throughput while the final rounds need to conserve bridge cards?
Hypothesis is deliberately symmetric: early-narrow/late-wide and
early-wide/late-narrow are both admissible. Never choose from holdout results.

Training: 110000000+n*100000, 1200 consecutive deals per player count.
FROZEN independent paired holdouts, already specified before training:
  cohort A: 111000000+n*100000, 10000 deals per count
  cohort B: 112000000+n*100000, 10000 deals per count
The 3-player special variant is excluded from this study.

All policy information consists only of own hand, public attributable actions,
current target, and public round. Not a human-tested protocol, and NOT a
Bayesian endgame with a posterior conditioned on the modified opening.
"""
from dataclasses import dataclass
from random import Random
from game import deal, play
from public_inference import PublicInference
from search_multiplayer_protocols import paired
from final_round_reservation import independent_replay
from plurality_rescue import PluralityRescue
from five_exact import five_champion
from evolved_codebook import BookSix
from rebalanced_six import RebalancedSix

TRAIN_N = 1200
CONFIRM_N = 10000


@dataclass(frozen=True)
class HorizonSchedule:
    players: int
    early: int
    late: int
    switch: int

    def __post_init__(self):
        if self.players not in (4, 5, 6):
            raise ValueError("STANDARD counts only")
        if self.early not in (1, 3, 5) or self.late not in (1, 3, 5):
            raise ValueError("unsupported horizon")
        if self.switch not in (1, 2, 3, 4):
            raise ValueError("unsupported split")

    def __call__(self, hand, target, history, player, rng):
        horizon = self.early if len(history) < self.switch else self.late
        base = PublicInference(self.players, "cycle", "owner_certificate",
                               horizon)
        return base(hand, target, history, player, rng)


def human_base(n):
    return PublicInference(n, "cycle", "owner_certificate", 1 if n == 4 else 3)


def established_simple(n):
    return {4: PluralityRescue, 5: five_champion, 6: BookSix}[n]()


def candidate_names(n):
    # Deduplicate constant schedules and omit direct controls.
    out = {}
    for early in (1, 3, 5):
        for late in (1, 3, 5):
            if early == late:
                continue
            for switch in (1, 2, 3, 4):
                key = f"early{early}_late{late}_switch{switch}"
                out[key] = HorizonSchedule(n, early, late, switch)
    assert len(out) == 24
    return out


def cohort(n, start, count, policies, audit=0):
    out = {k: bytearray(count) for k in policies}
    for i in range(count):
        seed = start + i
        hands = deal(n, Random(seed))
        for name, policy in policies.items():
            if i < audit:
                won, history = play(hands, policy, Random(seed + 10000000),
                                    trace=True, cards_per_turn=1)
                assert (independent_replay(hands, history) > 10) == won
                for _before, choices, _after in history:
                    assert len(choices) == len({p for p, _ in choices})
            else:
                won = play(hands, policy, Random(seed + 10000000),
                           cards_per_turn=1)
            out[name][i] = int(won)
    return out


def report(n, stage, start, scores, reference):
    control = scores[reference]
    print("PHASE_HORIZON", n, stage, "seed", start,
          "count", len(control), "control", reference,
          "control_wins", sum(control), flush=True)
    for name, values in scores.items():
        resc, regress, gain, half = paired(values, control)
        # Combined cohorts do not have a contiguous seed range. Avoid
        # inventing meaningless "seed -1 + index" regression witnesses.
        first_regression = (next(
            (start + i for i, (a, b) in enumerate(zip(values, control))
             if b and not a), None) if start >= 0 else None)
        print("  ", name, "wins", sum(values), "rescue", resc,
              "regress", regress, "paired_gain_pp", round(100 * gain, 5),
              "paired_95_half_pp", round(100 * half, 5),
              "first_regression", first_regression, flush=True)


def training(n):
    start = 110000000 + n * 100000
    alternatives = candidate_names(n)
    scores = cohort(n, start, TRAIN_N,
                    {"base": human_base(n), **alternatives}, audit=8)
    top = sorted(alternatives, key=lambda x: (-sum(scores[x]), x))[:2]
    report(n, "training_top2", start,
           {"base": scores["base"], **{k: scores[k] for k in top}}, "base")
    print("FROZEN_SELECTED", n, top, flush=True)
    return {k: alternatives[k] for k in top}


def confirmation(n, selected):
    policies = {"base": human_base(n), "established_simple": established_simple(n),
                **selected}
    if n == 6:
        policies["rebalanced_simple"] = RebalancedSix()
    combined = {k: bytearray() for k in policies}
    for start in (111000000 + n * 100000, 112000000 + n * 100000):
        obs = cohort(n, start, CONFIRM_N, policies, audit=15)
        report(n, "untouched", start, obs, "base")
        for k in combined:
            combined[k].extend(obs[k])
    report(n, "combined_frozen", -1, combined, "base")
    print("CHAMPION_CAUTION", n, "no exact Bayesian posterior can be "
          "transferred to changed opening", flush=True)


def run():
    # Only standard 4-, 5-, 6-player games; no official 3-player optimization.
    for n in (4, 5, 6):
        chosen = training(n)
        confirmation(n, chosen)


if __name__ == "__main__":
    run()
