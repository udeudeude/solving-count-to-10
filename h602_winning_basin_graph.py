"""H602: exact original FOUR/FIVE/SIX penultimate winning-basin topology.

Frozen BEFORE reading H602 outcomes in H602_FROZEN_WINNING_BASIN_TOPOLOGY.md.
Recomputes physical outcomes independently of H597's tail enumerator.
ALL opponent cards used only for retrospective diagnosis, NEVER a live policy.
"""
import argparse
import json
from collections import Counter, deque
from itertools import product
from math import prod
from random import Random

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay

ARCHIVE = "H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json"
CAP = {4: 7, 5: 6, 6: 5}
KEY = {4: "four", 5: "five", 6: "six"}
EXPECTED = {4: (12, 296, 93), 5: (15, 400, 67), 6: (30, 1144, 186)}


def local_advance(target, row):
    """Deliberately independent implementation of original uniqueness rule."""
    count = Counter(row)
    while target < 11 and count[target] == 1:
        target += 1
    return target


def take_row(hands, moves):
    stock = [list(h) for h in hands]
    assert len(stock) == len(moves)
    for seat, rank in enumerate(moves):
        if rank not in stock[seat]:
            raise AssertionError(("nonphysical", seat, rank, stock[seat]))
        stock[seat].remove(rank)
    return tuple(tuple(hand) for hand in stock)


def topology(options, good_rows):
    """Exact graph induced by successful rows in a Cartesian action product.

    Includes all alternate distinct cards at a single seat as graph edges.
    Good rows may be empty for synthetic tests, but original cases have W>0.
    """
    options = tuple(tuple(sorted(set(h))) for h in options)
    vertices = tuple(product(*options))
    assert len(vertices) == prod(len(x) for x in options)
    assert len(vertices) == len(set(vertices))
    all_vertex = set(vertices)
    good = set(tuple(x) for x in good_rows)
    assert good <= all_vertex
    degree = sum(len(x)-1 for x in options)
    neighboring_good = {}
    total_gg_directed = 0
    for row in good:
        neighbors = set()
        for s in range(len(options)):
            for value in options[s]:
                if value == row[s]:
                    continue
                trial = row[:s] + (value,) + row[s+1:]
                if trial in good:
                    neighbors.add(trial)
        neighboring_good[row] = neighbors
        total_gg_directed += len(neighbors)
    assert total_gg_directed % 2 == 0
    edges = total_gg_directed//2
    boundary = len(good)*degree - total_gg_directed
    isolated = sum(len(neigh)==0 for neigh in neighboring_good.values())
    seen = set()
    components = []
    for origin in good:
        if origin in seen:
            continue
        group = {origin}
        seen.add(origin)
        frontier = deque([origin])
        while frontier:
            for other in neighboring_good[frontier.popleft()]:
                if other not in seen:
                    seen.add(other)
                    group.add(other)
                    frontier.append(other)
        components.append(len(group))
    assert sum(components) == len(good)
    assert boundary >= 0 and edges >= 0 and 0 <= isolated <= len(good)
    assert edges + boundary == len(good)*degree - edges
    fixed_seats = [s for s,opts in enumerate(options)
                   if len(opts)>1 and good
                   and len({row[s] for row in good})==1]
    return dict(all_rows=len(vertices), good_rows=len(good),
                per_vertex_degree=degree, winning_edges=edges,
                winning_isolates=isolated, loss_boundary_edges=boundary,
                good_components=len(components),
                largest_good_component=max(components, default=0),
                fixed_nontrivial_seats=fixed_seats,
                total_good_degree=len(good)*degree,
                isolated_share=(isolated/len(good) if good else None),
                volume=len(good)/len(vertices))


