"""H227: weighted public posterior sampling where H196 SIX exact support exceeds cap.

No real opponent residual hand is ever consulted by the live policy. Every seat
derives identical samples and private-pair -> move codebooks from attributable
public moves and the publicly agreed H116 opening. No post-deal communication.
"""
import argparse
import hashlib
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import factorial, comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h196_bidirectional_six import H196BidirectionalSix
from standard_champions import pre_h126_six, pre_h191_standard

TRAIN = 768
VALIDATE = 1536
SEEDS = (1581600000, 1582600000)
DEVELOPMENT = 400


def physical_seat_factor(shown, pair):
    """Integer proportional to initial 5-card physical likelihood.

    Every seat's 5 initial cards were a multiset of its three public plays
    and hypothetical final pair. The 5! multiplier is fixed across worlds.
    """
    total = Counter(shown) + Counter(pair)
    assert sum(total.values()) == 5
    denominator = 1
    for multiplicity in total.values():
        denominator *= factorial(multiplicity)
    assert factorial(5) % denominator == 0
    return factorial(5) // denominator


class PublicWeightedSix:
    """All support and exact weighted-completion counts are PUBLIC."""

    def __init__(self, history):
        self.history = tuple(history)
        if len(history) != 3 or any(
            len(moves) != 6 or tuple(p for p, _v in moves) != tuple(range(6))
            for _before, moves, _after in history
        ):
            raise ValueError("three attributable full-six one-card rounds required")
        self.target = history[-1][2]
        shown = Counter(v for _t, moves, _a in history for _p, v in moves)
        self.remaining = tuple(3 - shown[v] for v in range(1, 11))
        if min(self.remaining) < 0 or sum(self.remaining) != 12:
            raise ValueError("public original-deck conservation failure")
        self.extinct = self.target <= 10 and any(
            not self.remaining[v - 1] for v in range(self.target, 11))
        self.options = ()
        if self.extinct or self.target > 10:
            self.worlds = 0
            self.weight = 0
            return
        pool = [v for v, n in enumerate(self.remaining, 1) for _ in range(n)]
        pairs = candidate_pairs(pool)
        reference = pre_h126_six()
        options = []
        for seat in range(6):
            prior = tuple(v for _t, moves, _a in history
                          for p, v in moves if p == seat)
            offered = []
            for pair in pairs:
                if not prior_play_compatible(reference, pair, history, seat):
                    continue
                base = reference(pair, self.target, history, seat, Random(0))
                if base not in pair:
                    raise AssertionError(("nonphysical reference move", seat, pair))
                offered.append((pair, pair.index(base),
                                physical_seat_factor(prior, pair)))
            if not offered:
                raise AssertionError(("missing true compatible private types", seat))
            options.append(tuple(offered))
        self.options = tuple(options)
        self.worlds = self.count(0, self.remaining)
        if self.worlds <= 0:
            raise AssertionError("no compatible full original deal")
        # Weight is exact relative to ORIGINAL physical dealing, not to a
        # counterfactually shuffled 12-card residual deck.
        self.weight = self.weighted(0, self.remaining)
        if self.weight <= 0:
            raise AssertionError("no positive initial-physical posterior mass")

    def transitions(self, seat, left):
        for idx, (pair, base, factor) in enumerate(self.options[seat]):
            x, y = pair[0] - 1, pair[1] - 1
            if left[x] < (2 if x == y else 1) or left[y] < 1:
                continue
            nxt = list(left)
            nxt[x] -= 1
            nxt[y] -= 1
            yield idx, tuple(nxt), factor

    @lru_cache(maxsize=None)
    def count(self, seat, left):
        if seat == 6:
            return int(not any(left))
        return sum(self.count(seat+1, nxt)
                   for _idx, nxt, _factor in self.transitions(seat, left))

    @lru_cache(maxsize=None)
    def weighted(self, seat, left):
        if seat == 6:
            return int(not any(left))
        return sum(factor * self.weighted(seat+1, nxt)
                   for _idx, nxt, factor in self.transitions(seat, left))

    def draw(self, rng):
        """Sample a whole hypothetical rank-world using exact weighted DP."""
        if not self.weight:
            raise ValueError("no eligible original-deal world")
        left = self.remaining
        chosen = []
        for seat in range(6):
            total = self.weighted(seat, left)
            ticket = rng.randrange(total)
            seen = 0
            for idx, nxt, factor in self.transitions(seat, left):
                mass = factor * self.weighted(seat+1, nxt)
                seen += mass
                if ticket < seen:
                    chosen.append(idx)
                    left = nxt
                    break
            else:
                raise AssertionError("broken posterior sampling normalization")
            assert seen <= total
        assert len(chosen) == 6 and not any(left)
        return tuple(chosen)


