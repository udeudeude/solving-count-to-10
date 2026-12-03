"""Exact paired-contingency escape from two-seat coordinate optima in SIX.

Both nominated players reconstruct an identical PUBLIC plan from the first
three rounds' attributable plays.  A simultaneous flip of one hypothetical
private-hand type for each player is accepted only if it strictly increases
the exact physically weighted team-win payoff.  Neither player knows the
other's actual hand.  This is a block-coordinate search over decentralized
prescriptions, not post-deal discussion.

The enumerator here is intentionally independent of joint_six.py and
verifies its physically weighted expected-score diagnostics before searching.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from math import comb, sqrt
from random import Random

from game import deal, play
from evolved_codebook import BookSix
from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from joint_six import JointSix, nominated_seats, public_team_plan
from final_round_reservation import independent_replay


@lru_cache(maxsize=128)
def public_block_plan(history):
    if len(history) != 3:
        raise ValueError("expected three prior public rounds")
    target = history[-1][2]
    seats, old, diagnostics = public_team_plan(history)
    if not old:
        return seats, old, (0, 0, 0, 0, 0)
    discarded = Counter(v for _, moves, _ in history for _, v in moves)
    remaining = tuple(3 - discarded[v] for v in range(1, 11))
    pool = [v for v in range(1, 11) for _ in range(remaining[v-1])]
    pairs = candidate_pairs(pool)
    base = BookSix()
    options = []
    for p in range(6):
        opts = []
        for pair in pairs:
            if prior_play_compatible(base, pair, history, p):
                opts.append((pair, base(pair, target, history, p, Random(0))))
        if not opts:
            raise AssertionError(("no compatible type",p))
        options.append(opts)

    aggregates = defaultdict(lambda: [0,0,0,0,0])
    actual_types = [None] * 6
    actions = [None] * 6
    worlds = 0

    def visit(p, left, weight):
        nonlocal worlds
        if p == 6:
            if any(left):
                return
            worlds += 1
            a, b = actual_types[seats[0]], actual_types[seats[1]]
            payoff = aggregates[(a,b)]
            payoff[0] += weight
            for i in (0,1):
                actions[seats[0]] = a[i]
                for j in (0,1):
                    actions[seats[1]] = b[j]
                    counts = [0]*10
                    for value in actions:
                        counts[value-1] += 1
                    payoff[1+2*i+j] += weight * int(
                        win_from_fourth(target, tuple(counts), remaining))
            return
        for pair, move in options[p]:
            a, b = pair
            x, y = a-1, b-1
            if left[x] < (2 if x == y else 1) or left[y] < 1:
                continue
            ways = comb(left[x],2) if x == y else left[x]*left[y]
            nxt = list(left)
            nxt[x] -= 1
            nxt[y] -= 1
            actual_types[p] = pair
            actions[p] = move
            visit(p+1,tuple(nxt),weight*ways)

    visit(0,remaining,1)
    mass = sum(v[0] for v in aggregates.values())
    if mass != diagnostics[3]:
        raise AssertionError(("independent physical normalization",mass,diagnostics[3]))
    world_items = [(a,b,tuple(weights[1:]))
                   for (a,b),weights in aggregates.items()]
    maps = [{h: h.index(action) for h, action in old[seat].items()}
            for seat in seats]

    def score():
        return sum(pay[2*maps[0][a]+maps[1][b]]
                   for a,b,pay in world_items)

    initial = score()
    if initial != diagnostics[2]:
        raise AssertionError(("independent world-payoff parity",initial,diagnostics[2]))
    block_moves = 0
    iterations = 0

    # A unilateral type flip is already unprofitable in the earlier
    # coordinate optimum.  A COORDINATED pair flip might be profitable.
    for iterations in range(1, 21):
        losses = [defaultdict(int),defaultdict(int)]
        cross = {}
        for a,b,pay in world_items:
            i,j = maps[0][a], maps[1][b]
            c = pay[2*i+j]
            losses[0][a] += pay[2*(1-i)+j] - c
            losses[1][b] += pay[2*i+(1-j)] - c
            cross[a,b] = (pay[2*(1-i)+(1-j)] -
                          pay[2*(1-i)+j] - pay[2*i+(1-j)] + c)
        # Include only flexible pairs: duplicate types have no genuine action flip.
        winner = None
        best_gain = 0
        for (a,b),interaction in cross.items():
            if a[0] == a[1] or b[0] == b[1]:
                continue
            gain = losses[0][a] + losses[1][b] + interaction
            if gain > best_gain:
                best_gain, winner = gain, (a,b)
        if winner is None:
            break
        a,b = winner
        previous = score()
        maps[0][a] ^= 1
        maps[1][b] ^= 1
        if score() - previous != best_gain:
            raise AssertionError("pair-flip delta mismatch")
        block_moves += 1

        # Restore a coordinate-best-response fixed point after the block move.
        for _ in range(20):
            changed = False
            for side in (0,1):
                score_by_type = defaultdict(lambda: [0,0])
                for aa,bb,pay in world_items:
                    hand = aa if side == 0 else bb
                    other = maps[1-side][bb if side == 0 else aa]
                    for choice in (0,1):
                        score_by_type[hand][choice] += pay[
                            2*choice+other if side == 0 else 2*other+choice]
                for hand, values in score_by_type.items():
                    if hand[0] == hand[1]:
                        continue
                    chosen = maps[side][hand]
                    rival = 1-chosen
                    if values[rival] > values[chosen]:
                        maps[side][hand] = rival
                        changed = True
            if not changed:
                break
    final = score()
    if final < initial:
        raise AssertionError("paired exact optimization regressed")
    updated = {
        seat: {pair: pair[slot] for pair,slot in mapping.items()}
        for seat,mapping in zip(seats,maps)
    }
    return seats,updated,(initial,final,block_moves,mass,worlds)


@dataclass(frozen=True)
class BlockSix:
    base: object = BookSix()

    def __post_init__(self):
        if self.base != BookSix():
            raise ValueError("the public posterior requires exactly BookSix")

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand,target,history,player,rng)
        if (len(history)!=3 or len(hand)!=2 or hand[0]==hand[1]
                or player not in nominated_seats(target)):
            return old
        _,team,_ = public_block_plan(history)
        return team.get(player,{}).get(tuple(sorted(hand)),old)


def cohort(start, n, audit=10):
    strategies = {"joint":JointSix(),"block":BlockSix()}
    out={key:bytearray(n) for key in strategies}
    positive_states=Counter()
    diagnostic=None
    for k in range(n):
        hands=deal(6,Random(start+k))
        for name,policy in strategies.items():
            if k<audit:
                success,trace=play(hands,policy,trace=True,cards_per_turn=1)
                if (independent_replay(hands,trace)>10)!=success:
                    raise AssertionError("independent game replay disagreement")
            else:
                success,trace=play(hands,policy,trace=True,cards_per_turn=1)
            out[name][k]=success
            if name=="joint" and len(trace)>=3:
                hist=tuple(trace[:3])
                if hist[-1][2]<=10:
                    positive_states[hist]+=1
    opportunities = 0
    gains = []
    rb_gain = 0.0
    for history, multiplicity in positive_states.items():
        _,_,data=public_block_plan(history)
        if data[1]>data[0]:
            opportunities+=1
            gains.append(data[1]-data[0])
            # Rao-Blackwellization: exact conditional win gain rather than
            # noisy realization for each actual dealt hand.
            rb_gain += multiplicity * (data[1]-data[0]) / data[3]
    return out, (len(positive_states),opportunities,max(gains,default=0),
                 100*rb_gain/n)


def report(start,out,diag):
    old,new=out["joint"],out["block"]
    rescues=sum(bool(a) and not bool(b) for a,b in zip(new,old))
    regress=sum(bool(b) and not bool(a) for a,b in zip(new,old))
    n=len(old)
    difference=(rescues-regress)/n
    variance=((rescues+regress)/n-difference*difference)*n/(n-1)
    half=1.96*sqrt(max(0,variance)/n)
    print("BLOCK_SIX",start,"deals",n,"joint",sum(old),"block",sum(new),
          "rescued",rescues,"regressed",regress,
          "paired_gain_pp",round(100*difference,4),
          "95_half_pp",round(100*half,4),
          "public_histories",diag[0],"improvable_states",diag[1],
          "largest_exact_payoff_gain",diag[2],
          "exact_posterior_expected_gain_pp",round(diag[3],6),flush=True)


if __name__ == "__main__":
    import sys
    start=int(sys.argv[1]) if len(sys.argv)>1 else 89100000
    n=int(sys.argv[2]) if len(sys.argv)>2 else 20
    out,diagnostics=cohort(start,n)
    report(start,out,diagnostics)
