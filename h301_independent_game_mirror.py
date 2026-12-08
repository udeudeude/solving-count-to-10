"""H301 independent simple game engine, unrelated to game.play implementation.

No champion results: crosschecks two changed-opening arms only. Reconstructs
simultaneous original one-card rank counting with 30 physical cards.
Do NOT reuse the real hidden hands inside any player policy.
"""
from collections import Counter
from math import comb
from random import Random

SIZES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}
K = {4: 1, 5: 1, 6: 2}
STARTS = {4: (2301300400, 2302300400),
          5: (2301300500, 2302300500),
          6: (2301300600, 2302300600)}


def independent_deal(n, seed):
    deck = [v for v in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return [deck[i::n] for i in range(n)]


def independent_action(hand, target, public, seat, appointed, players):
    if not public:
        c = hand.count(1)
        if c >= 2 or (c == 1 and seat in appointed):
            return 1
        options = [x for x in hand if x != 1]
        if not options:
            raise AssertionError("no opening filler")
        return max(options)
    used = sum(v == target for _, moves, _ in public for _, v in moves)
    remaining = 3 - used
    copies = hand.count(target)
    if copies and (remaining == 1 or copies == remaining):
        return target
    active = tuple(i for i, size in enumerate(SIZES[players])
                   if size > len(public))
    stalls = 0
    for before, _, after in reversed(public):
        if before == after == target:
            stalls += 1
        else:
            break
    owner = active[(target - 1 + stalls) % len(active)]
    if copies and seat == owner:
        return target
    options = [v for v in hand if v != target]
    if not options:
        return target
    obsolete = [v for v in options if v < target]
    if obsolete:
        return max(obsolete)
    duplicate = [v for v in options if hand.count(v) >= 2]
    return max(duplicate) if duplicate else max(options)


def independently_play(hands, appointed, n):
    left = [list(h) for h in hands]
    public = []
    target = 1
    while any(left) and target <= 10:
        moves = tuple((seat, independent_action(h, target, public, seat,
                                               appointed, n))
                      for seat, h in enumerate(left) if h)
        previous = target
        for seat, v in moves:
            if v not in left[seat]:
                raise AssertionError("nonphysical private play")
            left[seat].remove(v)
        counts = Counter(v for _, v in moves)
        unique = {v for v, c in counts.items() if c == 1}
        while target in unique:
            target += 1
        public.append((previous, moves, target))
    return target > 10, public


def exact_p(rescues, regressions):
    total = rescues + regressions
    if not total:
        return 1.0
    return min(1.0, 2 * sum(comb(total, i)
               for i in range(min(rescues, regressions) + 1)) / 2**total)


def run():
    for n in (4, 5, 6):
        pooled = Counter()
        for start in STARTS[n]:
            scores = Counter()
            witnesses = {}
            for offset in range(500):
                seed = start + offset
                public = tuple(sorted(Random(seed + 3300300000).sample(
                    range(n), K[n])))
                hands = independent_deal(n, seed)
                a, old = independently_play(hands, (0,), n)
                b, new = independently_play(hands, public, n)
                scores["fixed_wins"] += int(a)
                scores["lottery_wins"] += int(b)
                scores["fixed_first_unique"] += int(
                    sum(v == 1 for _, v in old[0][1]) == 1)
                scores["lottery_first_unique"] += int(
                    sum(v == 1 for _, v in new[0][1]) == 1)
                scores["fixed_first_collision"] += int(
                    sum(v == 1 for _, v in old[0][1]) > 1)
                scores["lottery_first_collision"] += int(
                    sum(v == 1 for _, v in new[0][1]) > 1)
                scores["rescue"] += int(b and not a)
                scores["regression"] += int(a and not b)
                if b and not a:
                    witnesses.setdefault("rescue", seed)
                if a and not b:
                    witnesses.setdefault("regression", seed)
            pooled.update(scores)
            print("H301_INDEPENDENT", n, start, dict(scores),
                  "p", exact_p(scores["rescue"], scores["regression"]),
                  "examples", witnesses, flush=True)
        print("H301_TOTAL", n, dict(pooled),
              "p", exact_p(pooled["rescue"], pooled["regression"]), flush=True)


if __name__ == "__main__":
    run()
