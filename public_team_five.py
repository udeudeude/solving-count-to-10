"""FIVE STANDARD: exact public-belief *team-wide* terminal coordinate ascent.

Every player independently reconstructs the SAME contingent action table from
four rounds of attributable public plays, the known physical deck, and the
preagreed protected opening policy. No real private opponent hands enter the
planner; each seat looks up its own pair only after the public table is built.

Unlike one-seat posterior optimization, the table covers all five seats'
possible local information sets. Serial conditional best responses weakly
increase the EXACT weighted expected number of wins over the reference on
each public transcript. This is *not* pointwise non-regression or a global
optimizer. A second pass searches for further improvement.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from policy_conditioned_posterior import actual_shield, ConditionedFifth


@lru_cache(maxsize=128)
def public_team_plan_five(history, order="forward", passes=2, start="shield"):
    """Return (immutable public lookup tables, physical mass, scores, flips).

    Scores use the SAME conditional weighted physical posterior. The pass
    order is public and predetermined. All enumerated hands are hypothetical.
    """
    history = tuple(history)
    if len(history) != 4 or order not in ("forward", "reverse", "best"):
        raise ValueError("requires four public rounds and a known seat order")
    if passes not in (1, 2, 3) or start not in ("shield", "conditioned"):
        raise ValueError("unsupported predeclared pass count or starting policy")
    if order == "best":
        forward = public_team_plan_five(history, "forward", passes, start)
        reverse = public_team_plan_five(history, "reverse", passes, start)
        return forward if forward[2][1] >= reverse[2][1] else reverse
    if any(len(moves) != 5 or tuple(p for p, _ in moves) != tuple(range(5))
           for _, moves, _ in history):
        raise ValueError("requires five attributable cards in each round")

    target = history[-1][2]
    shown = Counter(v for _, moves, _ in history for _, v in moves)
    surviving = tuple(3 - shown[v] for v in range(1, 11))
    if min(surviving) < 0 or sum(surviving) != 10:
        raise ValueError("public physical-card counts invalid")
    if any(surviving[v-1] == 0 for v in range(target, 11)):
        return ((), 0, (0, 0), 0)

    reference = actual_shield(5)
    first = reference if start == "shield" else ConditionedFifth(reference)
    pool = [v for v in range(1, 11) for _ in range(surviving[v-1])]
    options = []
    for player in range(5):
        admissible = []
        for pair in candidate_pairs(pool):
            if prior_play_compatible(reference, pair, history, player):
                try:
                    original = first(pair, target, history, player, Random(0))
                except AssertionError as exc:
                    if "actual policy makes observed transcript impossible" in str(exc):
                        continue  # zero-mass imaginary local pair, never a real world
                    raise
                if original not in pair:
                    raise AssertionError("hypothetical reference play illegal")
                admissible.append((pair, pair.index(original)))
        if not admissible:
            raise AssertionError(("no locally compatible public hand", player))
        options.append(tuple(admissible))

    # Each path represents physical-copy assignments to all residual pairs.
    # The multiplicity is a product of without-replacement combinatorial
    # factors, NOT an artificial uniform distribution over value partitions.
    worlds = []
    selected = [0] * 5

    def enumerate_world(player, left, weight):
        if player == 5:
            if not any(left):
                worlds.append((tuple(selected), weight))
            return
        for index, (pair, _) in enumerate(options[player]):
            a, b = pair
            x, y = a-1, b-1
            if left[x] < (2 if x == y else 1) or left[y] < 1:
                continue
            multiplicity = (comb(left[x], 2) if x == y
                            else left[x]*left[y])
            nxt = list(left)
            nxt[x] -= 1
            nxt[y] -= 1
            selected[player] = index
            enumerate_world(player+1, tuple(nxt), weight*multiplicity)

    enumerate_world(0, surviving, 1)
    mass = sum(w for _, w in worlds)
    if not 0 < mass <= 113400:
        raise AssertionError(("invalid physical posterior mass", mass))
    current = [[idx for _, idx in player_opts] for player_opts in options]

    @lru_cache(maxsize=32768)
    def wins(actions):
        revealed = [0]*10
        for v in actions:
            revealed[v-1] += 1
        return int(win_from_fourth(target, tuple(revealed), surviving))

    def total_score():
        s = 0
        for indices, weight in worlds:
            actions = tuple(options[p][indices[p]][0][current[p][indices[p]]]
                            for p in range(5))
            s += weight * wins(actions)
        return s

    before = total_score()
    flips = 0
    seat_order = tuple(range(5)) if order == "forward" else tuple(range(4, -1, -1))
    for _ in range(passes):
        changed = 0
        for player in seat_order:
            gains = [0]*len(options[player])
            for indices, weight in worlds:
                index = indices[player]
                pair, _ = options[player][index]
                if pair[0] == pair[1]:
                    continue
                choices = [options[p][indices[p]][0][current[p][indices[p]]]
                           for p in range(5)]
                old_win = wins(tuple(choices))
                choices[player] = pair[1-current[player][index]]
                gains[index] += weight*(wins(tuple(choices))-old_win)
            for index, gain in enumerate(gains):
                if gain > 0:
                    current[player][index] = 1-current[player][index]
                    changed += 1
        flips += changed
        if not changed:
            break
    after = total_score()
    if after < before:
        raise AssertionError(("joint expected-win objective regressed",
                              before, after, history))
    # Only privately held pairs are used for lookup. All tables themselves
    # are fully determined by the public transcript.
    tables = tuple({pair: pair[index] for (pair, _), index
                    in zip(opts, decisions)}
                   for opts, decisions in zip(options, current))
    return tables, mass, (before, after), flips


@dataclass(frozen=True)
class PublicTeamFive:
    order: str = "forward"
    passes: int = 2
    start: str = "shield"

    def __post_init__(self):
        if (self.order not in ("forward", "reverse", "best") or
                self.passes not in (1, 2, 3) or
                self.start not in ("shield", "conditioned")):
            raise ValueError("invalid predeal public team protocol")

    def __call__(self, hand, target, history, player, rng):
        old = actual_shield(5)(hand, target, history, player, rng)
        if len(history) != 4 or len(hand) != 2:
            return old
        tables, _, _, _ = public_team_plan_five(
            tuple(history), self.order, self.passes, self.start)
        if not tables:
            return old
        pair = tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("true private hand excluded from public model",
                                  player, pair))
        action = tables[player][pair]
        if action not in hand:
            raise AssertionError("public team selected a missing card")
        return action


def cohort(start, count, audit=12):
    """Paired DEVELOPMENT comparison; candidate selection requires holdouts."""
    from game import deal, play
    from final_round_reservation import independent_replay
    from last_copy_shield_standard import paired
    from policy_conditioned_posterior import ConditionedFifth
    from collections import Counter

    base = actual_shield(5)
    arms = {"shield":base, "conditioned":ConditionedFifth(base),
            "public_forward":PublicTeamFive("forward", 2),
            "public_reverse":PublicTeamFive("reverse", 2),
            "best_shield":PublicTeamFive("best",3,"shield"),
            "best_conditioned":PublicTeamFive("best",3,"conditioned")}
    out = {name:bytearray(count) for name in arms}
    gains = Counter()
    witnesses = {}
    for i in range(count):
        seed = start+i
        hands = deal(5, Random(seed))
        histories = {}
        for name, policy in arms.items():
            won, hist = play(hands, policy, Random(seed+10_000_000),
                             cards_per_turn=1, trace=True)
            out[name][i] = won
            histories[name] = hist
            if i < audit:
                assert (independent_replay(hands, hist)>10)==won,(name,seed)
                assert all(tuple(p for p,_ in moves)==tuple(range(5))
                           for _,moves,_ in hist),(name,seed)
        prefix = histories["shield"][:4]
        assert all(hist[:4]==prefix for hist in histories.values()),seed
        if len(histories["shield"]) <= 4:
            continue
        if i < audit:
            rem = [list(h) for h in hands]
            for _, moves, _ in prefix:
                for p, v in moves:
                    rem[p].remove(v)
            assert all(prior_play_compatible(base, tuple(sorted(rem[p])),
                                              prefix, p) for p in range(5))
        for name, direction, start_mode in (
                ("public_forward","forward","shield"),
                ("public_reverse","reverse","shield"),
                ("best_shield","best","shield"),
                ("best_conditioned","best","conditioned")):
            _,mass,(before,after),flips = public_team_plan_five(
                prefix,direction,3 if direction=="best" else 2,start_mode)
            gains[(direction,start_mode,"mass_total")] += mass
            gains[(direction,start,"weighted_gain")] += after-before
            gains[(direction,start,"flips")] += flips
            for ref in ("conditioned","shield"):
                if out[name][i] and not out[ref][i]:
                    witnesses.setdefault((name,ref,"rescue"),seed)
                elif out[ref][i] and not out[name][i]:
                    witnesses.setdefault((name,ref,"regression"),seed)
    print("PUBLIC_TEAM_FIVE",start,count,
          "wins",{name:sum(w) for name,w in out.items()},
          "exact_objective",dict(gains),
          "witnesses",{str(k):v for k,v in witnesses.items()},flush=True)
    for name in ("public_forward","public_reverse","best_shield","best_conditioned"):
        for ref in ("shield","conditioned"):
            r,l,d,h = paired(out[name],out[ref])
            print("PUBLIC_TEAM_FIVE_PAIRED",start,count,name,"versus",ref,
                  "rescues",r,"regressions",l,
                  "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return out


if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--audit", type=int, default=12)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
