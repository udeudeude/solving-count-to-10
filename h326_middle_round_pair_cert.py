"""H326: collision-proof private pair certificates in SIX middle rounds.

Original 30-card SIX STANDARD game. First round H317 duplicate/cyclic.
Rounds 2/3: for exactly ONE publicly spent copy of the current target,
a public sole nominee or a privately certified two-copy holder may claim;
all others with a singleton target choose a different OWN card. Since all
SIX hands still have at least three cards, no compulsory collision exists.
Final two rounds use the correct H326 original-deck-conditioned posterior.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random
import argparse
import json

from game import deal, play
from h317_six_rank_firewall import H317Opening, H317CoherentSix
from h323_middle_round_codesign import H323Opening, H323CoherentSix
from standard_champions import champion_standard
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from h322_temporal_failure_atlas import examine, death_by

MODES = ("obsolete", "duplicate")
STARTS = (3621060000, 3622060000)
GAMES = 300
CAP = 10000


@dataclass(frozen=True)
class H326Opening:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("nonpreagreed H326 target charter")

    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0 <= seat < 6:
            raise ValueError("own active SIX private hand required")
        base = H323Opening("certificate")
        if not history:
            return H317Opening("duplicate_cyclic")(
                hand, target, history, seat, rng)
        intended = base(hand, target, history, seat, rng)
        if len(history) >= 3 or target > 10:
            return intended
        spent = Counter(card for _before, moves, _after in history
                        for _seat, card in moves)
        if spent[target] != 1 or target not in hand:
            return intended
        # After 1 or 2 rounds, every SIX hand has 4 or 3 cards,
        # so a singleton target is never the only physical option.
        copies = hand.count(target)
        owner = (target - 1 + len(history)) % 6
        if seat == owner or copies == 2:
            return target
        assert copies == 1 and len(hand) >= 3
        alternatives = [v for v in hand if v != target]
        assert alternatives
        counts = Counter(hand)
        if self.mode == "obsolete":
            return min(alternatives,
                       key=lambda v: (v >= target, -counts[v], v))
        return min(alternatives,
                   key=lambda v: (-counts[v], v >= target, v))


@lru_cache(maxsize=200)
def h326_plan(public, mode):
    if mode not in MODES or len(public) != 3:
        raise ValueError("bad H326 public cutoff")
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h326_" + mode,
        "initial", "portfolio")


@dataclass(frozen=True)
class H326CoherentSix:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("bad coherent H326 mode")

    def __call__(self, hand, target, history, seat, rng):
        opening = H326Opening(self.mode)
        if len(history) != 3 or len(hand) != 2:
            return opening(hand, target, history, seat, rng)
        tables, mass, stats = h326_plan(tuple(history), self.mode)
        if not tables:
            return opening(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H326 actual own pair omitted", seat, own))
        if not 0 <= stats[1] <= stats[2] <= mass:
            raise AssertionError("H326 expected team objective regressed")
        value = tables[seat][own]
        if value not in hand:
            raise AssertionError("H326 selected absent physical card")
        return value


def exact_paired_p(rescues, regressions):
    n = rescues + regressions
    return min(1.0, 2 * sum(comb(n, j)
                for j in range(min(rescues, regressions) + 1)) / 2 ** n
                ) if n else 1.0


def check_certificate_trace(trace):
    """Offline assertion, NOT used to select any player's real action."""
    spent = Counter()
    exposed = 0
    target_chosen = 0
    for rd, (target, moves, _after) in enumerate(trace):
        if rd in (1, 2) and spent[target] == 1:
            chosen = sum(value == target for _seat, value in moves)
            assert chosen <= 1, ("H326 pair charter collision", rd, target)
            exposed += 1
            target_chosen += int(chosen == 1)
        spent.update(value for _seat, value in moves)
    return exposed, target_chosen


