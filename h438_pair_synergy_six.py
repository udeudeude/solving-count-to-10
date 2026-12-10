"""H438: exact posterior cross-seat pair-type synergistic escape for SIX.

No hidden-hand access: each acting seat receives only own hand and public
attributable history. The world tensor consists of H196-compatible *hypothetical*
original physical hands. Mixed finite differences identify joint flips that a
one-type coordinate ascent cannot discover.
"""
import argparse
import json
from collections import Counter, defaultdict
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard, pre_h191_standard
from exact_public_team_six import exact_public_team_plan_six

STARTS = (20406560000, 20406561000)
GAMES = 300


def pair_polish_exact(options, world_indices, winner, original_tables, max_swaps=2):
    """Best exact two-type cross-seat moves, never accepting score decreases.

    options[s][type] = (sorted pair, original reference action bit).
    world_indices contains only H196-*hypothetical* original-deck states
    with exact positive integer posterior weights. No actual private hand
    of any opponent is provided here.
    """
    if not 1 <= max_swaps <= 3 or len(options) < 2:
        raise ValueError("bounded multi-seat exact codebook polishing")
    if len(original_tables) != len(options) or any(
            len(row) != len(opts) for row, opts in zip(original_tables, options)):
        raise ValueError("inconsistent public codebook shape")
    tables = [list(row) for row in original_tables]

    def payoff(indices):
        actions = tuple(options[s][j][0][tables[s][j]]
                        for s, j in enumerate(indices))
        return winner(actions)

    def expected():
        return sum(weight * payoff(indices) for indices, weight in world_indices)

    score = expected()
    accepted = 0
    for _ in range(max_swaps):
        single_gain = defaultdict(int)
        mixed_gain = defaultdict(int)
        for indices, weight in world_indices:
            if weight <= 0:
                raise AssertionError("nonpositive physical posterior world")
            actions = [options[s][j][0][tables[s][j]]
                       for s, j in enumerate(indices)]
            baseline = winner(tuple(actions))
            possible = []
            deltas = {}
            for seat, kind in enumerate(indices):
                pair = options[seat][kind][0]
                if pair[0] == pair[1]:
                    continue
                trial = list(actions)
                trial[seat] = pair[1-tables[seat][kind]]
                delta = winner(tuple(trial)) - baseline
                possible.append(seat)
                deltas[seat] = delta
                single_gain[(seat, kind)] += weight * delta
            for ia, left in enumerate(possible):
                for right in possible[ia+1:]:
                    trial = list(actions)
                    trial[left] = options[left][indices[left]][0][
                        1-tables[left][indices[left]]]
                    trial[right] = options[right][indices[right]][0][
                        1-tables[right][indices[right]]]
                    # Exactly the mixed finite difference. Crucially this
                    # includes *distinct-rank* collision interference.
                    interaction = (winner(tuple(trial)) - baseline
                                   - deltas[left] - deltas[right])
                    key = ((left, indices[left]), (right, indices[right]))
                    mixed_gain[key] += weight * interaction
        best_key = None
        best_gain = 0
        for key in sorted(mixed_gain):
            a, b = key
            gain = single_gain[a] + single_gain[b] + mixed_gain[key]
            if gain > best_gain:
                best_key, best_gain = key, gain
        if best_key is None:
            break
        for seat, kind in best_key:
            tables[seat][kind] ^= 1
        verified = expected()
        if verified != score + best_gain:
            raise AssertionError(("mixed difference identity broken",
                                  score, best_gain, verified, best_key))
        score = verified
        accepted += 1
    return tables, score, accepted


class H438PairSynergySix:
    """H196-preserving public two-bit posterior optimizer."""
    def __call__(self, hand, target, history, seat, rng):
        if len(history) != 3 or len(hand) != 2:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        tables, mass, stats = exact_public_team_plan_six(
            tuple(history), 10000, 2, "best", "h116", "initial",
            "portfolio", True)
        if not tables:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H438 true own pair absent from exact support",
                                  seat, own))
        chosen = tables[seat][own]
        assert chosen in hand and mass > 0
        return chosen