def fixed_public_seed(history):
    return int.from_bytes(
        hashlib.sha256(repr(tuple(history)).encode("ascii")).digest()[:8],
        "big")


@lru_cache(maxsize=64)
def h227_plan(history):
    """Return (public tables, diagnostics) only for H196 capped, viable worlds."""
    history = tuple(history)
    model = PublicWeightedSix(history)
    if model.worlds <= 10000:
        return (), (model.worlds, 0, 0, 0, 0)
    if model.target > 10 or model.extinct:
        return (), (0, 0, 0, 0, 0)

    rng = Random(fixed_public_seed(history))
    train = Counter(model.draw(rng) for _ in range(TRAIN))
    validation = Counter(model.draw(rng) for _ in range(VALIDATE))
    options = model.options
    target, remaining = model.target, model.remaining

    @lru_cache(maxsize=50000)
    def won(actions):
        counts = [0]*10
        for rank in actions:
            counts[rank-1] += 1
        return int(win_from_fourth(target, tuple(counts), remaining))

    def actions_for(world, tables):
        return tuple(options[seat][idx][0][tables[seat][idx]]
                     for seat, idx in enumerate(world))

    def evaluate(tables, data):
        return sum(n * won(actions_for(world, tables))
                   for world, n in data.items())

    def initialize(kind):
        rows = []
        for seat, seatopts in enumerate(options):
            choices = []
            for pair, baseline, _weight in seatopts:
                if pair[0] == pair[1]:
                    val = 0
                elif kind == "baseline":
                    val = baseline
                elif kind == "min":
                    val = 0
                elif kind == "max":
                    val = 1
                elif kind == "complement":
                    val = 1-baseline
                else:
                    raise AssertionError("unregistered initialization")
                choices.append(val)
            rows.append(choices)
        return rows

    baseline = initialize("baseline")
    base_validation = evaluate(baseline, validation)
    best = baseline
    best_val = base_validation
    training_gains = 0

    for kind in ("baseline", "min", "max", "complement"):
        tables = initialize(kind)
        for _pass in range(2):
            changes = 0
            for seat in range(6):
                gains = [0]*len(options[seat])
                for world, multiplicity in train.items():
                    idx = world[seat]
                    pair = options[seat][idx][0]
                    if pair[0] == pair[1]:
                        continue
                    actions = list(actions_for(world, tables))
                    old = won(tuple(actions))
                    actions[seat] = pair[1 - tables[seat][idx]]
                    gains[idx] += multiplicity * (won(tuple(actions))-old)
                for idx, gain in enumerate(gains):
                    if gain > 0:
                        tables[seat][idx] = 1-tables[seat][idx]
                        changes += 1
            if not changes:
                break
        score = evaluate(tables, validation)
        if score > best_val:
            best_val = score
            best = tables
            training_gains += 1

    # Validation sets are independent of the training sets, but selecting
    # the largest of several scores itself introduces selection bias.
    # Require >=2% apparent advantage and validate ACTUAL games separately.
    chosen = best if best_val-base_validation >= (VALIDATE*2+99)//100 else baseline
    tables = tuple(
        {pair: pair[chosen[seat][idx]]
         for idx, (pair, _default, _factor) in enumerate(seat_options)}
        for seat, seat_options in enumerate(options))
    return tables, (model.worlds, model.weight, base_validation,
                    best_val, int(chosen is not baseline))


