"""H585: exhaustive one-/two-swap original-deal adversarial neighborhood of H583.

These are OFFLINE all-hands certificates, not playable private-hand policies.
Every tested state preserves the 30 original physical cards and the FIVE 6x5
standard deal. Each literal 1-swap / 2-swap candidate is deduplicated by the
full sorted numerical hand tuple; no random sampling enters the neighborhood.
"""
from collections import Counter
from itertools import combinations
from h583_rainbow_hall import WITNESS
from h584_complete_open_hands import exact_winning_schedule, verify
from h580_rank_window_certificate import find_cap3_representatives

def original_ok(hands):
    return len(hands)==5 and all(len(hand)==6 for hand in hands) and \
        Counter(rank for hand in hands for rank in hand)==Counter({r:3 for r in range(1,11)})

def neighboring_original_deals(state):
    """All distinct ways to exchange one physical card between two seats."""
    seen=set()
    for a,b in combinations(range(5),2):
        for va in set(state[a]):
            for vb in set(state[b]):
                if va==vb:
                    continue
                hands=[list(hand) for hand in state]
                hands[a].remove(va)
                hands[a].append(vb)
                hands[b].remove(vb)
                hands[b].append(va)
                next_state=tuple(tuple(sorted(h)) for h in hands)
                if next_state not in seen:
                    seen.add(next_state)
                    assert original_ok(next_state)
                    yield next_state

def run(depth=1, classify_window=True):
    assert depth in (1,2)
    start=tuple(tuple(sorted(hand)) for hand in WITNESS)
    assert original_ok(start)
    # Exactly all states of minimum swap distance at most 'depth'.
    frontier={start}
    all_states={start}
    hist=[]
    for distance in range(1,depth+1):
        nxt=set()
        for state in frontier:
            nxt.update(neighboring_original_deals(state))
        frontier=nxt-all_states
        all_states.update(frontier)
        hist.append(len(frontier))
    found_window=0
    omitted_window=0
    total=0
    for state in sorted(all_states):
        rows=exact_winning_schedule(state)
        if rows is None:
            print("EXACT INITIAL DEAL IMPOSSIBLE:",state,flush=True)
            raise AssertionError("Found original FIVE open-hands counterexample")
        assert verify(state,rows)
        total+=1
        if classify_window:
            if find_cap3_representatives(state) is not None:
                found_window+=1
            else:
                omitted_window+=1
    result={'distance':depth,'distinct_exact_original_states':total,
            'new_states_by_swap_distance':hist,
            'H580_cap3_certified':found_window if classify_window else None,
            'H580_cap3_excluded_but_H584_winnable':omitted_window if classify_window else None,
            'H584_exact_winnable':total,
            'H584_exact_impossible':0}
    print("H585",result,flush=True)
    return result

if __name__ == "__main__":
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("--distance",type=int,choices=(1,2),default=1)
    a.add_argument("--no-window-classification",action="store_true")
    options=a.parse_args()
    run(options.distance,not options.no_window_classification)
