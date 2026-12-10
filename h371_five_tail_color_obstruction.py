"""H371 exact two-color terminal obstruction in an authentic FIVE deal.

Each remaining hand contains two cards and all five players must choose one in
each of two turns. Enumerate all 2^5 first-turn orientation assignments; the
last-turn cards are then forced. This is an OFFLINE proof, not a policy.
"""
from collections import Counter
from itertools import product
from random import Random
from game import deal, play
from standard_champions import champion_standard

RESIDUAL = ((7,8),(3,9),(4,10),(5,10),(1,6))
SEED = 20253660038

def advance(target, moves):
    multiplicity = Counter(moves)
    while target <= 10 and multiplicity[target] == 1:
        target += 1
    return target

def terminal_profiles():
    outcomes = []
    for bits in product((0,1), repeat=5):
        first = tuple(pair[bit] for pair, bit in zip(RESIDUAL,bits))
        last = tuple(pair[1-bit] for pair, bit in zip(RESIDUAL,bits))
        middle = advance(3, first)
        final = advance(middle, last)
        outcomes.append((bits,first,last,middle,final))
    assert len(outcomes) == 32
    return outcomes

def physical_champion_prefix():
    original=deal(5,Random(SEED))
    won,history=play(original, champion_standard(5),Random(SEED+7500000),
                     trace=True,cards_per_turn=1)
    assert not won and len(history)==6
    assert history[3][2]==3
    remaining=[list(h) for h in original]
    for _before,moves,_after in history[:4]:
        for seat,value in moves:
            remaining[seat].remove(value)
    assert tuple(tuple(sorted(h)) for h in remaining)==tuple(
        tuple(sorted(pair)) for pair in RESIDUAL)
    return history[:4]

def exact_result():
    rows=terminal_profiles()
    frequency=Counter(r[3] for r in rows)
    wins=[r for r in rows if r[4]>10]
    closest=[r for r in rows if r[4]==max(x[4] for x in rows)]
    return {
        "physical_seed":SEED, "remaining_private_pairs":RESIDUAL,
        "first_row_count":len(rows), "winning_schedules":len(wins),
        "first_turn_target_frequency":dict(sorted(frequency.items())),
        "maximum_final_target":max(r[4] for r in rows),
        "unique_closest":closest[0] if len(closest)==1 else closest,
        "after_four_actual_public_target":physical_champion_prefix()[-1][2]
    }

if __name__=="__main__":
    import json
    print(json.dumps(exact_result(),sort_keys=True))
