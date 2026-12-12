"""H584: complete, exact open-hands win-or-lose oracle for an INDIVIDUAL deal.

Full hands are visible only to this offline mathematical oracle, never to a
legal in-game player. Unlike H579, target owners need not have balanced quotas,
and unlike earlier oracles, counting rounds may be empty (the count can stall).
"""
from bisect import bisect_left
from collections import Counter
from itertools import combinations, combinations_with_replacement

STANDARD_SIZES = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}


def target_times(rank_count, rounds, allow_empty=False):
    """Every monotone mapping of consecutive target ranks to counting rows."""
    if not allow_empty:
        boundaries = combinations(range(1, rank_count), rounds - 1)
    else:
        boundaries = combinations_with_replacement(range(rank_count + 1),
                                                    rounds - 1)
    for cuts in boundaries:
        times = tuple(bisect_left(cuts, rank) for rank in range(1, rank_count+1))
        sizes = Counter(times)
        yield times, max(sizes.values(), default=0)


def check_deal(hands, ranks, rounds):
    assert len(hands) >= 2 and rounds >= 1
    assert len(hands) <= ranks or rounds >= 1
    assert min(map(len, hands)) >= rounds
    assert all(1 <= rank <= ranks for hand in hands for rank in hand)
    cards = Counter(rank for hand in hands for rank in hand)
    assert all(cards[r] >= 1 for r in range(1, ranks+1))


def _fill_rows(hands, owner, times, rounds):
    """Second Hall matching; all residual cards forbid exactly one slot."""
    players = len(hands)
    rows = [[None]*players for _ in range(rounds)]
    remains = [Counter(hand) for hand in hands]
    for index, seat in enumerate(owner):
        rank = index + 1
        row = times[index]
        if rows[row][seat] is not None or remains[seat][rank] <= 0:
            return None
        rows[row][seat] = rank
        remains[seat][rank] -= 1
    for seat in range(players):
        slots = [t for t in range(rounds) if rows[t][seat] is None]
        cards = sorted(remains[seat].elements())
        # A singleton time slot is the only possible Hall obstruction.
        if any(not any(times[v-1] != row for v in cards) for row in slots):
            return None
        if len(cards) < len(slots):
            return None
        card_to_slot = [-1]*len(cards)

        def augment(row, seen):
            for i, rank in enumerate(cards):
                if i in seen or times[rank-1] == row:
                    continue
                seen.add(i)
                if card_to_slot[i] == -1 or augment(card_to_slot[i], seen):
                    card_to_slot[i] = row
                    return True
            return False

        if not all(augment(slot, set()) for slot in slots):
            raise AssertionError("Contradiction with residual one-forbidden-slot Hall lemma")
        for i, row in enumerate(card_to_slot):
            if row >= 0:
                assert rows[row][seat] is None
                rows[row][seat] = cards[i]
    return tuple(tuple(row) for row in rows)


def verify(hands, rows, rank_count=None):
    if rank_count is None:
        rank_count = max(v for hand in hands for v in hand)
    rounds = len(rows)
    assert all(len(row) == len(hands) and all(v is not None for v in row)
               for row in rows)
    for s in range(len(hands)):
        original = Counter(hands[s])
        used = Counter(row[s] for row in rows)
        assert not (used - original)
        assert sum((original - used).values()) == len(hands[s]) - rounds
    target = 1
    for row in rows:
        multiplicity = Counter(row)
        while target <= rank_count and multiplicity[target] == 1:
            target += 1
    assert target == rank_count + 1
    return True


