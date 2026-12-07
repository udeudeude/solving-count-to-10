"""H230 true original-game SIX complete-win experiment after H229 resource screen.

Unlike misconditioned H196 re-use, every counterfactual pair in the public
team optimizer must be compatible with the entire *changed* H229 opening.
No live action can consult actual other players' residual hands.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h196_bidirectional_six import H196BidirectionalSix, exact_paired_p
from h229_private_monopoly_opening import H229Opening
from standard_champions import pre_h126_six

MODES = ("monopoly_obsolete", "two_copy_obsolete")
REFERENCE = {
    "monopoly_obsolete": "h230_mono_six",
    "two_copy_obsolete": "h230_two_six",
}
SEEDS = (1611600000, 1612600000)
COUNT = 600


@dataclass(frozen=True)
class H230CoherentSix:
    mode: str
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.mode not in MODES or self.cap != 10000 or self.passes != 2:
            raise ValueError("only preregistered H230 SIX rule and exact posterior")

    def __call__(self, hand, target, history, seat, rng):
        if len(history) < 3:
            return H229Opening(6, self.mode)(hand,target,history,seat,rng)
        if len(history) != 3 or len(hand) != 2:
            return pre_h126_six()(hand,target,history,seat,rng)
        tables, mass, stats = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes,
            "best", REFERENCE[self.mode], "initial", "portfolio")
        if not tables:
            # Neither a capped belief nor rank extinction licenses
            # reverting to H196's incompatible old-opening posterior.
            return pre_h126_six()(hand,target,history,seat,rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H230 missing actual private pair",
                                  self.mode, seat, own))
        action = tables[seat][own]
        if action not in hand:
            raise AssertionError("H230 selected unowned card")
        return action


def cohort(start,count=COUNT,audit=6):
    if start not in SEEDS or not 2 <= count <= COUNT or not 0 <= audit <= count:
        raise ValueError("H230 only registered SIX genuine original deals")
    arms = {"H196": H196BidirectionalSix()}
    arms.update({mode: H230CoherentSix(mode) for mode in MODES})
    victories = {name: bytearray(count) for name in arms}
    stats = Counter()
    witnesses = {}
    for i in range(count):
        seed = start+i
        physical = deal(6, Random(seed))
        assert tuple(map(len,physical)) == (5,)*6
        histories={}
        for name, policy in arms.items():
            won, trace = play(physical,policy,Random(seed+10000000),
                              cards_per_turn=1,trace=True)
            victories[name][i]=int(won)
            histories[name]=trace
            assert (independent_replay(physical,trace)>10) == won
            for _before,moves,_after in trace:
                assert tuple(s for s,_v in moves) == tuple(range(6))
        for mode in MODES:
            if histories[mode][:3] != histories["H196"][:3]:
                stats[(mode,"changed_opening")] += 1
            if histories[mode] != histories["H196"]:
                stats[(mode,"changed_full_trace")] += 1
            if victories[mode][i] and not victories["H196"][i]:
                witnesses.setdefault((mode,"actual_rescue"),seed)
            if victories["H196"][i] and not victories[mode][i]:
                witnesses.setdefault((mode,"actual_regression"),seed)
            public=tuple(histories[mode][:3])
            if len(histories[mode]) <= 3:
                # Already reached 11 on or before the third simultaneous
                # round; no posterior or terminal decision was required.
                stats[(mode,"opening_win")] += 1
                continue
            used=Counter(v for _t,moves,_after in public for _seat,v in moves)
            needed=range(public[-1][2],11)
            if any(used[v]==3 for v in needed):
                stats[(mode,"extinct")] += 1
            tables,mass,score=exact_public_team_plan_six(
                public,10000,2,"best",REFERENCE[mode],"initial","portfolio")
            if not tables:
                stats[(mode,"capped_or_extinct")] += 1
                if not any(used[v]==3 for v in needed):
                    stats[(mode,"capped_not_extinct")] += 1
                continue
            assert mass>0 and score[2]>=score[1] and score[0]<=10000
            stats[(mode,"eligible")] += 1
            stats[(mode,"strict_exact_improvement")] += int(score[2]>score[1])
            if i<audit:
                remain=[list(h) for h in physical]
                for _before,moves,_after in public:
                    for s,v in moves:remain[s].remove(v)
                opening=H229Opening(6,mode)
                for seat in range(6):
                    own=tuple(sorted(remain[seat]))
                    assert prior_play_compatible(opening,own,public,seat), (
                        "true changed opening not in posterior",mode,seed,seat,own)
                    assert own in tables[seat]
                    assert dict(histories[mode][3][1])[seat]==tables[seat][own]
        if (i+1)%100 == 0:
            print("H230_PROGRESS",start,i+1,
                  {name:sum(v) for name,v in victories.items()},flush=True)
    print("H230_COMPLETE",start,count,
          "actual_wins",{name:sum(v) for name,v in victories.items()},
          "stats",{str(k):v for k,v in stats.items()},
          "witnesses",{str(k):v for k,v in witnesses.items()},
          flush=True)
    for mode in MODES:
        rescues=sum(int(new and not old) for old,new in zip(
            victories["H196"],victories[mode]))
        regressions=sum(int(old and not new) for old,new in zip(
            victories["H196"],victories[mode]))
        print("H230_PAIRED",start,mode,
              "rescues",rescues,"regressions",regressions,
              "delta_pp",100*(rescues-regressions)/count,
              "exact_p",exact_paired_p(rescues,regressions),flush=True)
    return victories


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=SEEDS)
    p.add_argument("count",nargs="?",type=int,default=COUNT)
    a=p.parse_args()
    cohort(a.start,a.count)
