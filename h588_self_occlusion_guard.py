"""H588: private self-occlusion theorem and legal STANDARD champion guard.

No policy receives opponents' unplayed hands. The first changed action can occur
only when the original champion has just rendered victory mathematically
impossible, so the guard is pointwise nonregressive, not necessarily better.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard


def public_spent(history):
    return Counter(v for _before, moves, _after in history for _seat, v in moves)


def self_occluded_gap(hand, target, history, proposed):
    """Ranks held exclusively by this seat that block proposed last copy.

    A proposed future rank r has two publicly spent copies and hence this
    proposed card is its final physical copy. If another still-needed q<r is
    privately monopolized by the same actor, q cannot appear in this row.
    Thus r cannot count now, and cannot ever count later: a definite loss.
    """
    if not isinstance(proposed, int) or not 1 <= target < proposed <= 10:
        return ()
    spent = public_spent(history)
    if spent[proposed] != 2:
        return ()
    owned = Counter(hand)
    if owned[proposed] != 1:
        raise ValueError("proposed last copy conflicts with private stock")
    return tuple(q for q in range(target, proposed)
                 if owned[q] and owned[q] == 3 - spent[q])


def alternative(hand, target, history, proposed, gap, mode):
    if mode == "bridge":
        return gap[0]
    if mode != "shelter":
        raise ValueError("unknown policy mode")
    if gap[0] == target:
        return target
    spent = public_spent(history)
    owned = Counter(hand)
    other = sorted(set(hand) - {proposed} - set(gap))
    obsolete = [v for v in other if v < target]
    if obsolete:
        return obsolete[0]
    noncritical = [v for v in other if spent[v] < 2 and
                   owned[v] < 3 - spent[v]]
    if noncritical:
        return noncritical[0]
    return gap[0]


@dataclass
class H588Guard:
    players: int
    mode: str

    def __post_init__(self):
        if self.players not in (4, 5, 6) or self.mode not in ("bridge", "shelter"):
            raise ValueError("FOUR/FIVE/SIX STANDARD, two fixed modes")
        # One private-policy object per original game. H398's per-seat
        # private memory remains isolated: no shared action-changing state.
        self.incumbent = champion_standard(self.players)
        self.fallbacks = 0  # offline diagnostic only, NEVER read in action logic

    def __call__(self, hand, target, history, seat, rng):
        try:
            proposed = self.incumbent(hand, target, history, seat, rng)
        except (AssertionError, ValueError):
            # An altered public trace can be outside the frozen baseline
            # posterior. This deterministic fallback is NOT a posterior.
            self.fallbacks += 1
            return min((v for v in hand if v >= target), default=min(hand))
        gap = self_occluded_gap(hand, target, history, proposed)
        if not gap:
            return proposed
        choice = alternative(hand, target, history, proposed, gap, self.mode)
        assert choice in hand and choice != proposed
        return choice


def paired(variant, incumbent):
    r = sum(a and not b for a, b in zip(variant, incumbent))
    l = sum(b and not a for a, b in zip(variant, incumbent))
    n = len(incumbent)
    m = r + l
    p = (min(1., 2 * sum(comb(m, i) for i in range(min(r, l) + 1)) /
             (2 ** m)) if m else 1.)
    return dict(rescues=r, regressions=l, delta_pp=100*(r-l)/n,
                exact_p_two_sided=p)


def residual(original, history):
    remaining = [list(h) for h in original]
    for _target, moves, _after in history:
        for seat, value in moves:
            remaining[seat].remove(value)
    return remaining


def first_change_certificate(original, old, new):
    """Independently audit FIRST divergence: all earlier public rows identical."""
    for index in range(min(len(old), len(new))):
        if old[index] == new[index]:
            continue
        assert old[index][0] == new[index][0]
        before, old_moves, _old_after = old[index]
        _before, new_moves, _new_after = new[index]
        assert tuple(s for s, _ in old_moves) == tuple(range(len(original)))
        assert tuple(s for s, _ in new_moves) == tuple(range(len(original)))
        hands = residual(original, old[:index])
        changed = []
        for (seat, proposal), (_same_seat, actual) in zip(old_moves, new_moves):
            if proposal != actual:
                gap = self_occluded_gap(hands[seat], before, old[:index], proposal)
                assert gap, ("uncertified earliest deviation", seat, index,
                             proposal, actual, old[:index])
                changed.append((seat, proposal, actual, gap))
        assert changed
        return index, changed
    assert old == new, "mismatched trace lengths before any action change"
    return None, ()


def cohort(players, start, games, audit):
    if players not in (4, 5, 6) or games < 2 or not 0 <= audit <= games:
        raise ValueError("strict original STANDARD cohort request")
    names = ("champion", "bridge", "shelter")
    flags = {key: bytearray(games) for key in names}
    first = {}
    counters = Counter()
    for k in range(games):
        seed = start + k
        original = deal(players, Random(seed))
        assert Counter(v for hand in original for v in hand) == Counter({v:3 for v in range(1, 11)})
        assert tuple(map(len, original)) == ((8,8,7,7) if players == 4 else (30//players,)*players)
        policies = dict(champion=champion_standard(players),
                        bridge=H588Guard(players, "bridge"),
                        shelter=H588Guard(players, "shelter"))
        histories = {}
        for name, policy in policies.items():
            won, history = play(original, policy, Random(seed+10_000_000),
                                cards_per_turn=1, trace=True)
            flags[name][k] = int(won)
            histories[name] = history
            assert len(history) <= {4:7,5:6,6:5}[players]
            if k < audit:
                assert (independent_replay(original, history) > 10) == won
                assert all(tuple(seat for seat, _ in moves) == tuple(range(players))
                           for _t, moves, _a in history)
        for name in names[1:]:
            first_index, changed = first_change_certificate(
                original, histories["champion"], histories[name])
            if first_index is not None:
                counters[name+"_changed_games"] += 1
                counters[name+"_first_deviations"] += len(changed)
                assert not flags["champion"][k], ("NONREGRESSION VIOLATION", players, seed, name)
                first.setdefault(name+"_changed", dict(seed=seed, round=first_index+1,
                    moves=[(s, p, a, list(g)) for s,p,a,g in changed]))
            counters[name+"_posterior_fallbacks"] += policies[name].fallbacks
            if flags[name][k] and not flags["champion"][k]:
                first.setdefault(name+"_rescue", seed)
        if (k+1) % 50 == 0:
            print("H588_PROGRESS",players,start,k+1,flush=True)
    out = dict(experiment="H588", players=players, start=start, games=games,
        original_deck=True, physical_replay_count=audit*len(names),
        wins={x:int(sum(flags[x])) for x in names},
        comparisons={x:paired(flags[x], flags["champion"]) for x in names[1:]},
        mechanisms=dict(counters), first_witnesses=first,
        flags_hex={x:bytes(flags[x]).hex() for x in names},
        disclaimer="Development seeds, first-change death certificate; no full-hand access in policies, no untouched champion holdout, no posterior calibration off-support.")
    print("H588_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--games", type=int, default=300)
    parser.add_argument("--audit", type=int, default=300)
    args = parser.parse_args()
    cohort(args.players,args.start,args.games,args.audit)