def cohort(mode, start, games=GAMES, audit=GAMES):
    if mode not in MODES or start not in STARTS or not 2 <= games <= GAMES:
        raise ValueError("outside preregistered H326 development cohort")
    if not 0 <= audit <= games:
        raise ValueError("invalid physical replay audit")
    policies = {
        "H196": champion_standard(6),
        "H317": H317CoherentSix("duplicate_cyclic"),
        "H323": H323CoherentSix("certificate"),
        "weak": H326Opening(mode),
        "H326": H326CoherentSix(mode),
    }
    totals = Counter()
    witnesses = {}
    for i in range(games):
        seed = start + i
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,) * 6
        assert Counter(v for h in physical for v in h) == Counter(
            {v: 3 for v in range(1, 11)})
        traces, wins, infos = {}, {}, {}
        for label, policy in policies.items():
            won, trace = play(physical, policy, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
            traces[label], wins[label] = trace, won
            totals[label + "_wins"] += int(won)
            if i < audit:
                assert (independent_replay(physical, trace) > 10) == won
                assert all(tuple(seat for seat, _v in moves)
                           == tuple(range(6))
                           for _before, moves, _after in trace)
            info = examine(physical, trace, won)
            infos[label] = info
            for rd in (1, 2, 3):
                totals[label + "_alive_after_" + str(rd)] += int(
                    not death_by(info, rd))
        assert traces["H326"][:3] == traces["weak"][:3]
        assert traces["H326"][0] == traces["H317"][0]
        exposed, counted = check_certificate_trace(traces["H326"])
        totals["collision_protected_middle_opportunities"] += exposed
        totals["target_counted_on_protected_opportunities"] += counted
        totals["middle_transcript_diff_from_H323"] += int(
            traces["H326"][1:3] != traces["H323"][1:3])
        for base in ("H196", "H317", "H323", "weak"):
            if wins["H326"] and not wins[base]:
                totals["rescue_vs_" + base] += 1
                witnesses.setdefault("rescue_vs_" + base, seed)
            if wins[base] and not wins["H326"]:
                totals["regression_vs_" + base] += 1
                witnesses.setdefault("regression_vs_" + base, seed)
        if len(traces["H326"]) > 3:
            public = tuple(traces["H326"][:3])
            tables, mass, stats = h326_plan(public, mode)
            totals["eligible_public_plan"] += int(bool(tables))
            totals["capped_public_plan"] += int(
                not tables and stats[0] > CAP)
            if tables:
                assert 0 <= stats[1] <= stats[2] <= mass
                totals["strict_posterior_gain"] += int(stats[2] > stats[1])
                if i < audit:
                    remaining = [list(h) for h in physical]
                    for _before, moves, _after in public:
                        for seat, value in moves:
                            remaining[seat].remove(value)
                    for seat, hand in enumerate(remaining):
                        own = tuple(sorted(hand))
                        assert prior_play_compatible(
                            H326Opening(mode), own, public, seat)
                        assert own in tables[seat]
                        assert tables[seat][own] in own
        if (i + 1) % 50 == 0:
            print("H326_PROGRESS", mode, start, i + 1, flush=True)
    result = {
        "players": 6,
        "mode": mode,
        "start": start,
        "games": games,
        "totals": dict(sorted(totals.items())),
        "paired_p": {
            base: exact_paired_p(totals["rescue_vs_" + base],
                                 totals["regression_vs_" + base])
            for base in ("H196", "H317", "H323", "weak")
        },
        "witness_seeds": witnesses,
        "independent_original_physical_replay": audit == games,
        "correct_changed_original_deal_posterior": True,
        "untouched_championship_holdouts_used": False,
    }
    print("H326_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=MODES)
    p.add_argument("start", type=int, choices=STARTS)
    p.add_argument("games", type=int, nargs="?", default=GAMES)
    p.add_argument("--audit", type=int, default=GAMES)
    args = p.parse_args()
    cohort(args.mode, args.start, args.games, args.audit)
