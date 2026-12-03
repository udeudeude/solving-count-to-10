"""Learned-codebook six-player terminal reservation and survival-value search.

Only round 4 (zero-indexed 3) changes: every active player has two cards,
must play exactly one, and has no communication or access to other hands.
Players privately score the value of SAVING each of their two cards for
the forced final reveal. Scores use only their own cards, the shared
prearranged learned BOOK, and already-public attributable reveals.

Search frozen on stage-one 83000000 (1500 deals) and stage-two 83100000
(4000 deals). Independent holdouts reserved at 83200000 and 83300000,
10,000 paired deals each. Do not inspect holdouts until a configuration is
frozen. Exact-posterior variants condition earlier likelihood on BookSix
(the terminal variant is identical to BookSix in rounds 1-3).
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random
import sys

from evolved_codebook import BOOK, BookSix
from game import deal, play
from final_round_reservation import independent_replay
from exact_expectation import ExactExpectationDecision

TRAIN_1 = (83000000, 1500)
TRAIN_2 = (83100000, 4000)
HOLDOUTS = (83200000, 83300000)
HOLDOUT_N = 10000
FROZEN = (0, 8, 0, 0, 0, 0)  # terminal_017, frozen after 83100000 training

@dataclass(frozen=True)
class BookTerminalSix:
    last_owner: int = 0
    now_owner: int = 0
    singleton: int = 0
    target_bounty: int = 0
    obsolete: int = 0
    gap: int = 0

    def __call__(self, hand, target, history, player, rng):
        original = BookSix()(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return original
        public = Counter(v for _, moves, _ in history for _, v in moves)

        def save_score(v):
            score = self.last_owner * (BOOK[4][v-1] == player)
            score -= self.now_owner * (BOOK[3][v-1] == player)
            if v < target:
                score -= self.obsolete
            else:
                score += self.singleton * (3-public[v] == 1)
                score -= self.target_bounty * (v == target)
                score -= self.gap * (v-target)
            return score

        a, b = hand
        sa, sb = save_score(a), save_score(b)
        if sa == sb:
            return original
        # Keep the higher-valued card for mandatory round five.
        return b if sa > sb else a


def candidates():
    # All configurations are predeal fixed. Randomness is search only,
    # never hidden opponent information or after-deal coordination.
    params = {
        (0,0,0,0,0,0),
        (8,0,0,0,0,0), (16,0,0,0,0,0), (24,0,0,0,0,0),
        (0,8,0,0,0,0), (0,-8,0,0,0,0),
        (8,-8,8,8,8,0), (16,8,-8,8,0,1),
        (0,0,-8,8,8,1), (8,8,0,8,8,0),
    }
    rng = Random(2026120307)
    options = [
        (0,4,8,12,16,24),  # preserve learned final-round assignment
        (-8,-4,0,4,8),      # current-round assignment opportunity
        (-8,-4,0,4,8,12),   # singleton preservation vs early disposal
        (0,4,8,12,16),     # ensure current target is played
        (0,4,8,12),        # purge obsolete cards before forced final
        (0,1,2),           # keep cards closer to current counting frontier
    ]
    while len(params) < 96:
        params.add(tuple(rng.choice(o) for o in options))
    return {"terminal_%03d" % i: BookTerminalSix(*p)
            for i, p in enumerate(sorted(params))}


def paired(new, old):
    assert len(new) == len(old) > 1
    n = len(old)
    rescued = sum(x and not y for x,y in zip(new,old))
    lost = sum(y and not x for x,y in zip(new,old))
    d = (rescued-lost)/n
    var = ((rescued+lost)/n-d*d)*n/(n-1)
    return rescued,lost,100*d,196*sqrt(max(var,0)/n)


def cohort(start, n, policies, audit=0):
    results = {name:bytearray(n) for name in policies}
    for i in range(n):
        hands = deal(6, Random(start+i))
        for name, policy in policies.items():
            if i < audit:
                won, hist = play(hands, policy, trace=True, cards_per_turn=1)
                assert (independent_replay(hands, hist) > 10) == won
                assert all(len(moves) == 6 for _, moves, _ in hist)
            else:
                won = play(hands, policy, cards_per_turn=1)
            results[name][i] = won
    return results


def report(tag, start, result, old="book"):
    print(tag, "start", start, "n", len(result[old]),
          "baseline", sum(result[old]), flush=True)
    for name in sorted(result, key=lambda k:(-sum(result[k]),k)):
        if name == old:
            continue
        rescue, lost, d, h = paired(result[name], result[old])
        print(name, "wins", sum(result[name]),
              "rescue", rescue, "regress", lost,
              "delta_pp", round(d,4), "95_half_pp", round(h,4),
              flush=True)


def train():
    options = candidates()
    old = BookSix()
    first = cohort(TRAIN_1[0], TRAIN_1[1], {"book":old,**options},audit=6)
    first_rank = sorted(options,key=lambda k:(-sum(first[k]),k))
    print("TRAIN_ONE baseline",sum(first["book"]),
          "top_12",[(k,sum(first[k]),options[k]) for k in first_rank[:12]],
          flush=True)
    finalists = first_rank[:12]
    second = cohort(TRAIN_2[0],TRAIN_2[1],
                    {"book":old, **{k:options[k] for k in finalists}},
                    audit=25)
    report("TRAIN_TWO", TRAIN_2[0], second)
    rank = sorted(finalists,key=lambda k:(-sum(second[k]),k))
    print("FROZEN_CANDIDATE",rank[0],options[rank[0]],flush=True)
    print("DO_NOT_OPEN_832_OR_833_HOLDOUTS_UNTIL_FROZEN",flush=True)


def holdout(start):
    if FROZEN is None:
        raise RuntimeError("freeze candidate parameter tuple from training")
    original, candidate = BookSix(), BookTerminalSix(*FROZEN)
    policies = {
        "book": original,
        "terminal": candidate,
        "book_exact": ExactExpectationDecision(original,"target"),
        "terminal_exact": ExactExpectationDecision(candidate,"target"),
    }
    result = cohort(start,HOLDOUT_N,policies,audit=45)
    report("FROZEN_HOLDOUT_SIMPLE",start,result,"book")
    for a,b in (("terminal","book"),("terminal_exact","book_exact"),
                ("terminal_exact","terminal")):
        print("DIRECT_PAIRED",a,b,paired(result[a],result[b]),
              "first_regression",next((start+i for i,(x,y) in
                    enumerate(zip(result[a],result[b])) if y and not x),None),
              flush=True)


if __name__=="__main__":
    if "--train" in sys.argv:
        train()
    elif "--cohort" in sys.argv:
        start = int(sys.argv[sys.argv.index("--cohort")+1])
        if start not in HOLDOUTS:
            raise SystemExit("not a preregistered holdout")
        holdout(start)
    else:
        raise SystemExit("Choose --train or --cohort 83200000/83300000")
