"""Five-player STANDARD: exact fifth-seat Bayesian response to four fixed teammates.

The first four rounds are unchanged. At round five a publicly identifiable
remaining seat chooses between its OWN two cards using a physical-copy-weighted
posterior conditional on the public four-round transcript and the exact
preagreed behavior of the other four seats (JointFive, ThirdFive, FourthFive).
This does not read any actual opponent hand. The sixth round is compulsory.

Conditional noninferiority to FourthFive is a theorem WITHIN the same
opening and frozen teammate plans; it is not dealwise dominance.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb, sqrt
from random import Random
import sys

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from five_exact import five_champion, five_scores
from fourth_five import FourthFive, fourth_seat, public_third_table
from game import deal, play
from joint_five import designated_seats, public_team_plan
from third_five import third_seat
from final_round_reservation import independent_replay


def fifth_seat(target):
    """Last public seat not already used by the pair, third or fourth."""
    first, second = designated_seats(target, "target")
    taken = {first, second, third_seat(target), fourth_seat(target)}
    result = [p for p in range(5) if p not in taken]
    if len(result) != 1:
        raise AssertionError(("overlapping specialist nominations", target))
    return result[0]


@lru_cache(maxsize=512)
def public_fourth_table(history):
    """Public map from ALL globally possible fourth-seat pairs to their action.

    Hypothetical pairs are reconstructed from the public residual multiset.
    Infeasible local pairs, which cannot complete the public physical
    posterior, are omitted. Actual private opponent hands are never used.
    """
    if len(history) != 4:
        raise ValueError("need four publicly attributable complete rounds")
    target = history[-1][2]
    revealed = Counter(v for _, moves, _ in history for _, v in moves)
    if any(revealed[v] == 3 for v in range(target, 11)):
        return {}
    residual = [v for v in range(1, 11)
                for _ in range(3 - revealed[v])]
    base = five_champion()
    p = fourth_seat(target)
    policy = FourthFive()
    mapping = {}
    for pair in candidate_pairs(residual):
        if not prior_play_compatible(base, pair, history, p):
            continue
        try:
            action = policy(pair, target, history, p, Random(0))
        except AssertionError as exc:
            # Some locally compatible pairs cannot form a complete deal.
            # An actual pair necessarily has positive global posterior mass.
            if not any(marker in str(exc) for marker in
                       ("posterior normaliz", "no compatible posterior hands",
                        "no hypothetical hands for",
                        "fourth-seat posterior normaliz")):
                raise
            continue
        if action not in pair:
            raise AssertionError("imagined fourth teammate lacks its card")
        mapping[pair] = action
    return mapping


def fifth_scores(hand, target, history, player, coordinated=True):
    """Return exact (wins if card 0, wins if card 1, compatible mass).

    All numerators count physically distinct original-card assignments;
    the same normalized posterior applies to BOTH actions. The actual
    opponent private cards are not function inputs.
    """
    if (len(history) != 4 or len(hand) != 2
            or hand[0] == hand[1] or player != fifth_seat(target)):
        raise ValueError("requires fifth-seat distinct-pair penultimate turn")
    base = five_champion()
    revealed = Counter(v for _, moves, _ in history for _, v in moves)
    residual = tuple(3 - revealed[v] for v in range(1, 11))
    pool = list(residual)
    for v in hand:
        pool[v-1] -= 1
    if min(pool) < 0 or sum(pool) != 8:
        raise ValueError("invalid private cards or public transcript")
    if coordinated and any(residual[v-1] == 0 for v in range(target, 11)):
        return 0, 0, 1

    pair_seats, team, _ = public_team_plan(history) if coordinated else ((), {}, ())
    third_map = public_third_table(history) if coordinated else {}
    fourth_map = public_fourth_table(history) if coordinated else {}
    possible = candidate_pairs([v for v in range(1,11)
                                for _ in range(pool[v-1])])
    options = []
    for p in range(5):
        if p == player:
            continue
        choices = []
        for pair in possible:
            if not prior_play_compatible(base, pair, history, p):
                continue
            if p in pair_seats:
                action = team[p].get(pair)
            elif coordinated and p == third_seat(target):
                action = third_map.get(pair)
            elif coordinated and p == fourth_seat(target):
                action = fourth_map.get(pair)
            else:
                action = base(pair, target, history, p, Random(0))
            if action is None:
                continue
            if action not in pair:
                raise AssertionError(("imagined illegal teammate play", p, pair))
            choices.append((pair[0]-1, pair[1]-1, action-1))
        if not choices:
            raise AssertionError(("no hypothetical fifth-round hand", p))
        options.append(tuple(choices))

    wins = [0, 0]
    total = 0
    cached = {}
    def success(fourth):
        key = tuple(fourth)
        if key not in cached:
            cached[key] = int(win_from_fourth(target, key, residual))
        return cached[key]

    def visit(i, left, reveals, mass):
        nonlocal total
        if i == len(options):
            if any(left):
                return
            total += mass
            for j, card in enumerate(hand):
                nxt = list(reveals)
                nxt[card-1] += 1
                wins[j] += mass * success(nxt)
            return
        for a,b,action in options[i]:
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            ways = comb(left[a], 2) if a == b else left[a]*left[b]
            nxt = list(left)
            nxt[a] -= 1
            nxt[b] -= 1
            reveals[action] += 1
            visit(i+1,tuple(nxt),reveals,mass*ways)
            reveals[action] -= 1

    visit(0,tuple(pool),[0]*10,1)
    if not 0 < total <= 2520:
        raise AssertionError(("fifth-seat posterior normalization",total))
    return wins[0],wins[1],total


@dataclass(frozen=True)
class FifthFive:
    def __call__(self, hand, target, history, player, rng):
        old = FourthFive()(hand, target, history, player, rng)
        if (len(history) != 4 or len(hand) != 2
                or hand[0] == hand[1] or player != fifth_seat(target)):
            return old
        revealed = Counter(v for _, moves, _ in history for _, v in moves)
        if any(revealed[v] == 3 for v in range(target, 11)):
            return old
        a,b,_ = fifth_scores(hand,target,history,player)
        if hand[0] == old and b > a:
            return hand[1]
        if hand[1] == old and a > b:
            return hand[0]
        return old


def paired(new, old):
    assert len(new)==len(old)>1
    n=len(new)
    saved=sum(bool(a) and not bool(b) for a,b in zip(new,old))
    lost=sum(bool(b) and not bool(a) for a,b in zip(new,old))
    delta=(saved-lost)/n
    var=((saved+lost)/n-delta**2)*n/(n-1)
    return saved,lost,100*delta,196*sqrt(max(0,var)/n)


def development(start, n, audit=8):
    former = FourthFive()
    new = FifthFive()
    a,b=bytearray(n),bytearray(n)
    changes=0
    first={}
    for i in range(n):
        seed=start+i
        hands=deal(5,Random(seed))
        if i<audit:
            old,trace=play(hands,former,trace=True,cards_per_turn=1)
            current,newtrace=play(hands,new,trace=True,cards_per_turn=1)
            assert (independent_replay(hands,trace)>10)==old
            assert (independent_replay(hands,newtrace)>10)==current
            assert all(len(moves)==5 for _,moves,_ in newtrace)
            assert trace[:4]==newtrace[:4]
        else:
            old=play(hands,former,cards_per_turn=1)
            current=play(hands,new,cards_per_turn=1)
        a[i],b[i]=old,current
        if current!=old:
            first.setdefault("rescue" if current else "regression",seed)
    print("FIFTH_FIVE",start,n,"previous",sum(a),"new",sum(b),
          "paired",paired(b,a),"first_witnesses",first,flush=True)
    return a,b


if __name__=="__main__":
    development(int(sys.argv[1]) if len(sys.argv)>1 else 102100000,
                int(sys.argv[2]) if len(sys.argv)>2 else 50)