def physical_case(players, expected):
    assert players in CAP
    seed = expected["seed"]
    physical = deal(players, Random(seed))
    sizes = (8,8,7,7) if players==4 else (30//players,)*players
    assert tuple(map(len, physical)) == sizes
    assert Counter(x for h in physical for x in h) == Counter(
        {v: 3 for v in range(1, 11)})
    won, history = play(physical, champion_standard(players),
                        Random(seed+10_000_000),
                        trace=True, cards_per_turn=1)
    assert not won and len(history) == CAP[players]
    assert independent_replay(physical, history) <= 10
    assert all(tuple(s for s,v in moves)==tuple(range(players))
               for _,moves,_end in history)
    assert all(before <= after <= 11
               for before,_moves,after in history)
    # Verify a SECOND count implementation against EVERY original source row.
    t = 1
    stock = tuple(tuple(h) for h in physical)
    for before, moves, after in history:
        assert before == t
        row = tuple(v for _s,v in moves)
        t = local_advance(t, row)
        assert t == after
        stock = take_row(stock, row)
    prefix = history[:CAP[players]-2]
    hands = tuple(tuple(h) for h in physical)
    for _before, moves, _after in prefix:
        hands = take_row(hands, tuple(v for _s,v in moves))
    first_target = history[CAP[players]-2][0]
    old = tuple(v for _s,v in history[CAP[players]-2][1])
    assert first_target == expected["first_target"]
    assert tuple(expected["champion_penultimate"]) == old
    options = tuple(sorted(set(h)) for h in hands)
    assert len(options)==players
    assert prod(map(len, options)) == expected["legal_joint_rows"]
    outcomes = {}
    winner_example = None
    by_dist = Counter()
    for joint in product(*options):
        after = local_advance(first_target, joint)
        if after > 10:
            candidates = [()]
        else:
            left = take_row(hands, joint)
            candidates = [
                last for last in product(*(sorted(set(h)) for h in left))
                if local_advance(after, last)==11
            ]
        if candidates:
            outcomes[joint] = len(candidates)
            d = sum(a != b for a,b in zip(old,joint))
            by_dist[d] += 1
            if winner_example is None:
                winner_example=(joint, candidates[0])
    assert 0 not in by_dist
    assert len(outcomes)==expected["winning_joint_rows"]
    assert sum(outcomes.values())==expected["winning_final_sequences"]
    assert {int(k):v for k,v in expected["winning_rows_by_distance"].items()} == dict(by_dist)
    assert min(by_dist)==expected["min_distance"]
    assert winner_example is not None
    # Independently replay physically owned actual winning witness.
    row,final = winner_example
    t1=local_advance(first_target,row)
    witness=list(prefix)+[(first_target,tuple(enumerate(row)),t1)]
    if final:
        witness.append((t1,tuple(enumerate(final)),local_advance(t1,final)))
    assert independent_replay(physical,tuple(witness))>10
    graph=topology(options,outcomes)
    assert graph["all_rows"]==expected["legal_joint_rows"]
    assert graph["good_rows"]==expected["winning_joint_rows"]
    return dict(seed=seed,players=players,minimum_repair_distance=expected["min_distance"],
                rank_silent=expected["rank_silent"],**graph)


def study(players):
    assert players in CAP
    with open(ARCHIVE,encoding="utf-8") as inp:
        source=json.load(inp)
    assert source["exhaustive_all_physical_final_row"]
    cases=source["results"][KEY[players]]["cases"]
    assert len(cases)==EXPECTED[players][0]
    results=[physical_case(players, expected) for expected in cases]
    A=sum(x["all_rows"] for x in results)
    W=sum(x["good_rows"] for x in results)
    assert (len(results),A,W)==EXPECTED[players]
    I=sum(x["winning_isolates"] for x in results)
    E=sum(x["winning_edges"] for x in results)
    B=sum(x["loss_boundary_edges"] for x in results)
    assert sum(x["total_good_degree"] for x in results)==2*E+B
    total=dict(players=players,cases=len(results),all_joint_rows=A,
               winning_joint_rows=W,winning_isolates=I,
               isolate_fraction_choice_weighted=I/W,
               winning_edges=E,loss_boundary_edges=B,
               completely_isolated_cases=sum(x["winning_isolates"]==x["good_rows"]
                                              for x in results),
               any_connected_winners_cases=sum(x["winning_edges"]>0
                                               for x in results),
               number_cases_all_winners_single_component=sum(
                   x["good_components"]==1 for x in results),
               mean_case_isolated_share=sum(x["isolated_share"] for x in results)/len(results),
               fixed_seats_every_win_cases=sum(bool(x["fixed_nontrivial_seats"])
                                               for x in results),
               largest_isolated_examples=sorted(results,
                   key=lambda x:(-x["isolated_share"],-x["good_rows"],x["seed"]))[:8],
               largest_nontrivial_isolation_at_least_half=[
                   x for x in results if x["good_rows"]>=2
                   and x["isolated_share"]>=.5],
               all_cases=results)
    print("H602_COMPLETE "+json.dumps(total,sort_keys=True),flush=True)
    return total


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,required=True,choices=(4,5,6))
    args=parser.parse_args()
    study(args.players)
