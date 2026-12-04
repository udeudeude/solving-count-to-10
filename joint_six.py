"""Exact public-posterior TWO-SEAT TEAM coordination in six-player STANDARD play.

At the start of round four, the first three rounds are already publicly
attributable and both of two nominated seats have two privately held cards.
Each independently reconstructs the SAME contingent plan for EVERY plausible
pair of each seat's cards; each executes only its own contingent instruction.
No other player's actual cards are accessed or announced.

The exact prior model is the preagreed BookSix() first-three-round policy.
The public state consists only of played (seat, number) pairs and count
advances. A complete posterior over possible remaining hands is weighted by
physical card-copy multiplicities, and the joint plan maximizes team victory
by monotone coordinate ascent, starting from BookSix. The FIRST update is
the exact Bayesian response of the formerly designated sole specialist;
subsequent updates allow both designated seats to respond to each other.
This proves conditional EXPECTED noninferiority to the single-specialist
champion given each public state under the stated prior and baseline
behavior of the other four seats. It does NOT imply pointwise dominance or
noninferiority to the separate simultaneous-independent-two-seat policy.

Exploratory independent local implementation: 85700000 (250 deals) and
85800000 (600 deals); holdouts reserved before promotion: 86000000 and
86100000 (10,000 identical paired deals for all compared policies each).
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from math import comb, sqrt
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import ExactExpectationDecision, win_from_fourth
from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from game import deal, play
from multi_exact_six import IndependentSpecialistsSix, paired


def nominated_seats(target):
    first = (target - 1) % 6
    return (first, (first + 1) % 6)


@lru_cache(maxsize=256)
def public_team_plan(history, nomination_mode="fixed", base=None):
    """Return (two seats, private-pair contingency tables, exact diagnostics).

    Diagnostics: (all-BookSix score, best single specialist score,
    final coordinated score, physical-world normalization, world types).
    Actual cards of opponents are nowhere an argument to this function.
    """
    if len(history) != 3:
        raise ValueError("six-player public team plan requires three rounds")
    target = history[-1][2]
    if nomination_mode == "fixed":
        seats = nominated_seats(target)
    else:
        from public_role_oracle import public_nominations
        seats = public_nominations(6, history, nomination_mode)[:2]
    played = Counter(v for _, moves, _ in history for _, v in moves)
    residual = tuple(3 - played[v] for v in range(1, 11))
    if min(residual) < 0 or sum(residual) != 12:
        raise ValueError("inconsistent three-round public transcript")
    if any(residual[v - 1] == 0 for v in range(target, 11)):
        return seats, {}, (0, 0, 0, 0, 0)

    base = BookSix() if base is None else base
    pool = [v for v in range(1, 11) for _ in range(residual[v-1])]
    pairs = candidate_pairs(pool)
    options = []
    for p in range(6):
        eligible = []
        for hand in pairs:
            if prior_play_compatible(base, hand, history, p):
                chosen = base(hand, target, history, p, Random(0))
                eligible.append((hand, chosen))
        if not eligible:
            raise AssertionError(("public history has no compatible hand", p))
        options.append(eligible)

    # The first two entries of each aggregate key are the two nominated
    # hypothetical private hands. The five weighted counters store total
    # physical-copy mass and the 2x2 expected team-win payoff array.
    aggregates = defaultdict(lambda: [0, 0, 0, 0, 0])
    hands = [None] * 6
    baseline = [None] * 6
    enumerated = 0

    def enumerate_world(p, left, weight):
        nonlocal enumerated
        if p == 6:
            if any(left):
                return
            enumerated += 1
            a,b = hands[seats[0]],hands[seats[1]]
            moves = list(baseline)
            bucket = aggregates[(a,b)]
            bucket[0] += weight
            for i, x in enumerate(a):
                moves[seats[0]] = x
                for j, y in enumerate(b):
                    moves[seats[1]] = y
                    counts = [0]*10
                    for v in moves:
                        counts[v-1] += 1
                    bucket[1 + 2*i+j] += weight * int(
                        win_from_fourth(target,tuple(counts),residual))
            return

        for hand, chosen in options[p]:
            a,b = hand
            x,y = a-1,b-1
            if left[x] < (2 if x == y else 1) or left[y] < 1:
                continue
            ways = comb(left[x],2) if x == y else left[x]*left[y]
            nxt = list(left)
            nxt[x] -= 1
            nxt[y] -= 1
            hands[p], baseline[p] = hand, chosen
            enumerate_world(p+1, tuple(nxt), weight * ways)

    enumerate_world(0, residual, 1)
    worlds = [(a,b,tuple(data[1:]))
              for (a,b),data in aggregates.items()]
    normalization = sum(data[0] for data in aggregates.values())
    if not 0 < normalization <= 7484400:
        raise AssertionError(("bad physical posterior normalization",
                              normalization,enumerated))

    handtypes = {i:sorted({w[i] for w in worlds}) for i in (0,1)}
    mapping = {
        i: {h:h.index(base(h,target,history,seats[i],Random(0)))
            for h in handtypes[i]} for i in (0,1)
    }
    by_hand = {i:defaultdict(list) for i in (0,1)}
    for a,b,pays in worlds:
        by_hand[0][a].append((a,b,pays))
        by_hand[1][b].append((a,b,pays))

    def score():
        return sum(pay[2*mapping[0][a]+mapping[1][b]]
                   for a,b,pay in worlds)

    initial = score()
    single = initial
    for iteration in range(10):
        changed = False
        for i in (0,1):
            for hand in handtypes[i]:
                if hand[0] == hand[1]:
                    continue
                points = [0,0]
                for a,b,pays in by_hand[i][hand]:
                    other = mapping[1-i][b if i==0 else a]
                    points[0] += pays[other if i==0 else 2*other]
                    points[1] += pays[2+other if i==0 else 2*other+1]
                former = mapping[i][hand]
                candidate = int(points[1] > points[0])
                if points[candidate] > points[former]:
                    mapping[i][hand] = candidate
                    changed = True
            if iteration == 0 and i == 0:
                single = score()
        if not changed:
            break

    final = score()
    if final < single or single < initial:
        raise AssertionError(("joint posterior utility regressed",
                              initial,single,final))
    selected = {
        seats[i]: {h: h[index] for h,index in mapping[i].items()}
        for i in (0,1)
    }
    return seats,selected,(initial,single,final,
                           normalization,enumerated)


@dataclass(frozen=True)
class JointSix:
    base: object = BookSix()

    def __post_init__(self):
        if self.base != BookSix():
            raise ValueError("shared six-player posterior is conditioned on exactly BookSix()")

    def __call__(self,hand,target,history,player,rng):
        old = self.base(hand,target,history,player,rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        if player not in nominated_seats(target):
            return old
        _,plan,_ = public_team_plan(history)
        return plan[player].get(tuple(sorted(hand)),old) if plan else old


def cohort(start,n,audit=30):
    base = BookSix()
    policies = {
        "single":ExactExpectationDecision(base,"target"),
        "independent_two":IndependentSpecialistsSix(base,2,1),
        "joint_two":JointSix(base),
    }
    outcome = {k:bytearray(n) for k in policies}
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        for name, policy in policies.items():
            if i<audit:
                won,trace=play(hands,policy,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                assert (independent_replay(hands,trace)>10)==won
            else:
                won=play(hands,policy,Random(seed+10000000),
                         cards_per_turn=1)
            outcome[name][i]=won
    return outcome


def report(start,out):
    for key in ("independent_two","joint_two"):
        r,l,d,h=paired(out[key],out["single"])
        r2,l2,d2,h2=paired(out[key],out["independent_two"])
        witness=next((start+i for i,(a,b) in enumerate(
            zip(out[key],out["single"])) if not a and b),None)
        print("SIX_JOINT",start,len(out["single"]),key,
              "single",sum(out["single"]),
              "independent_two",sum(out["independent_two"]),
              "candidate",sum(out[key]),
              "vs_single_rescue",r,"vs_single_loss",l,
              "vs_single_diff_pp",round(d,4),
              "vs_single_95half_pp",round(h,4),
              "vs_independent_rescue",r2,
              "vs_independent_loss",l2,
              "vs_independent_diff_pp",round(d2,4),
              "vs_independent_95half_pp",round(h2,4),
              "regression",witness,flush=True)


if __name__=="__main__":
    import sys
    start=int(sys.argv[1]) if len(sys.argv)>1 else 85900000
    size=int(sys.argv[2]) if len(sys.argv)>2 else 80
    if start not in (85900000,86000000,86100000):
        raise ValueError("use reserved cohort starts")
    report(start,cohort(start,size,audit=min(35,size)))
