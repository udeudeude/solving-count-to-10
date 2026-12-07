"""H203: learn rank-one ownership from public FIRST-ROUND collateral.

The classifier is fitted *before* any evaluation, on disjoint original
physical deals. It is a preagreed public codebook, not a postdeal discussion.
The live one-card policy observes ONLY own hand and attributable public plays.
No learned label or opponent card is ever supplied to a live policy.

All physical-feasibility calculations are strictly OFFLINE evaluation.
"""
import argparse
from collections import Counter
from functools import lru_cache
from math import comb, log, log2
from random import Random

from game import deal, play
from h186_count_certificate_standard import (
    CountCertificateCharter, SIZES, CHARTERS,
)
from h202_zero_claim_rescue_standard import (
    H202ZeroClaimCharter, SCHEDULE, paired_p,
)
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay
from standard_champions import champion_standard

TRAIN_START = {5: 1140500000, 6: 1140600000}
TRAIN_COUNT = 60000
VALIDATION_STARTS = {
    5: (1141500000, 1142500000),
    6: (1141600000, 1142600000),
}
PHYSICAL_STARTS = {
    4: (1143400000, 1144400000),
    5: (1143500000, 1144500000),
    6: (1143600000, 1144600000),
}


def outside(players):
    return tuple(s for s in range(players) if s not in CHARTERS[players])


def public_first_round(hands, policy):
    """Independent first-round replay, with original legal policy inputs."""
    return tuple((s, policy(tuple(hand), 1, (), s, Random(0)))
                 for s, hand in enumerate(hands))


def zero_claim_world(hands, moves, players):
    if any(v == 1 for _seat, v in moves):
        return False
    # This conclusion uses only the proved H186 opening charter; the
    # following private ownership check is OFFLINE skeptical verification.
    assert sum(h.count(1) for h in hands) == 3
    assert all(hands[s].count(1) == 1 for s in outside(players)
               if hands[s].count(1))
    assert sum(int(hands[s].count(1) == 1) for s in outside(players)) == 3
    assert all(hands[s].count(1) == 0 for s in CHARTERS[players])
    return True


def fit_model(players, start, count):
    """Train predeal rank conditional likelihoods on disjoint physical deals."""
    if players not in (5, 6) or count < 100:
        raise ValueError("passive inference for five/six, training >= 100")
    ref = CountCertificateCharter(players, "count_rotate_certificate")
    counts = Counter()
    totals = Counter()
    zero = 0
    for seed in range(start, start + count):
        hands = deal(players, Random(seed))
        moves = public_first_round(hands, ref)
        if not zero_claim_world(hands, moves, players):
            continue
        zero += 1
        for seat, value in moves:
            if seat not in outside(players):
                continue
            label = int(hands[seat].count(1) == 1)
            counts[(seat, label, value)] += 1
            totals[(seat, label)] += 1
    assert zero > 0
    scores = {}
    information_bits = {}
    for seat in outside(players):
        n1, n0 = totals[(seat, 1)], totals[(seat, 0)]
        assert n1 and n0, (players, seat, n1, n0)
        for value in range(2, 11):
            p1 = (counts[(seat, 1, value)] + 0.5) / (n1 + 4.5)
            p0 = (counts[(seat, 0, value)] + 0.5) / (n0 + 4.5)
            scores[(seat, value)] = log(p1 / p0)
        n = n1 + n0
        bits = 0.0
        for label in (0, 1):
            nl = totals[(seat, label)]
            for value in range(2, 11):
                c = counts[(seat, label, value)]
                nv = counts[(seat, 0, value)] + counts[(seat, 1, value)]
                if c:
                    bits += c/n * log2((c*n)/(nl*nv))
        information_bits[seat] = bits
    return scores, zero, information_bits


@lru_cache(maxsize=2)
def predeal_model(players):
    return fit_model(players, TRAIN_START[players], TRAIN_COUNT)[0]


def public_claimant(players, first_moves, model=None):
    """Entire decision uses public attributable rank values and seat only."""
    if players == 4:
        return 1  # Three noncharter seats all hold rank one after zero claims.
    if players not in (5, 6):
        raise ValueError("primary STANDARD player counts only")
    assert len(first_moves) == players
    assert all(v != 1 for _seat, v in first_moves)
    assert tuple(s for s, _v in first_moves) == tuple(range(players))
    model = predeal_model(players) if model is None else model
    candidates = outside(players)
    # Low seat is the deterministic tie-break, matching H202's convention.
    return max(candidates, key=lambda seat: (
        model[(seat, dict(first_moves)[seat])], -seat))


class H203PassiveCollateral:
    """Legal adaptive player: no opponent hidden hand or oracle is consulted."""
    def __init__(self, players, model=None):
        if players not in SIZES:
            raise ValueError("4/5/6 STANDARD only")
        self.players = players
        self.model = model
        self.reference = H202ZeroClaimCharter(players)

    def __call__(self, hand, target, history, seat, rng):
        ordinary = self.reference(hand, target, history, seat, rng)
        if target != 1 or not history or len(history) > 2:
            return ordinary
        if any(v == 1 for _s, v in history[0][1]):
            return ordinary
        initial_pick = public_claimant(self.players, history[0][1], self.model)
        if len(history) == 1:
            claimant = initial_pick
        else:
            # If the first attempt at rank one was unsuccessful, the chosen
            # seat lacked rank one. The other three noncharter seats have one.
            claimant = next(s for s in outside(self.players) if s != initial_pick)
        if seat == claimant and 1 in hand:
            return 1
        if ordinary != 1:
            return ordinary
        remaining = sorted(set(hand) - {1})
        assert remaining, "still active unassigned rank-one holder needs collateral"
        copies = Counter(hand)
        doubles = [v for v in remaining if copies[v] >= 2]
        return doubles[0] if doubles else remaining[-1]


