"""Opening-correct six-player four-responder public Bayesian protocol.

This is a development candidate, not a champion. Each live seat's actual
decision reads only the publicly attributable three-round transcript and its
own remaining pair. All hypothetical pairs used for posterior evaluation are
weighted by physical multiplicity under the SAME precommitted RebalancedSix
opening. No post-deal discussion, hidden-hand access, or revelation occurs.

The original BookSix-conditioned champion remains a separate fixed control.
"""
from collections import Counter
from dataclasses import dataclass, field
from math import sqrt
from random import Random
import sys

from best_fourth_six import BestValueFourthSix, public_best_fourth
from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from game import deal, play
from opening_aware_joint_six import OpeningAwareJointSix, paired
from public_meta_team_six import best_public_nomination
from rebalanced_six import RebalancedSix

# Stable singleton: identity-hashed CandidateBook would defeat the caches if
# freshly constructed on each player's call.
REBALANCED = RebalancedSix()


@dataclass(frozen=True)
class OpeningAwareMetaFourthSix:
    base: object = field(default_factory=lambda: REBALANCED)
    add_fourth: bool = True

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        discarded = Counter(v for _, moves, _ in history for _, v in moves)
        if any(discarded[v] == 3 for v in range(target, 11)):
            return old
        _, team_seats, team, diagnostics = best_public_nomination(
            history, base=self.base)
        pair = tuple(sorted(hand))
        if player in team_seats:
            if pair not in team[player]:
                raise AssertionError("actual private pair absent from public team plan")
            return team[player][pair]
        if self.add_fourth:
            seat, plan, result = public_best_fourth(history, self.base)
            if player == seat:
                if pair not in plan:
                    raise AssertionError("actual fourth player's pair absent from public plan")
                return plan[pair]
        return old


def development(start, n, audit=10):
    policies = {
        "book_champion": BestValueFourthSix(),
        "rebalanced_joint_two": OpeningAwareJointSix(REBALANCED),
        "rebalanced_public_three": OpeningAwareMetaFourthSix(add_fourth=False),
        "rebalanced_public_four": OpeningAwareMetaFourthSix(),
    }
    results = {key: bytearray(n) for key in policies}
    changed = 0
    improvement = []
    for k in range(n):
        seed = start + k
        cards = deal(6, Random(seed))
        opening = None
        for name, policy in policies.items():
            if k < audit:
                won, hist = play(cards, policy, Random(seed+10000000),
                                 trace=True, cards_per_turn=1)
                assert (independent_replay(cards, hist) > 10) == won
                assert all(len({p for p, _ in moves}) == len(moves) == 6
                           for _, moves, _ in hist)
                if name == "rebalanced_joint_two":
                    opening = hist[:3]
                elif name.startswith("rebalanced_public"):
                    assert hist[:3] == opening
            else:
                won = play(cards, policy, Random(seed+10000000), cards_per_turn=1)
            results[name][k] = won
        # Recreate only PUBLIC history for expected-value diagnostics.
        _, hist = play(cards, REBALANCED, trace=True, cards_per_turn=1)
        if len(hist) >= 3 and hist[2][2] <= 10:
            h = hist[:3]
            _, _, _, d3 = best_public_nomination(h, base=REBALANCED)
            _, _, d4 = public_best_fourth(h, REBALANCED)
            if d3[1]:
                assert d3[1] == d4[2] and d4[0] >= d3[0]
                improvement.append((d4[0]-d3[0])/d3[1])
                changed += int(d4[0] > d4[1])
            else:
                improvement.append(0.)
        else:
            improvement.append(0.)
    for name, arr in results.items():
        print("OPENING_META_WINS",start,n,name,sum(arr),flush=True)
    for old in ("book_champion","rebalanced_joint_two","rebalanced_public_three"):
        new = results["rebalanced_public_four"]
        before = results[old]
        r,l,d,h = paired(new,before)
        rescue = next((start+i for i,(x,y) in enumerate(zip(new,before))
                       if x and not y), None)
        regression = next((start+i for i,(x,y) in enumerate(zip(new,before))
                           if y and not x), None)
        print("OPENING_META_PAIRED",start,n,"four_vs",old,
              "rescue",r,"regression",l,"gain_pp",d,"95half_pp",h,
              "rescue_seed",rescue,"regression_seed",regression,flush=True)
    mean=sum(improvement)/n
    var=sum((x-mean)**2 for x in improvement)/(n-1)
    print("OPENING_META_EXACT",start,n,"four_minus_three_pp",
          round(100*mean,6),"95half_pp",
          round(196*sqrt(var/n),6),"strict_public_state_changes",changed,
          flush=True)
    return results


if __name__ == "__main__":
    development(int(sys.argv[1]) if len(sys.argv)>1 else 101700000,
                int(sys.argv[2]) if len(sys.argv)>2 else 35)
