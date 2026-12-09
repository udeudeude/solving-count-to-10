"""H361: H360 full-cover SIX opening plus publicly provable last-copy phase rescue.

Prospectively frozen at H361_FROZEN_PHASE_RESCUE_FULL_COVER_SIX.md.
Changed second/third moves have their OWN original initial-deal posterior.
A live policy sees only own private hand and public attributable history.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random
import argparse
import json

from game import deal, play
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from h348_single_nominee_safe_chart_six import H348CoherentSix
from h360_five_rank_full_cover_six import H360Opening, H360CoherentSix
from standard_champions import champion_standard

MODES = ("phase2", "phase23")
STARTS = (17141000000, 17142000000)
GAMES = 300
CAP = 10000


def authorization(hand, target, history, seat, intended, mode):
    """Proof-safe intervention (own cards + public exposure), or old action.

    Round 2/3 target-copy exposure zero: one nominee or private triple.
    Exposure two: surviving single copy is guaranteed unique.
    Exposure one/three: preserve the original action; no safety claim.
    """
    if mode not in MODES or not 0 <= seat < 6:
        raise ValueError("preagreed SIX phase mode and valid seat only")
    phase = len(history)
    if phase not in ((1,) if mode == "phase2" else (1, 2)):
        return intended
    if target not in hand:
        return intended
    used = Counter(value for _before, moves, _after in history
                   for _s, value in moves)
    exposure = used[target]
    if exposure == 2:
        return target
    if exposure != 0:
        return intended
    nominee = (target - 1 + phase) % 6
    if seat == nominee or hand.count(target) == 3:
        return target
    if intended != target:
        return intended
    # Every round-2 hand has four cards; every round-3 hand has three.
    # If target is monopolized by this player it was already authorized.
    others = tuple(v for v in hand if v != target)
    if not others:
        raise AssertionError("no legal alternative for unauthorized singleton")
    counts = Counter(hand)
    return min(others, key=lambda v: (
        v >= target, -counts[v], v))


@dataclass(frozen=True)
class H361Opening:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("H361 unregistered opening mode")

    def __call__(self, hand, target, history, seat, rng):
        base = H360Opening("resource")
        intended = base(hand, target, history, seat, rng)
        return authorization(hand, target, history, seat, intended, self.mode)


@lru_cache(maxsize=180)
def h361_plan(public, mode):
    if len(public) != 3 or mode not in MODES:
        raise ValueError("H361 SIX complete-three-round public cutoff")
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h361_" + mode,
        "initial", "portfolio")


@dataclass(frozen=True)
class H361CoherentSix:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("H361 coherent mode not frozen")

    def __call__(self, hand, target, history, seat, rng):
        opening = H361Opening(self.mode)
        if len(history) != 3 or len(hand) != 2:
            return opening(hand, target, history, seat, rng)
        tables, mass, score = h361_plan(tuple(history), self.mode)
        if not tables:
            return opening(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H361 original posterior omitted own pair",
                                  self.mode, seat, own))
        if not (0 <= score[1] <= score[2] <= mass):
            raise AssertionError("H361 fourth-round optimizer regressed")
        chosen = tables[seat][own]
        if chosen not in hand:
            raise AssertionError("H361 selected unavailable private card")
        return chosen


def exact_p(a, b):
    n = a + b
    return min(1.0, 2 * sum(comb(n, j) for j in
               range(min(a, b) + 1)) / 2**n) if n else 1.0


def cohort(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("not a registered H361 original physical cohort")
    policies = {
        "H196": champion_standard(6),
        "H348_promote2": H348CoherentSix("promote2"),
        "H360_resource": H360CoherentSix("resource"),
        "H361_phase2": H361CoherentSix("phase2"),
        "H361_phase23": H361CoherentSix("phase23"),
        "H361_phase23_weak": H361Opening("phase23"),
    }
    stats, witnesses = Counter(), {}
    reference_arms = ("H196", "H348_promote2", "H360_resource",
                      "H361_phase23_weak")
    for i in range(games):
        seed = start + i
        original = deal(6, Random(seed))
        assert tuple(map(len, original)) == (5,) * 6
        assert Counter(v for h in original for v in h) == Counter(
            {r: 3 for r in range(1, 11)})
        outcomes, transcripts = {}, {}
        for name, policy in policies.items():
            won, trace = play(original, policy, Random(seed + 10_000_000),
                              cards_per_turn=1, trace=True)
            if i < audit:
                assert (independent_replay(original, trace) > 10) == won
            assert len(trace) <= 5
            if not won:
                assert len(trace) == 5
            assert all(tuple(seat for seat, _v in moves) == tuple(range(6))
                       for _t, moves, _a in trace)
            outcomes[name], transcripts[name] = bool(won), trace
            stats[name + "_wins"] += int(won)
            shown = Counter()
            for ridx, (before, moves, after) in enumerate(trace):
                if ridx in (1, 2):
                    exposure = shown[before]
                    stats[name + "_r" + str(ridx + 1)
                          + "_phase_" + str(exposure)] += 1
                    if name.startswith("H361_") and name != "H361_phase23_weak":
                        if ridx == 1 or name == "H361_phase23":
                            if exposure in (0, 2):
                                claims = sum(v == before for _s, v in moves)
                                assert claims <= 1, ("H361 collision", seed, name,
                                                     ridx, before)
                                if exposure == 2:
                                    assert claims == 1, ("unique live copy missed",
                                                         seed, name, ridx, before)
                                stats[name + "_certified_claims"] += claims
                shown.update(v for _seat, v in moves)
                if ridx == 2 and after <= 10:
                    dead = any(shown[r] == 3 for r in range(after, 11))
                    stats[name + "_third_round_necessary_dead"] += int(dead)
            if len(trace) > 3 and name in ("H361_phase2", "H361_phase23"):
                public = tuple(trace[:3])
                mode = name.replace("H361_", "")
                table, mass, info = h361_plan(public, mode)
                stats[name + "_posterior_eligible"] += int(bool(table))
                stats[name + "_posterior_capped"] += int(
                    not table and info[0] > CAP)
                if table:
                    stats[name + "_posterior_strict_gain"] += int(
                        info[2] > info[1])
                    if i < audit:
                        remaining = [list(h) for h in original]
                        for _before, moves, _after in public:
                            for seat, value in moves:
                                remaining[seat].remove(value)
                        for seat, own_hand in enumerate(remaining):
                            own = tuple(sorted(own_hand))
                            assert len(own) == 2
                            assert prior_play_compatible(
                                H361Opening(mode), own, public, seat)
                            assert own in table[seat]
                            assert dict(trace[3][1])[seat] == table[seat][own]
        assert transcripts["H361_phase23"][:3] == transcripts[
            "H361_phase23_weak"][:3]
        assert transcripts["H360_resource"][0] == transcripts["H361_phase2"][0]
        assert transcripts["H360_resource"][0] == transcripts["H361_phase23"][0]
        stats["phase2_changed_prefix_vs_h360"] += int(
            transcripts["H361_phase2"][:3] !=
            transcripts["H360_resource"][:3])
        stats["phase23_changed_prefix_vs_h360"] += int(
            transcripts["H361_phase23"][:3] !=
            transcripts["H360_resource"][:3])
        for mode in MODES:
            name = "H361_" + mode
            for base in reference_arms + (("H361_phase23",)
                                          if mode == "phase2" else ("H361_phase2",)):
                if base == name:
                    continue
                key = name + "_vs_" + base
                if outcomes[name] and not outcomes[base]:
                    stats[key + "_rescues"] += 1
                    witnesses.setdefault(key + "_rescue", seed)
                if outcomes[base] and not outcomes[name]:
                    stats[key + "_regressions"] += 1
                    witnesses.setdefault(key + "_regression", seed)
        stats["games"] += 1
        if (i + 1) % 50 == 0:
            print("H361_PROGRESS", start, i+1, {
                name: stats[name + "_wins"] for name in policies}, flush=True)
    pair = {}
    for mode in MODES:
        name = "H361_" + mode
        pair[name] = {}
        for base in reference_arms + (("H361_phase23",)
                                      if mode == "phase2" else ("H361_phase2",)):
            if base == name:
                continue
            key = name + "_vs_" + base
            a, b = stats[key + "_rescues"], stats[key + "_regressions"]
            pair[name][base] = dict(rescues=a, regressions=b,
                                     two_sided_exact_p=exact_p(a, b))
    result = dict(players=6, start=start, games=games,
                  original_30_card_deck=True,
                  independently_replayed_all=(audit == games),
                  reference_ids=("h361_phase2", "h361_phase23"),
                  untouched_holdouts_used=False, stats=dict(sorted(stats.items())),
                  paired=pair, witnesses=witnesses)
    print("H361_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("start", type=int, choices=STARTS)
    ap.add_argument("games", nargs="?", type=int, default=GAMES)
    ap.add_argument("--audit", type=int, default=GAMES)
    args = ap.parse_args()
    cohort(args.start, args.games, args.audit)