def validate(players, start, n=40000, model=None):
    if players not in (5, 6):
        raise ValueError("only five/six can have uncertain first-round claimant")
    model = predeal_model(players) if model is None else model
    ref = CountCertificateCharter(players, "count_rotate_certificate")
    counts = Counter()
    witnesses = {}
    for k in range(n):
        seed = start + k
        hands = deal(players, Random(seed))
        moves = public_first_round(hands, ref)
        if not zero_claim_world(hands, moves, players):
            continue
        counts["zero_worlds"] += 1
        old = SCHEDULE[players][0]
        new = public_claimant(players, moves, model)
        old_hit = int(1 in hands[old])
        new_hit = int(1 in hands[new])
        counts["fixed_success"] += old_hit
        counts["public_success"] += new_hit
        counts["changed"] += int(old != new)
        if new_hit and not old_hit:
            counts["rescues"] += 1
            witnesses.setdefault("rescued", seed)
        if old_hit and not new_hit:
            counts["regressions"] += 1
            witnesses.setdefault("regressed", seed)
    z = counts["zero_worlds"]
    assert z > 0
    print("H203_PASSIVE_HOLDOUT", players, start, n,
          dict(counts), "fixed_conditional_pct", 100*counts["fixed_success"]/z,
          "learned_conditional_pct", 100*counts["public_success"]/z,
          "overall_early_gain_pp",
          100*(counts["public_success"]-counts["fixed_success"])/n,
          "exact_p", paired_p(counts["rescues"], counts["regressions"]),
          "witnesses", witnesses, flush=True)
    return counts


def physical_cohort(players, start, n=1000, audit=6, model=None):
    policies = {
        "champion": champion_standard(players),
        "rotating": CountCertificateCharter(players, "count_rotate_certificate"),
        "fixed": H202ZeroClaimCharter(players),
        "passive": H203PassiveCollateral(players, model),
    }
    possible = {name: bytearray(n) for name in policies}
    progress = Counter()
    witnesses = {}
    for k in range(n):
        seed = start + k
        hands = deal(players, Random(seed))
        assert tuple(map(len, hands)) == SIZES[players]
        openings = {}
        for name, rule in policies.items():
            target, public, residual = opening_only(hands, players, rule)
            feasible = omniscient_two_rounds(target, residual)
            assert not fatal_public_rank(target, public) or not feasible
            possible[name][k] = int(feasible)
            openings[name] = public
            progress[(name, "advanced_by_second")] += int(
                any(after > 1 for _before, _moves, after in public[:2]))
            if k < audit:
                actual, full = play(hands, rule, Random(seed+10000000),
                                    trace=True, cards_per_turn=1)
                assert full[:len(public)] == public, (players, seed, name)
                assert (independent_replay(hands, full) > 10) == actual
                assert not actual or feasible
        assert openings["fixed"][0] == openings["passive"][0]
        if openings["fixed"] != openings["passive"]:
            progress["changed_public_opening"] += 1
        for other in ("fixed", "rotating", "champion"):
            if possible["passive"][k] and not possible[other][k]:
                witnesses.setdefault(other+"_rescue", seed)
            if possible[other][k] and not possible["passive"][k]:
                witnesses.setdefault(other+"_loss", seed)
        if (k+1) % 500 == 0:
            print("H203_PHYSICAL_PROGRESS", players, start, k+1, flush=True)
    print("H203_PHYSICAL", players, start, n,
          "feasible", {key:sum(x) for key,x in possible.items()},
          "early", {key:v for key,v in progress.items()},
          "witnesses", witnesses, flush=True)
    for other in ("fixed", "rotating", "champion"):
        rescues = sum(new and not old for new,old in
                      zip(possible["passive"], possible[other]))
        losses = sum(old and not new for new,old in
                     zip(possible["passive"], possible[other]))
        print("H203_PHYSICAL_PAIRED", players, start, "vs", other,
              "rescues", rescues, "regressions", losses,
              "delta_pp", 100*(rescues-losses)/n,
              "exact_p", paired_p(rescues, losses), flush=True)
    return possible


def run(players):
    if players not in SIZES:
        raise ValueError("4/5/6 STANDARD only")
    model = None
    if players in (5, 6):
        model, zero, bits = fit_model(
            players, TRAIN_START[players], TRAIN_COUNT)
        print("H203_TRAIN", players, TRAIN_START[players], TRAIN_COUNT,
              "zero_worlds", zero, "mutual_information_bits_by_seat",
              bits, "log_likelihood_scores", model, flush=True)
        for start in VALIDATION_STARTS[players]:
            validate(players, start, 40000, model)
    for start in PHYSICAL_STARTS[players]:
        physical_cohort(players, start, 1000, 6, model)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4,5,6))
    run(parser.parse_args().players)
