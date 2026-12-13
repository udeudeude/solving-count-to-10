"""H604: retrospective independent recombination of winning original STANDARD joint rows.

The full deal is visible ONLY to this exact post-hoc oracle; this is not a playable
hidden-hand strategy or a new population sample. Registered before H604 results.
"""
import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h602_winning_basin_graph import local_advance, take_row, topology
from final_round_reservation import independent_replay

SOURCE = 'H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json'
CAPS = {4: 7, 5: 6, 6: 5}
KEYS = {4: 'four', 5: 'five', 6: 'six'}
EXPECTED = {4: (12, 296, 93), 5: (15, 400, 67), 6: (30, 1144, 186)}


def ballot_geometry(options, winners):
    """Exact uniform independent recombination of marginals of SUCCESSFUL rows.

    Draw one uniformly selected successful row independently FOR EACH SEAT and
    retain just that seat's action. This yields product-of-marginals, not a
    joint uniform winning row. Fractions are exact, not Monte Carlo estimates.
    """
    options = tuple(tuple(sorted(set(o))) for o in options)
    valid = set(product(*options))
    good = set(map(tuple, winners))
    assert good and good <= valid
    W, seats = len(good), len(options)
    counts = [Counter(row[s] for row in good) for s in range(seats)]
    modes = [tuple(x for x in opts if counts[s][x] == max(counts[s].values()))
             for s, opts in enumerate(options)]
    modal_rows = list(product(*modes))
    modal_wins = sum(row in good for row in modal_rows)
    modal_losses = len(modal_rows)-modal_wins
    assert modal_wins + modal_losses == prod(map(len,modes))
    weighted_wins = sum(prod(counts[s][row[s]] for s in range(seats))
                        for row in good)
    total_draws = W ** seats
    p = Fraction(weighted_wins, total_draws)
    assert 0 < p <= 1
    # A product support is exactly the projection box; independence puts
    # strictly positive probability on EVERY row of this box.
    box = set(product(*(tuple(counts[s]) for s in range(seats))))
    rectangular = box == good
    assert (p == 1) == rectangular
    return dict(available_rows=len(valid), winners=W, modes=[list(m) for m in modes],
                modal_rows=len(modal_rows), modal_wins=modal_wins,
                modal_losses=modal_losses, all_modal_combinations_fail=modal_wins==0,
                unique_mode=all(len(m)==1 for m in modes),
                full_support_rows=len(box),
                globally_rectangular=rectangular,
                recombined_win_numerator=p.numerator,
                recombined_win_denominator=p.denominator,
                recombined_win_probability=float(p),
                recombined_loss_probability=float(1-p),
                independent_draw_count=total_draws)


def original_case(players, case):
    seed = case['seed']
    physical = deal(players, Random(seed))
    assert Counter(x for h in physical for x in h) == Counter({r:3 for r in range(1,11)})
    assert tuple(map(len,physical)) == ((8,8,7,7) if players==4 else (30//players,)*players)
    won, history = play(physical, champion_standard(players),
                        Random(seed+10_000_000), trace=True, cards_per_turn=1)
    assert not won and len(history)==CAPS[players]
    assert independent_replay(physical, history)<=10
    prefix = history[:-2]
    target = history[-2][0]
    old = tuple(card for seat,card in history[-2][1])
    assert target==case['first_target']
    assert list(old)==case['champion_penultimate']
    hands = tuple(tuple(h) for h in physical)
    for t,moves,after in prefix:
        assert t<=after
        hands=take_row(hands,tuple(card for seat,card in moves))
    options=tuple(tuple(sorted(set(hand))) for hand in hands)
    assert len(options)==players and prod(map(len,options))==case['legal_joint_rows']
    winners=[]
    by_distance=Counter()
    for row in product(*options):
        after=local_advance(target,row)
        if after==11:
            success=True
        else:
            remain=take_row(hands,row)
            success=any(local_advance(after,last)==11
                        for last in product(*(sorted(set(h)) for h in remain)))
        if success:
            winners.append(row)
            by_distance[sum(a!=b for a,b in zip(row,old))]+=1
    assert len(winners)==case['winning_joint_rows']
    assert dict(by_distance)=={int(k):v for k,v in case['winning_rows_by_distance'].items()}
    assert 0 not in by_distance
    geo=ballot_geometry(options,winners)
    topo=topology(options,winners)
    assert geo['available_rows']==topo['all_rows']==case['legal_joint_rows']
    assert geo['winners']==topo['good_rows']==case['winning_joint_rows']
    if geo['globally_rectangular']:
        assert topo['good_components']==1
    return dict(players=players, seed=seed, minimum_repair_distance=case['min_distance'],
                rank_silent=case['rank_silent'],
                winning_components=topo['good_components'],
                winning_isolates=topo['winning_isolates'], **geo)


def study(players):
    with open(SOURCE,encoding='utf-8') as f:
        archive=json.load(f)
    assert archive['exhaustive_all_physical_final_row']
    cases=archive['results'][KEYS[players]]['cases']
    assert len(cases)==EXPECTED[players][0]
    full=[original_case(players,c) for c in cases]
    assert (len(full),sum(x['available_rows'] for x in full),
            sum(x['winners'] for x in full)) == EXPECTED[players]
    unexpected=[x for x in full if x['all_modal_combinations_fail']]
    nonrect=[x for x in full if not x['globally_rectangular']]
    summary=dict(players=players,case_count=len(full),
                 original_legal_rows=sum(x['available_rows'] for x in full),
                 original_winning_rows=sum(x['winners'] for x in full),
                 nonrectangular_cases=len(nonrect),
                 all_modal_fail_cases=len(unexpected),
                 strict_modal_fail_cases=sum(x['unique_mode'] for x in unexpected),
                 any_modal_fail_cases=sum(x['modal_losses']>0 for x in full),
                 winning_row_weighted_recombined_win_rate=(
                     sum(x['winners']*x['recombined_win_probability'] for x in full) /
                     sum(x['winners'] for x in full)),
                 worst_recombination_cases=sorted(full,key=lambda x:(x['recombined_win_probability'],x['seed']))[:7],
                 all_modal_fail_examples=unexpected[:10],cases=full)
    print('H604_COMPLETE '+json.dumps(summary,sort_keys=True),flush=True)
    return summary


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--players',type=int,required=True,choices=(4,5,6))
    study(ap.parse_args().players)
