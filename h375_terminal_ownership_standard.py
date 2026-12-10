"""H375: new playable public-ownership terminal protocols for STANDARD 4/5/6.

All information seen by a player: own hand, target, attributable public
history, fixed player count/seat and optional local RNG. The omniscient
postcut oracle is used ONLY in the offline evaluator, never in decision logic.
Entire changed-policy continuation is coherent and non-Bayesian; no old
physical-deck posterior is silently reused after changing the opening.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
import json
from random import Random

from game import deal, play
from h373_private_safe_filler_standard import H373Opening, CUT, ROUNDS, SIZES
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h196_bidirectional_six import exact_paired_p
from final_round_reservation import independent_replay
from standard_champions import champion_standard

OPENINGS = ("reference", "resource_reroute", "near_budget")
TAILS = ("min", "frontier", "owned")
ARMS = tuple(f"{a}_{b}" for a in OPENINGS for b in TAILS)
BASES = {4: 20374600000, 5: 20374610000, 6: 20374620000}


def terminal_choice(players, hand, target, history, seat, mode):
    """Last two rows: deterministic, own-private and public-attributable only."""
    if not hand or players not in BASES or mode not in TAILS:
        raise ValueError("registered standard count/mode and nonempty own hand")
    if mode == "min":
        return min(hand)
    useful = sorted({r for r in hand if r >= target})
    if mode == "frontier":
        return useful[0] if useful else min(hand)
    assert mode == "owned"
    public = Counter(r for _before, moves, _after in history
                     for _seat, r in moves)
    own = Counter(hand)
    # Public last-copy certificate, or private numerical monopoly:
    # globally no other currently held target copy can be played.
    if target in own and (public[target] == 2 or
                          (public[target] == 1 and own[target] >= 2)):
        return target
    owner = lambda rank: (rank - 1 + len(history)) % players
    # Only one designated target claimant. Last-copy overrides assignment.
    if target in own and owner(target) == seat:
        return target
    # Attempt collision avoidance by selecting assigned future live ranks.
    owned_live = [r for r in useful if owner(r) == seat and public[r] < 3]
    if owned_live:
        # Prefer nearby unspent ranks, not the publicly nearly exhausted
        # far-away ranks that H370 found to die prematurely.
        return min(owned_live, key=lambda r: (public[r] == 2, r-target))
    obsolete = [r for r in set(hand) if r < target]
    if obsolete:
        return min(obsolete)
    # When the designated seat has no assigned legal candidate, a spillover
    # fallback is necessary; use smallest not-yet-exhausted rank.
    remaining = [r for r in useful if public[r] < 3]
    return remaining[0] if remaining else min(hand)


@dataclass(frozen=True)
class H375Strategy:
    players: int
    opening: str
    terminal: str

    def __post_init__(self):
        if self.players not in BASES or self.opening not in OPENINGS or self.terminal not in TAILS:
            raise ValueError("H375 is limited to frozen 4/5/6 policies")

    def __call__(self, hand, target, history, seat, rng):
        if len(history) < CUT[self.players]:
            return H373Opening(self.players, self.opening)(
                hand, target, history, seat, rng)
        return terminal_choice(self.players, hand, target, history,
                               seat, self.terminal)


def compare(a, b):
    assert len(a) == len(b)
    r = sum(x == 1 and y == 0 for x, y in zip(a, b))
    l = sum(x == 0 and y == 1 for x, y in zip(a, b))
    return {"rescues": r, "regressions": l,
            "delta_pp": 100 * (r - l) / len(a),
            "exact_p_two_sided": exact_paired_p(r, l)}


def cohort(players, offset, n=300, audit=300):
    if players not in BASES or offset not in (0, 10000) or n != 300:
        raise ValueError("H375 registered 2x300 development source only")
    if not 0 <= audit <= n:
        raise ValueError("audit count")
    decisions = {arm: bytearray(n) for arm in ARMS}
    decisions["champion"] = bytearray(n)
    oracle = {mode: bytearray(n) for mode in OPENINGS}
    openings_changed = Counter()
    physical_dead = Counter()
    first_witness = {}
    strategies = {
        arm: H375Strategy(players, opening, terminal)
        for opening in OPENINGS for terminal in TAILS
        for arm in (f"{opening}_{terminal}",)
    }
    champion = champion_standard(players)
    for i in range(n):
        seed = BASES[players] + offset + i
        physical = deal(players, Random(seed))
        assert tuple(map(len, physical)) == SIZES[players]
        prefixes = {}
        for opening in OPENINGS:
            # Source game's own action logic, not a privileged policy input.
            target, trace, residual = opening_only(
                physical, players, H375Strategy(players, opening, "min"))
            feasible = bool(omniscient_two_rounds(target, residual))
            oracle[opening][i] = int(feasible)
            physical_dead[opening] += int(fatal_public_rank(target, trace))
            assert not fatal_public_rank(target, trace) or not feasible
            prefixes[opening] = trace
        for opening in OPENINGS[1:]:
            openings_changed[opening] += int(
                prefixes[opening] != prefixes["reference"])
        for arm, policy in strategies.items():
            opening = policy.opening
            actual, hist = play(physical, policy, Random(seed+10000000),
                                trace=True, cards_per_turn=1)
            decisions[arm][i] = int(actual)
            assert hist[:len(prefixes[opening])] == prefixes[opening], (seed, arm)
            assert not actual or oracle[opening][i], (seed, arm)
            assert len(hist) <= ROUNDS[players]
            assert all(tuple(s for s, _v in moves) == tuple(range(players))
                       for _t, moves, _a in hist)
            if i < audit:
                assert (independent_replay(physical, hist) > 10) == actual
        actual, hist = play(physical, champion, Random(seed+10000000),
                            trace=True, cards_per_turn=1)
        decisions["champion"][i] = int(actual)
        assert len(hist) <= ROUNDS[players]
        if i < audit:
            assert (independent_replay(physical, hist) > 10) == actual
        for arm in ARMS:
            if decisions[arm][i] != decisions["champion"][i]:
                kind = "_rescue" if decisions[arm][i] else "_regression"
                first_witness.setdefault(arm + kind, seed)
        if (i+1) % 100 == 0:
            print("H375_PROGRESS", players, offset, i+1, flush=True)
    output = {
        "experiment": "H375", "players": players,
        "start": BASES[players] + offset, "count": n,
        "qualified_champion": {
            "wins": sum(decisions["champion"]),
            "flags_hex": bytes(decisions["champion"]).hex()},
        "opening_physical_feasibility": {
            mode: {"possible": sum(oracle[mode]),
                   "publicly_extinct": physical_dead[mode],
                   "changed_vs_reference": openings_changed[mode],
                   "flags_hex": bytes(oracle[mode]).hex()}
            for mode in OPENINGS},
        "strategies": {
            arm: {"actual_wins": sum(decisions[arm]),
                  "flags_hex": bytes(decisions[arm]).hex(),
                  "paired_vs_champion": compare(decisions[arm],
                                                decisions["champion"]),
                  "paired_opening_vs_reference_same_tail": compare(
                      decisions[arm], decisions["reference_"+arm.split("_")[-1]])
                  }
            for arm in ARMS},
        "first_actual_witnesses": first_witness,
        "restriction": "Developing cohorts only. Omniscient ceiling external. Candidate continuation is own/public-only, no borrowed Bayesian posterior. No champion promotion without independent two-block p<.0025 criterion and then untouched holdouts.",
    }
    return output


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--players", type=int, required=True, choices=(4, 5, 6))
    p.add_argument("--offset", type=int, required=True, choices=(0,10000))
    a = p.parse_args()
    print("H375_COMPLETE", json.dumps(cohort(a.players, a.offset),
                                      sort_keys=True), flush=True)
