"""Exact three-seat common-public contingency planning for STANDARD six players.

Only pre-deal BookSix conventions, the first three publicly attributable
rounds, and each player's own remaining pair enter actual decisions. Every
seat independently computes an identical prescription table over HYPOTHETICAL
private pairs, then selects its own entry. No actual opponent hand is read.

Initialize the first two tables from JointSix and optimize the third seat
exactly, reproducing ThirdSix in conditional expectation. Then perform
monotone shared-public coordinate improvements for all three seats. The
conditional posterior expected success cannot be worse than ThirdSix, but
individual dealt hands can regress, and global optimality is not claimed.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from math import comb, sqrt
from random import Random

from evolved_codebook import BookSix
from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from game import deal, play
from joint_six import nominated_seats, public_team_plan
from third_six import ThirdSix, third_seat
from final_round_reservation import independent_replay


@lru_cache(maxsize=128)
def public_three_plan(history, nomination_mode="fixed", base=None):
    """Return (three seats, public contingency maps, exact payoff diagnostics).

    Diagnostics = (JointSix score, third-seat best-response score,
                   final three-seat score, posterior mass, world count,
                   number of beneficial additional prescription changes).
    Every score is an integer physical-world-weighted numerator under the
    same exact opening-conditioned posterior.
    """
    if len(history) != 3:
        raise ValueError("requires three rounds of public history")
    target = history[-1][2]
    base = BookSix() if base is None else base
    first_two, joint, diag = public_team_plan(history, nomination_mode, base)
    if nomination_mode == "fixed":
        third = third_seat(target)
    else:
        from public_role_oracle import public_nominations
        third = public_nominations(6, history, nomination_mode)[2]
    seats = (*first_two, third)
    if not joint:
        return seats, {}, (0, 0, 0, 0, 0, 0)

    discarded = Counter(v for _, moves, _ in history for _, v in moves)
    remaining = tuple(3-discarded[v] for v in range(1,11))
    pool = [v for v in range(1,11) for _ in range(remaining[v-1])]
    candidates = candidate_pairs(pool)

    options = []
    for p in range(6):
        admissible = []
        for pair in candidates:
            if prior_play_compatible(base, pair, history, p):
                admissible.append((pair, base(pair, target, history, p, Random(0))))
        if not admissible:
            raise AssertionError(("no public-compatible private type", p))
        options.append(tuple(admissible))

    # Aggregate by all three nominated hypothetical types. Each 8-entry
    # payoff vector enumerates every independently legal action combination.
    aggregate = defaultdict(lambda: [0]*9)
    hands = [None]*6
    baseline = [0]*6
    world_count = 0
    cached_wins = {}

    def visit(p, left, weight):
        nonlocal world_count
        if p == 6:
            if any(left):
                return
            world_count += 1
            types = tuple(hands[seat] for seat in seats)
            item = aggregate[types]
            item[0] += weight
            for mask in range(8):
                moves = list(baseline)
                for i, seat in enumerate(seats):
                    moves[seat] = types[i][(mask >> (2-i)) & 1]
                cnt = [0]*10
                for move in moves:
                    cnt[move-1] += 1
                cnt = tuple(cnt)
                if cnt not in cached_wins:
                    cached_wins[cnt] = int(win_from_fourth(target,cnt,remaining))
                item[mask+1] += weight*cached_wins[cnt]
            return

        for pair, action in options[p]:
            a,b = pair
            x,y=a-1,b-1
            if left[x] < (2 if x == y else 1) or left[y] < 1:
                continue
            ways = comb(left[x],2) if x==y else left[x]*left[y]
            nxt = list(left)
            nxt[x] -= 1
            nxt[y] -= 1
            hands[p] = pair
            baseline[p] = action
            visit(p+1, tuple(nxt), weight*ways)

    visit(0,remaining,1)
    mass = sum(pay[0] for pay in aggregate.values())
    if mass != diag[3]:
        raise AssertionError(("independent posterior normalization",mass,diag[3]))
    worlds = [(types, tuple(data[1:])) for types,data in aggregate.items()]
    maps = []
    for i,seat in enumerate(seats):
        types = sorted({types[i] for types,_ in worlds})
        if i<2:
            mapping = {pair: pair.index(joint[seat][pair]) for pair in types}
        else:
            mapping = {pair: pair.index(base(pair,target,history,seat,Random(0)))
                       for pair in types}
        maps.append(mapping)

    def score():
        total = 0
        for types, pay in worlds:
            index = (4*maps[0][types[0]] + 2*maps[1][types[1]]
                     + maps[2][types[2]])
            total += pay[index]
        return total

    initial = score()
    if initial != diag[2]:
        raise AssertionError(("JointSix expected-score parity",initial,diag[2]))

    def improve_seat(seat):
        sums = defaultdict(lambda: [0,0])
        for types,pay in worlds:
            active = types[seat]
            mask = [maps[j][types[j]] for j in range(3)]
            for action in (0,1):
                mask[seat] = action
                index = 4*mask[0]+2*mask[1]+mask[2]
                sums[active][action] += pay[index]
        changes = 0
        for pair, points in sums.items():
            if pair[0] == pair[1]:
                continue
            old = maps[seat][pair]
            alternative = 1-old
            if points[alternative] > points[old]:
                maps[seat][pair] = alternative
                changes += 1
        return changes

    improve_seat(2)
    after_third = score()
    if after_third < initial:
        raise AssertionError("third-seat improvement lowered expected payoff")

    changes = 0
    for _ in range(12):
        altered = sum(improve_seat(i) for i in (0,1,2))
        changes += altered
        if not altered:
            break
    final = score()
    if final < after_third:
        raise AssertionError("jointly coordinated three-seat payoff decreased")
    plan = {seat: {pair: pair[index] for pair,index in mapping.items()}
            for seat,mapping in zip(seats,maps)}
    return seats, plan, (initial,after_third,final,mass,world_count,changes)


@dataclass(frozen=True)
class JointThreeSix:
    base: object = BookSix()

    def __post_init__(self):
        if self.base != BookSix():
            raise ValueError("posterior assumes exactly BookSix first-three rounds")

    def __call__(self,hand,target,history,player,rng):
        old = self.base(hand,target,history,player,rng)
        if (len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]
                or player not in (*nominated_seats(target), third_seat(target))):
            return old
        _, plan, _ = public_three_plan(history)
        return plan.get(player,{}).get(tuple(sorted(hand)),old)


def cohort(start,n,audit=20):
    policies = {"third":ThirdSix(), "joint_three":JointThreeSix()}
    out = {key:bytearray(n) for key in policies}
    for k in range(n):
        hands = deal(6,Random(start+k))
        for name,policy in policies.items():
            if k < audit:
                won,trace=play(hands,policy,trace=True,cards_per_turn=1)
                if (independent_replay(hands,trace)>10)!=won:
                    raise AssertionError("one-card independent replay disagreement")
            else:
                won=play(hands,policy,cards_per_turn=1)
            out[name][k] = won
    return out


def report(start,out):
    prior, new = out["third"],out["joint_three"]
    rescue=sum(bool(n) and not bool(o) for n,o in zip(new,prior))
    regress=sum(bool(o) and not bool(n) for n,o in zip(new,prior))
    n=len(new)
    gain=(rescue-regress)/n
    var=((rescue+regress)/n-gain*gain)*n/(n-1)
    half=1.96*sqrt(max(0,var)/n)
    print("SIX_JOINT_THREE",start,"N",n,"third",sum(prior),
          "joint_three",sum(new),"rescues",rescue,"regressions",regress,
          "gain_pp",round(100*gain,5),"95half_pp",round(100*half,5),
          "rescue_seed",next((start+i for i,(a,b) in enumerate(zip(new,prior))
                              if a and not b),None),
          "regression_seed",next((start+i for i,(a,b) in enumerate(zip(new,prior))
                                 if b and not a),None),flush=True)


if __name__=="__main__":
    import sys
    start=int(sys.argv[1]) if len(sys.argv)>1 else 89800000
    n=int(sys.argv[2]) if len(sys.argv)>2 else 100
    report(start,cohort(start,n,audit=min(n,20)))
