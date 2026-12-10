"""H433: exact two-round temporal-cut geometry in original STANDARD games.

The experiment is entirely RETROSPECTIVE. No live policy receives the
opponents' hands. FIVE/SIX have one card per seat in each of two remaining
rounds. FOUR has 3/3/2/2 before round 6, then 2/2/1/1 for round 7.
"""
import argparse
import json
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

CUT = {4: 5, 5: 4, 6: 3}
ROUNDS = {4: 7, 5: 6, 6: 5}
BEFORE = {4: (3, 3, 2, 2), 5: (2,) * 5, 6: (2,) * 6}
STARTS = {4: (20406340000, 20406341000),
          5: (20406350000, 20406351000),
          6: (20406360000, 20406361000)}
GAMES = 300


def advance(target, actions):
    counts = Counter(actions)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def singleton_cut_interval(target, hands):
    """Exact cut interval for two-card hands with ONE of each needed rank.

    Return None if premise false, or tuple of feasible c in [target-1,10].
    Each pair of distinct needed ranks (a,b) owned by one seat forces
    a<=c<b, because the lower must be spent in first and higher in last.
    Every hand with zero/one needed rank can fit any prescribed side.
    """
    if not 1 <= target <= 10 or any(len(h) != 2 for h in hands):
        raise ValueError('needs a valid unfinished target and pairs')
    counts = Counter(v for h in hands for v in h)
    if any(counts[v] != 1 for v in range(target, 11)):
        return None
    low, high = target - 1, 10
    for hand in hands:
        necessary = sorted(v for v in hand if v >= target)
        if len(necessary) == 2:
            a, b = necessary
            low, high = max(low, a), min(high, b - 1)
    return tuple(range(low, high + 1)) if low <= high else ()


def two_row_cut_certificate(target, first, last):
    """All sufficient and necessary cut boundaries for a fixed two-row win.

    A cut c requires all ranks target..c singleton in the first row and
    all ranks c+1..10 singleton in the second row. The TRUE boundary is
    the highest rank counted by the first row; certificates may also
    include weaker earlier cuts, but existence exactly equals winning.
    """
    c1, c2 = Counter(first), Counter(last)
    return tuple(c for c in range(target - 1, 11)
                 if all(c1[r] == 1 for r in range(target, c + 1))
                 and all(c2[r] == 1 for r in range(c + 1, 11)))


def cut_spectrum(players, target, hands):
    """Exact omniscient feasibility AND actual first-row stop boundaries.

    For FOUR enumerate the two remaining choices of both long-hand seats
    after the sixth; for FIVE/SIX their final move is forced. This oracle
    is for postgame diagnosis only, never legal play instructions.
    """
    if players not in BEFORE or not 1 <= target <= 10:
        raise ValueError('FOUR/FIVE/SIX with unfinished target')
    if tuple(map(len, hands)) != BEFORE[players]:
        raise ValueError('incorrect remaining original hand geometry')
    cuts = Counter()
    successful_first_actions = 0
    successful_joint_schedules = 0
    for first in product(*(sorted(set(hand)) for hand in hands)):
        rem = [list(h) for h in hands]
        for h, chosen in zip(rem, first):
            h.remove(chosen)
        after = advance(target, first)
        if after > 10:
            # The game ends NOW; do not invent the unused seventh row.
            cuts[10] += 1
            successful_first_actions += 1
            successful_joint_schedules += 1
            continue
        if players in (5, 6):
            last_actions = [tuple(h[0] for h in rem)]
        else:
            last_actions = product(*(sorted(set(h)) for h in rem))
        local = 0
        for last in last_actions:
            won = advance(after, last) > 10
            if players in (5, 6):
                cert = two_row_cut_certificate(target, first, last)
                assert bool(cert) == won, ('cut equivalence', first, last, target)
            if won:
                cuts[after - 1] += 1
                successful_joint_schedules += 1
                local += 1
        if local:
            successful_first_actions += 1
    mask = sum(1 << (c - (target - 1)) for c in cuts)
    return dict(winning_cuts=tuple(sorted(cuts)),
                cut_counts=dict(cuts),
                cut_mask=mask,
                winning_first_actions=successful_first_actions,
                winning_joint_schedules=successful_joint_schedules)


