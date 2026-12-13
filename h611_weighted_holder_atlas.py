"""H611: weighted original holder graph, independent development and legal FIVE/SIX trial.

Offline attribution of hidden cards is for training/evaluation ONLY. A live
player reads only its own hand, seat, public trace, and frozen public masks.
FOUR is observational until its six-round Bayesian final plan is recalibrated.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass, field
from itertools import combinations
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h609_public_parity_turnstile import H609ParityTempo

CAP = {4: 7, 5: 6, 6: 5}
STARTS = {4: (20611140000, 20611140400),
          5: (20611150000, 20611150400),
          6: (20611160000, 20611160400)}
GAMES = 200


def edges(n):
    return tuple(combinations(range(n), 2))


def weighted_cut(n, weights):
    """Exact exhaustive maximum cut, deterministically broken ties."""
    if n not in CAP or any(i < 0 or i >= j or j >= n or w < 0
                           for (i, j), w in weights.items()):
        raise ValueError("invalid player count or edge weights")
    score = lambda mask: sum(w for (i, j), w in weights.items()
                             if ((mask >> i) & 1) != ((mask >> j) & 1))
    scores = [score(mask) for mask in range(1 << n)]
    optimum = max(scores)
    return scores.index(optimum), optimum


def physical_baseline(n, spent_seat):
    """Exactly one randomly exposed copy; NOT a champion-policy posterior."""
    slots = [8, 8, 7, 7] if n == 4 else [30 // n] * n
    slots[spent_seat] -= 1
    assert sum(slots) == 29
    weights = {(i, j): slots[i] * slots[j] for i, j in edges(n)}
    mask, cut = weighted_cut(n, weights)
    monopoly = sum(comb(s, 2) for s in slots)
    return dict(spent_seat=spent_seat, slots=slots, mask=mask,
                split_success=cut, private_double_success=monopoly,
                one_shot_success=cut + monopoly, denominator=406)


def public_source(history, target):
    seats = [seat for _before, row, _after in history
             for seat, card in row if card == target]
    return seats[0] if len(seats) == 1 else None


def classify(n, original, trace, seed):
    """Offline-only physical reconstruction from true dealt cards."""
    index = CAP[n] - 2
    if len(trace) <= index:
        return "early_end", None
    prefix, target = trace[:index], trace[index][0]
    assert target == prefix[-1][2]
    source = public_source(prefix, target)
    if source is None:
        return "other_public_multiplicity", None
    residual = [Counter(hand) for hand in original]
    for _before, row, _after in prefix:
        assert tuple(seat for seat, _card in row) == tuple(range(n))
        for seat, value in row:
            assert residual[seat][value] > 0
            residual[seat][value] -= 1
    assert sum(h[target] for h in residual) == 2
    holders = [seat for seat, h in enumerate(residual) if h[target]]
    if len(holders) == 1:
        assert residual[holders[0]][target] == 2
        return "private_double", None
    assert len(holders) == 2 and all(residual[s][target] == 1 for s in holders)
    return "split", (source, holders[0], holders[1], target, seed)


def observe(n, start, games):
    status, events, wins = Counter(), [], 0
    for k in range(games):
        seed = start + k
        original = deal(n, Random(seed))
        assert tuple(map(len, original)) == (
            (8, 8, 7, 7) if n == 4 else (30 // n,) * n)
        assert Counter(v for hand in original for v in hand) == Counter(
            {v: 3 for v in range(1, 11)})
        won, trace = play(original, champion_standard(n),
                          Random(seed + 10000000), trace=True)
        assert (independent_replay(original, trace) > 10) == won
        assert len(trace) <= CAP[n] and (won or len(trace) == CAP[n])
        typ, event = classify(n, original, trace, seed)
        status[typ] += 1
        wins += won
        if event is not None:
            events.append(event)
        if (k + 1) % 50 == 0:
            print("H611_PROGRESS", n, start, k + 1, flush=True)
    assert sum(status.values()) == games
    return events, dict(status), wins


def masks_from_train(n, events):
    """Laplace smoothing by 2 per pair; training ownership never read live."""
    def one(subset):
        weights = Counter({e: 2 for e in edges(n)})
        for _source, a, b, _target, _seed in subset:
            weights[(a, b)] += 1
        return weighted_cut(n, weights)[0]
    return one(events), tuple(one([e for e in events if e[0] == s])
                              for s in range(n))


def parity_mask(n, target):
    return sum(1 << s for s in range(n)
               if (s + target + CAP[n] - 2) % 2 == 0)


def evaluate_masks(n, events, global_mask, by_source):
    results = Counter()
    for source, a, b, target, seed in events:
        for mode, mask in (("parity", parity_mask(n, target)),
                           ("global", global_mask),
                           ("source", by_source[source])):
            results[mode] += int(((mask >> a) & 1) != ((mask >> b) & 1))
        results["eligible_split"] += 1
    return dict(results)


@dataclass
class LearnedTurnstile:
    players: int
    by_source: tuple
    base: object = field(init=False, repr=False)

    def __post_init__(self):
        if self.players not in (5, 6) or len(self.by_source) != self.players:
            raise ValueError("FIVE/SIX only; FOUR requires posterior recalibration")
        if any(m < 0 or m >= (1 << self.players) for m in self.by_source):
            raise ValueError("invalid mask")
        self.base = champion_standard(self.players)

    def __call__(self, hand, target, history, seat, rng):
        proposed = self.base(hand, target, history, seat, rng)
        if len(history) != CAP[self.players] - 2:
            return proposed
        source = public_source(history, target)
        if source is None:
            return proposed
        if hand.count(target) == 2:
            return target  # private exact monopoly of both unseen copies
        if hand.count(target) != 1 or len(set(hand)) < 2:
            return proposed
        if (self.by_source[source] >> seat) & 1:
            return target
        if proposed != target:
            return proposed
        other = sorted(set(hand) - {target})
        obsolete = [v for v in other if v < target]
        return obsolete[-1] if obsolete else other[-1]


def paired(x, y):
    assert len(x) == len(y) and x
    up = sum(a and not b for a, b in zip(x, y))
    down = sum(b and not a for a, b in zip(x, y))
    n = up + down
    p = min(1., 2 * sum(comb(n, k) for k in range(min(up, down) + 1))
            / (2 ** n)) if n else 1.
    return dict(rescues=up, regressions=down, exact_p=p,
                delta_pp=100 * (up - down) / len(x))


def prospective(n, test_start, games, by_source):
    if n == 4:
        return None
    flags = {name: [] for name in ("champion", "parity", "learned")}
    changed = Counter()
    for k in range(games):
        seed = test_start + k
        original = deal(n, Random(seed))
        traces = {}
        for name, policy in (("champion", champion_standard(n)),
                             ("parity", H609ParityTempo(n, "turnstile")),
                             ("learned", LearnedTurnstile(n, by_source))):
            won, trace = play(original, policy, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
            assert (independent_replay(original, trace) > 10) == won
            assert len(trace) <= CAP[n] and (won or len(trace) == CAP[n])
            flags[name].append(int(won))
            traces[name] = trace
        for name in ("parity", "learned"):
            assert traces[name][:CAP[n] - 2] == traces["champion"][:CAP[n] - 2]
            changed[name] += int(traces[name] != traces["champion"])
    return dict(wins={s: sum(x) for s, x in flags.items()},
                flags_hex={s: bytes(x).hex() for s, x in flags.items()},
                comparison={s: paired(flags[s], flags["champion"])
                            for s in ("parity", "learned")},
                changed_transcripts=dict(changed),
                independent_replay_all=True)


def study(n, games=GAMES):
    if n not in CAP or not 2 <= games <= GAMES:
        raise ValueError("registered primary development only")
    train_start, test_start = STARTS[n]
    train, train_status, train_wins = observe(n, train_start, games)
    test, test_status, test_wins = observe(n, test_start, games)
    assert {e[-1] for e in train}.isdisjoint(e[-1] for e in test)
    global_mask, source_masks = masks_from_train(n, train)
    result = dict(experiment="H611", players=n, train_start=train_start,
                  test_start=test_start, games_per_block=games,
                  train_status=train_status, test_status=test_status,
                  champion_wins=dict(train=train_wins, test=test_wins),
                  global_mask=global_mask, source_masks=list(source_masks),
                  heldout_split_prediction=evaluate_masks(
                      n, test, global_mask, source_masks),
                  physical_uniform_exposure=[physical_baseline(n, s)
                                             for s in range(n)],
                  original_full_game_test=prospective(
                      n, test_start, games, source_masks),
                  disclaimer="One-shot prediction != full-game success; training offline private cards never available in live policy; all original games development only")
    print("H611_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--players", type=int, choices=(4, 5, 6), required=True)
    ap.add_argument("--games", type=int, default=GAMES)
    args = ap.parse_args()
    study(args.players, args.games)