@dataclass(frozen=True)
class H227SampleCapSix:
    def __call__(self, hand, target, history, seat, rng):
        original = pre_h191_standard(6)
        if len(history) != 3 or len(hand) != 2:
            return original(hand, target, history, seat, rng)
        public = tuple(history)
        exact, _mass, _stats = exact_public_team_plan_six(
            public, 10000, 2, "best", "h116", "initial", "portfolio")
        if exact:
            pair = tuple(sorted(hand))
            if pair not in exact[seat]:
                raise AssertionError(("exact prior missing real own pair", seat, pair))
            return exact[seat][pair]
        tables, info = h227_plan(public)
        if not tables:
            return original(hand, target, history, seat, rng)
        pair = tuple(sorted(hand))
        if pair not in tables[seat]:
            raise AssertionError(("sampled prior missing real own pair", seat, pair))
        action = tables[seat][pair]
        assert action in hand
        return action


def exact_paired_p(rescues, losses):
    n = rescues + losses
    if n == 0:
        return 1.0
    return min(1.0, 2*sum(comb(n,k) for k in range(min(rescues, losses)+1))/2**n)


def cohort(start, count=DEVELOPMENT):
    if start not in SEEDS or not 2 <= count <= DEVELOPMENT:
        raise ValueError("preregistered independent SIX cohorts only")
    champ, candidate = H196BidirectionalSix(), H227SampleCapSix()
    results = [bytearray(count), bytearray(count)]
    stats = Counter()
    witnesses = {}
    for i in range(count):
        seed = start+i
        hands = deal(6, Random(seed))
        assert tuple(map(len, hands)) == (5,)*6
        histories = []
        for j, policy in enumerate((champ, candidate)):
            won, trace = play(hands, policy, Random(seed+10000000),
                              trace=True, cards_per_turn=1)
            assert (independent_replay(hands, trace) > 10) == won
            assert all(tuple(p for p,_v in moves) == tuple(range(6))
                       for _t, moves, _a in trace)
            results[j][i] = int(won)
            histories.append(trace)
        assert histories[0][:3] == histories[1][:3], seed
        old, new = results[0][i], results[1][i]
        if old != new:
            witnesses.setdefault("rescue" if new else "regression", seed)
        if len(histories[0]) > 3:
            public = histories[0][:3]
            model = PublicWeightedSix(public)
            if model.extinct:
                stats["extinct"] += 1
                assert histories[0] == histories[1]
            elif model.worlds > 10000:
                stats["capped"] += 1
                _table, info = h227_plan(public)
                stats["changed_plan"] += info[-1]
                stats["baseline_validation"] += info[2]
                stats["best_validation"] += info[3]
                stats["capped_old_wins"] += old
                stats["capped_new_wins"] += new
                stats["capped_rescues"] += int(new and not old)
                stats["capped_regressions"] += int(old and not new)
                if new and not old:
                    witnesses.setdefault("capped_rescue", seed)
                if old and not new:
                    witnesses.setdefault("capped_regression", seed)
            else:
                stats["eligible"] += 1
                assert histories[0] == histories[1], (
                    "H227 must not perturb uncapped ending", seed)
        else:
            stats["early_win"] += 1
        if (i+1)%25 == 0:
            print("H227_PROGRESS", start, i+1, "wins",
                  (sum(results[0]), sum(results[1])), "capped",
                  stats["capped"], flush=True)
    r = sum(int(n and not o) for o,n in zip(*results))
    l = sum(int(o and not n) for o,n in zip(*results))
    print("H227_COMPLETE",start,count,"actual",
          {"H196":sum(results[0]),"H227":sum(results[1])},
          "rescues",r,"regressions",l,"delta_pp",100*(r-l)/count,
          "paired_exact_p",exact_paired_p(r,l),
          "categories",dict(stats),"witnesses",witnesses,flush=True)
    return results


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("start", type=int, choices=SEEDS)
    p.add_argument("count", nargs="?", type=int, default=DEVELOPMENT)
    a = p.parse_args()
    cohort(a.start, a.count)