def cohort(players, start, games=GAMES):
    """Predeclared virgin development cohorts, 2x300 per player count."""
    if players not in STARTS or start not in STARTS[players] or not 2 <= games <= GAMES:
        raise ValueError('unregistered original-deck development block')
    counts = Counter()
    examples = {}
    flags = {k: bytearray(games) for k in ('champion', 'oracle', 'unique_cut',
                                          'multi_cut', 'singleton_tail',
                                          'singleton_obstructed')}
    cut_masks = []
    for i in range(games):
        seed = start + i
        original = deal(players, Random(seed))
        assert tuple(map(len, original)) == ((8, 8, 7, 7) if players == 4 else
                                             (30 // players,) * players)
        assert Counter(v for h in original for v in h) == Counter({r: 3 for r in range(1, 11)})
        won, hist = play(original, champion_standard(players),
                         Random(seed + 10000000), cards_per_turn=1, trace=True)
        assert (independent_replay(original, hist) > 10) == won
        assert len(hist) <= ROUNDS[players] and (won or len(hist) == ROUNDS[players])
        assert all(tuple(s for s, _ in moves) == tuple(range(players))
                   for _t, moves, _a in hist)
        flags['champion'][i] = int(won)
        counts['champion_wins'] += int(won)
        if len(hist) <= CUT[players]:
            assert won
            counts['early_victories'] += 1
            flags['oracle'][i] = 1
            cut_masks.append(0)
            continue
        prefix = hist[:CUT[players]]
        target = prefix[-1][2]
        assert target <= 10
        remaining = [list(h) for h in original]
        for _before, moves, _after in prefix:
            for seat, card in moves:
                remaining[seat].remove(card)
        spec = cut_spectrum(players, target, remaining)
        feasible = bool(spec['winning_cuts'])
        flags['oracle'][i] = int(feasible)
        assert feasible or not won
        if feasible:
            counts['feasible_at_cut'] += 1
            k = len(spec['winning_cuts'])
            counts['cut_multiplicity_' + str(k)] += 1
            counts['winning_joint_schedules'] += spec['winning_joint_schedules']
            flags['unique_cut'][i] = int(k == 1)
            flags['multi_cut'][i] = int(k >= 2)
            if not won:
                counts['hindsight_recoverable_loss'] += 1
                examples.setdefault('first_recoverable',
                                    dict(seed=seed, target=target, cuts=spec['winning_cuts'],
                                         residual=remaining))
        else:
            counts['infeasible_at_cut'] += 1
        # Fixed width independent archival representation, actual cut
        # positions rather than relative bits for cross-seed comparisons.
        absolute_mask = sum(1 << c for c in spec['winning_cuts'])
        cut_masks.append(absolute_mask)
        if players in (5, 6):
            interval = singleton_cut_interval(target, remaining)
            if interval is not None:
                flags['singleton_tail'][i] = 1
                counts['singleton_required_rank_states'] += 1
                assert bool(interval) == feasible
                # Exact theorem predicts all legal first-row stop cuts,
                # including the special first-row instant victory c=10.
                assert tuple(spec['winning_cuts']) == interval, (
                    seed, target, interval, spec['winning_cuts'])
                if not interval:
                    flags['singleton_obstructed'][i] = 1
                    counts['disjoint_singleton_pair_intervals'] += 1
                    examples.setdefault('first_singleton_obstruction',
                                        dict(seed=seed, target=target, residual=remaining))
        if (i + 1) % 50 == 0:
            print('H433_PROGRESS', players, start, i + 1, flush=True)
    assert len(cut_masks) == games
    assert counts['early_victories'] + counts['feasible_at_cut'] + counts['infeasible_at_cut'] == games
    assert sum(flags['oracle']) >= sum(flags['champion'])
    out = dict(experiment='H433', players=players, start=start, games=games,
               results=dict(counts),
               flags_hex={k: bytes(v).hex() for k, v in flags.items()},
               absolute_cut_mask_u16_hex=b''.join(m.to_bytes(2, 'little') for m in cut_masks).hex(),
               examples=examples,
               all_original_champion_games_independently_replayed=True,
               caveat='Offline full-hand spectrum, not a legal protocol, not a new championship test; FOUR has exactly seven rounds.')
    print('H433_COMPLETE ' + json.dumps(out, sort_keys=True), flush=True)
    return out


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--players', type=int, required=True, choices=(4, 5, 6))
    p.add_argument('--start', type=int, required=True)
    p.add_argument('--games', type=int, default=GAMES)
    a = p.parse_args()
    cohort(a.players, a.start, a.games)