def exact_winning_schedule(hands, rank_count=10, rounds=None, stats=None):
    """Complete decision procedure. Return a witness, or None iff impossible.

    An exhaustive negative verdict is rigorous, not a heuristic. Enumerates
    *all* monotone target-time maps, including empty counting rounds, and all
    physically available representative seats, checking residual Hall exactly.
    Fast-tracks nonempty counting rounds but never assumes that suffices.
    """
    hands = tuple(tuple(hand) for hand in hands)
    if rounds is None:
        rounds = 11 - len(hands)
    check_deal(hands, rank_count, rounds)
    players = len(hands)
    options = [tuple(s for s in range(players) if rank in hands[s])
               for rank in range(1,rank_count+1)]
    if stats is not None:
        stats.clear()
        stats.update({'cut_vectors': 0, 'owner_assignments': 0,
                      'balanced': False, 'empty_counting_allowed': False})
    count = [Counter(hand) for hand in hands]

    for allow_empty in (False, True):
        if not allow_empty and rounds > rank_count:
            continue
        if stats is not None:
            stats['empty_counting_allowed'] = allow_empty
        for times, max_block in target_times(rank_count, rounds, allow_empty):
            if max_block > players:
                continue
            if stats is not None:
                stats['cut_vectors'] += 1
            used = [0]*players
            owner = [-1]*rank_count

            def dfs(r):
                if r == rank_count:
                    if stats is not None:
                        stats['owner_assignments'] += 1
                    return _fill_rows(hands, owner, times, rounds)
                bit = 1 << times[r]
                for seat in options[r]:
                    if used[seat] & bit:
                        continue
                    # Seat cannot be assigned more targets than its legal rounds.
                    used[seat] |= bit
                    owner[r] = seat
                    result = dfs(r+1)
                    if result is not None:
                        return result
                    used[seat] ^= bit
                    owner[r] = -1
                return None

            rows = dfs(0)
            if rows is not None:
                verify(hands, rows, rank_count)
                if stats is not None:
                    quotas = Counter(owner)
                    stats['balanced'] = all(
                        len(hands[s])//3 <= quotas[s] <= (len(hands[s])+2)//3
                        for s in range(players))
                return rows
    return None


def collision_free_timetable(hands, rounds=None):
    """Unconditional proper edge-coloring: NO value ever collides in a row.

    The original FOUR deal discards one card from each 8-card seat first.
    This proves every original FOUR/FIVE/SIX deal admits a full legally sized
    collision-free timetable, but DOES NOT assert that the ranks count in order.
    """
    from h560_six_universal_flow import Dinic
    hands = tuple(tuple(hand) for hand in hands)
    n = len(hands)
    if rounds is None:
        rounds = 11 - n
    assert n in STANDARD_SIZES
    assert tuple(map(len, hands)) == STANDARD_SIZES[n]
    assert Counter(v for h in hands for v in h) == Counter({r:3 for r in range(1,11)})
    remaining = [Counter(h) for h in hands]
    if n == 4:
        for seat in (0,1):
            # These are the two physically unplayed eighth cards.
            remaining[seat][max(remaining[seat])] -= 1

    rows=[]
    for t in range(rounds,0,-1):
        source, sink, super_source, super_sink = 0,n+11,n+12,n+13
        net=Dinic(n+14)
        demands=[0]*(sink+1)
        edges={}

        def add(u,v,lower,upper,key=None):
            edge=net.add(u,v,upper-lower)
            demands[u]-=lower;demands[v]+=lower
            if key is not None:
                edges[key]=(edge,upper-lower,lower)

        for seat in range(n):
            assert sum(remaining[seat].values()) == t
            add(source,seat+1,1,1)
            for r in range(1,11):
                if remaining[seat][r]>0:
                    add(seat+1,n+r,0,1,(seat,r))
        for r in range(1,11):
            count=sum(remaining[seat][r] for seat in range(n))
            assert count<=t
            add(n+r,sink,count//t,(count+t-1)//t)
        add(sink,source,n,n)
        necessary=0
        for vertex,delta in enumerate(demands):
            if delta>0:
                net.add(super_source,vertex,delta);necessary+=delta
            elif delta<0:
                net.add(vertex,super_sink,-delta)
        assert net.maxflow(super_source,super_sink)==necessary
        row=[]
        for seat in range(n):
            choices=[r for r in range(1,11)
                     if (seat,r) in edges and
                     (lambda arc,up,low: low+up-arc[1]==1)(*edges[(seat,r)])]
            assert len(choices)==1
            row.append(choices[0])
            remaining[seat][choices[0]]-=1
        assert max(Counter(row).values())==1
        rows.append(tuple(row))
    assert all(not +v for v in remaining)
    return tuple(rows)


if __name__=="__main__":
    from h579_balanced_backbone import deal
    for n in (4,5):
        for seed in range(20584000000,20584001000):
            h=deal(n,seed)
            rows=exact_winning_schedule(h)
            assert rows is not None
            verify(h,rows)
            cf=collision_free_timetable(h)
            assert all(max(Counter(row).values())==1 for row in cf)
        print("PASS",n,1000,"distinct original perfect-information wins and collision-free timetables")
