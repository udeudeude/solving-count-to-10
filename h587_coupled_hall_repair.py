"""H587: adversarial FOUR/FIVE H586 obstructions and coupled repair.

OFFLINE full-information mathematical witness, NOT a private-hand policy.
The H586 numerical-owner transfer may repair *two* Hall obstructions if
its donor also had a blocked row. Choosing a move with maximum observed
obstruction reduction preserves the original strict-descent proof.
"""
from collections import Counter

from h579_balanced_backbone import legal_sizes, possible_representatives, schedule_residual, verify
from h580_rank_window_certificate import find_short_blocks
from h586_universal_four_five import bad_seats

# Original physical deal, 8/8/7/7; short seats 2 and 3 are both Hall-blocked.
FOUR_HANDS = (
    (1, 3, 5, 6, 7, 8, 9, 10),
    (2, 4, 5, 6, 7, 8, 9, 10),
    (1, 1, 2, 2, 5, 7, 9),
    (3, 3, 4, 4, 6, 8, 10),
)
FOUR_OWNERS = (0, 1, 0, 1, 2, 3, 2, 3, 2, 3)
FOUR_TIMES = (0, 0, 1, 1, 2, 2, 3, 4, 5, 6)

# Four simultaneously blocked seats. One safe monopoly seat holds 9 and 10.
FIVE_HANDS = (
    (1, 1, 2, 2, 3, 7),
    (1, 3, 3, 4, 4, 5),
    (4, 5, 5, 6, 6, 8),
    (2, 6, 7, 7, 8, 8),
    (9, 9, 9, 10, 10, 10),
)
FIVE_OWNERS = (1, 3, 0, 2, 1, 3, 0, 2, 4, 4)
FIVE_TIMES = (0, 0, 1, 1, 2, 2, 3, 3, 4, 5)


def check_backbone(hands, owners, times):
    """Independently reject illegal input and validate H580 short row blocks."""
    n = len(hands)
    assert n in (4, 5)
    assert tuple(map(len, hands)) == legal_sizes(n)
    assert Counter(v for h in hands for v in h) == Counter({r: 3 for r in range(1, 11)})
    assert len(owners) == len(times) == 10
    assert sorted(set(times)) == list(range(11-n))
    assert list(times) == sorted(times)
    assert max(Counter(times).values()) <= 3
    assert all(0 <= owners[i] < n and (i+1) in hands[owners[i]] for i in range(10))
    assert all(len({owners[i] for i in range(10) if times[i] == t}) ==
               times.count(t) for t in range(11-n))
    quotas = Counter(owners)
    assert all(len(h)//3 <= quotas[s] <= (len(h)+2)//3 for s, h in enumerate(hands))


def coupled_repair(hands, owners, times, detailed=False):
    """Select among all safe H586 owner transfers by maximum Hall-defect descent.

    For the general theorem, any legal candidate eliminates its bad recipient
    without creating a bad seat. Re-evaluating each candidate with the exact
    H579/H586 Hall criterion is an offline optimization, never hidden-hand play.
    """
    hands = tuple(tuple(h) for h in hands)
    owners = list(owners)
    times = tuple(times)
    check_backbone(hands, owners, times)
    initial = bad_seats(hands, owners, times)
    log = []
    while True:
        bad = bad_seats(hands, owners, times)
        if not bad:
            break
        choices = []
        for seat, block, _ in bad:
            for i, donor in enumerate(owners):
                if times[i] != block or donor == seat or i+1 not in hands[seat]:
                    continue
                alternate = owners[:]
                alternate[i] = seat
                after = bad_seats(hands, alternate, times)
                assert len(after) < len(bad), (bad, after, i, seat)
                choices.append((len(after), seat, i+1, donor, alternate, after))
        assert choices, 'H586 repair candidate must exist'
        count, recipient, rank, donor, owners, after = min(choices)
        log.append((rank, donor, recipient, len(bad), len(after)))
        assert len(log) <= len(hands)
    rows = schedule_residual(hands, tuple(owners), times)
    assert verify(hands, rows, tuple(owners), times)
    if detailed:
        return dict(rows=rows, initial_bad=initial, transfers=tuple(log),
                    final_owners=tuple(owners), times=times)
    return rows


def canonical_coupled_schedule(hands, detailed=False):
    n=len(hands)
    owners=next(possible_representatives(hands))
    times=find_short_blocks(owners,n)
    assert times is not None
    return coupled_repair(hands, owners, times, detailed)


if __name__ == '__main__':
    from h579_balanced_backbone import deal
    from collections import Counter as C
    for n, hands, owners, times in (
        (4, FOUR_HANDS, FOUR_OWNERS, FOUR_TIMES),
        (5, FIVE_HANDS, FIVE_OWNERS, FIVE_TIMES),
    ):
        win=coupled_repair(hands,owners,times,True)
        print('H587 ADVERSARIAL',n,'initial obstructions',len(win['initial_bad']),
              'transfers',len(win['transfers']),'path',win['transfers'],flush=True)
    for n, seed in ((4,20587000000),(5,20587100000)):
        histogram=C()
        for i in range(1500):
            result=canonical_coupled_schedule(deal(n,seed+i),True)
            histogram[len(result['transfers'])]+=1
        print('H587 FRESH',n,'original deals',sum(histogram.values()),
              'repair histogram',dict(histogram),flush=True)