def paired(candidate, baseline):
    if len(candidate) != len(baseline) or len(baseline) < 2:
        raise ValueError("independently paired game arrays required")
    r = sum(x and not y for x, y in zip(candidate, baseline))
    l = sum(y and not x for x, y in zip(candidate, baseline))
    d = (r-l)/len(baseline)
    n = r+l
    p = min(1.0, 2*sum(comb(n,j) for j in range(min(r,l)+1))/2**n) if n else 1.0
    variance = (n/len(baseline)-d*d)*len(baseline)/(len(baseline)-1)
    return dict(rescues=r, regressions=l, delta_pp=100*d,
                approx_half95_pp=196*(max(0.,variance)/len(baseline))**.5,
                exact_p_two_sided=p)


def cohort(start, games=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES:
        raise ValueError("only frozen SIX development seed blocks")
    flags = {name: bytearray(games) for name in ("H196","H438")}
    mechanism = Counter()
    first = {}
    for i in range(games):
        seed = start+i
        hands = deal(6, Random(seed))
        assert tuple(map(len,hands)) == (5,)*6
        assert Counter(v for h in hands for v in h) == Counter({
            v:3 for v in range(1,11)})
        traces = {}
        for name, policy in (("H196", champion_standard(6)),
                             ("H438", H438PairSynergySix())):
            won, hist = play(hands, policy, Random(seed+10000000),
                             trace=True, cards_per_turn=1)
            assert (independent_replay(hands, hist)>10) == won
            assert len(hist) <= 5 and (won or len(hist)==5)
            assert all(tuple(s for s,_v in moves) == tuple(range(6))
                       for _t,moves,_after in hist)
            flags[name][i] = int(won)
            traces[name] = hist
        assert traces["H196"][:3] == traces["H438"][:3], seed
        if traces["H196"] != traces["H438"]:
            mechanism["transcript_changed"] += 1
            first.setdefault("first_changed",seed)
        if flags["H438"][i] and not flags["H196"][i]:
            first.setdefault("first_rescue",seed)
        if flags["H196"][i] and not flags["H438"][i]:
            first.setdefault("first_regression",seed)
        if len(traces["H196"]) > 3:
            public = tuple(traces["H196"][:3])
            old, mass0, data0 = exact_public_team_plan_six(
                public,10000,2,"best","h116","initial","portfolio")
            new, mass1, data1 = exact_public_team_plan_six(
                public,10000,2,"best","h116","initial","portfolio",True)
            assert mass0 == mass1 and data1[2] >= data0[2], (seed, data0, data1)
            if old:
                assert new and data0[0] == data1[0]
                mechanism["posterior_available"] += 1
                mechanism["strict_exact_mass_gain"] += int(data1[2] > data0[2])
                mechanism["pair_extra_flips"] += data1[3] - data0[3]
                if data1[2] > data0[2]:
                    first.setdefault("first_exact_gain",seed)
            else:
                assert not new
                mechanism["public_fallback"] += 1
        if (i+1)%50 == 0:
            print("H438_PROGRESS",start,i+1,flush=True)
    out = dict(experiment="H438", players=6, start=start, games=games,
               wins={k:sum(v) for k,v in flags.items()},
               paired=paired(flags["H438"],flags["H196"]),
               flags_hex={k:bytes(v).hex() for k,v in flags.items()},
               mechanism=dict(mechanism), first_witnesses=first,
               all_original_full_games_independently_physically_replayed=True,
               caveat="SIX exploratory development only. Exact posterior score dominance, not individual win nonregression. No untouched championship holdout.")
    print("H438_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=GAMES)
    a=ap.parse_args()
    cohort(a.start,a.games)
