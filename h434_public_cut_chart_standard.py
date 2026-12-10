"""H434: legal public temporal-cut charts, FIVE/SIX, no hidden hand leakage.

Original champion openings are untouched. At the penultimate row every seat
sees only its own 2-card hand, current public target, public history and seat.
A publicly computed cut splits required ranks into first- and last-row slots.
Mode PAIR repairs inversions involving two private needed ranks spanning cut;
mode RESERVE also fixes a one-needed/one-obsolete scheduling inversion.
At the last row there is exactly one card per player, so no recalibration of
a Bayesian posterior is needed after changing penultimate play.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

CUT = {5: 4, 6: 3}
ROUNDS = {5: 6, 6: 5}
STARTS = {5: (20406450000, 20406451000),
          6: (20406460000, 20406461000)}
GAMES = 300


def public_cut(target, players):
    """Middle feasible cardinality boundary, agreed BEFORE dealing."""
    if players not in CUT or not 1 <= target <= 10:
        raise ValueError('FIVE or SIX unfinished rank')
    lo = max(target-1, 10-players)
    hi = min(10, target+players-1)
    assert lo <= hi
    return (lo + hi) // 2


def local_cut_action(hand, target, cut, incumbent, mode):
    """One player's local instruction; only their own hand is inspected."""
    if mode not in ('pair', 'reserve') or len(hand) != 2 or incumbent not in hand:
        raise ValueError('two-card live pair and legal incumbent required')
    options = sorted(set(hand))
    if len(options) == 1:
        return incumbent
    needed = [v for v in options if v >= target]
    obsolete = [v for v in options if v < target]
    if len(needed) == 2 and needed[0] <= cut < needed[1]:
        return needed[0]
    if mode == 'reserve' and len(needed) == 1 and len(obsolete) == 1:
        return needed[0] if needed[0] <= cut else obsolete[0]
    return incumbent


class H434CutChart:
    def __init__(self, players, mode, reference=None):
        if players not in CUT or mode not in ('pair', 'reserve'):
            raise ValueError('FIVE/SIX and frozen two modes')
        self.players = players
        self.mode = mode
        self.reference = champion_standard(players) if reference is None else reference

    def __call__(self, hand, target, history, seat, rng):
        if len(history) == CUT[self.players] + 1:
            assert len(hand) == 1
            return hand[0]  # forced final round, reconditioned posterior unnecessary
        chosen = self.reference(hand, target, history, seat, rng)
        if len(history) != CUT[self.players] or len(hand) != 2 or target > 10:
            return chosen
        return local_cut_action(hand, target,
                                public_cut(target, self.players), chosen, self.mode)


def paired(candidate, reference):
    rescued = sum(x and not y for x, y in zip(candidate, reference))
    regressed = sum(y and not x for x, y in zip(candidate, reference))
    n = rescued + regressed
    p = min(1.0, 2 * sum(comb(n, k) for k in range(min(rescued, regressed) + 1)) / 2**n) if n else 1.0
    return dict(rescues=rescued, regressions=regressed,
                delta_percentage_points=100*(rescued-regressed)/len(reference),
                exact_two_sided_p=p)


def cohort(players, start, games=GAMES):
    if players not in STARTS or start not in STARTS[players] or not 2 <= games <= GAMES:
        raise ValueError('unregistered independent H434 development cohort')
    flags = {k: bytearray(games) for k in ('champion', 'pair', 'reserve',
                                          'pair_changed', 'reserve_changed')}
    first = {}
    diagnostics = Counter()
    for i in range(games):
        seed = start + i
        original = deal(players, Random(seed))
        assert tuple(map(len, original)) == (30//players,) * players
        assert Counter(v for h in original for v in h) == Counter({v:3 for v in range(1,11)})
        traces = {}
        arms = {'champion': champion_standard(players),
                'pair': H434CutChart(players, 'pair'),
                'reserve': H434CutChart(players, 'reserve')}
        for name, policy in arms.items():
            won, hist = play(original, policy, Random(seed+10000000),
                             trace=True, cards_per_turn=1)
            assert (independent_replay(original, hist) > 10) == won
            assert len(hist) <= ROUNDS[players] and (won or len(hist) == ROUNDS[players])
            assert all(tuple(s for s,_ in moves) == tuple(range(players))
                       for _t, moves, _u in hist)
            flags[name][i] = int(won)
            traces[name] = hist
        for mode in ('pair','reserve'):
            assert traces[mode][:CUT[players]] == traces['champion'][:CUT[players]]
            changed = traces[mode] != traces['champion']
            flags[mode+'_changed'][i] = int(changed)
            diagnostics[mode+'_changed_deals'] += int(changed)
            if changed:
                first.setdefault(mode+'_changed',seed)
            if flags[mode][i] and not flags['champion'][i]:
                first.setdefault(mode+'_rescue',seed)
            if flags['champion'][i] and not flags[mode][i]:
                first.setdefault(mode+'_regression',seed)
        if (i+1)%50==0:
            print('H434_PROGRESS',players,start,i+1,flush=True)
    out=dict(experiment='H434',players=players,start=start,games=games,
             wins={k:sum(flags[k]) for k in ('champion','pair','reserve')},
             paired={m:paired(flags[m],flags['champion']) for m in ('pair','reserve')},
             diagnostics=dict(diagnostics),first_witnesses=first,
             flags_hex={k:bytes(v).hex() for k,v in flags.items()},
             all_original_physical_games_independently_replayed=True,
             caveat='Prospective FIVE/SIX development only, legal own-hand/public-cut actions, no live full-hand oracle, no untouched holdouts.')
    print('H434_COMPLETE '+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--players',type=int,required=True,choices=(5,6))
    ap.add_argument('--start',type=int,required=True)
    ap.add_argument('--games',type=int,default=GAMES)
    a=ap.parse_args()
    cohort(a.players,a.start,a.games)
