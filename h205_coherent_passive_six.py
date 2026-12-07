"""H205: coherent SIX complete-game response to public collateral signaling.

All terminal common tables are constructed from the INITIAL 30-card physical
prior conditioned on the ENTIRE preagreed H203/H204 first-three-round policy,
not on H196's incompatible history likelihood. No live opponent cards enter.
Experimental results are developmental; winning counts alone do not promote.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random
import argparse

from game import deal, play
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only
from h202_zero_claim_rescue_standard import paired_p
from h203_passive_collateral_standard import H203PassiveCollateral, predeal_model
from h204_public_order_standard import simple_model
from standard_champions import champion_standard


SEEDS = (1205600000, 1206600000)
COUNT = 320
AUDIT = 8
MODES = ("trained", "highest")
REFERENCE_IDS = {"trained":"h205_passive_trained", "highest":"h205_passive_highest"}


@lru_cache(maxsize=2)
def opening(mode):
    if mode == "trained":
        return H203PassiveCollateral(6, predeal_model(6))
    if mode == "highest":
        return H203PassiveCollateral(6, simple_model(6, "highest"))
    raise ValueError("only preregistered SIX H205 modes")


@dataclass(frozen=True)
class H205CoherentPassiveSix:
    mode: str = "trained"
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.mode not in MODES or self.cap != 10000 or self.passes != 2:
            raise ValueError("frozen H205 public classifier and terminal parameters")

    def __call__(self, hand, target, history, seat, rng):
        ref = opening(self.mode)
        ordinary = ref(hand, target, history, seat, rng)
        if len(history) != 3 or len(hand) != 2:
            return ordinary
        tables, mass, stats = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes, "best",
            REFERENCE_IDS[self.mode], "initial", "portfolio")
        if not tables:
            return ordinary
        pair = tuple(sorted(hand))
        if pair not in tables[seat]:
            raise AssertionError(("true pair excluded by H205 changed-policy posterior",
                                  self.mode, seat, pair))
        choice = tables[seat][pair]
        if choice not in hand:
            raise AssertionError("H205 private choice is not physical")
        return choice


def cohort(start, count=COUNT, audit=AUDIT):
    if start not in SEEDS or count < 2 or not 0 <= audit <= count:
        raise ValueError("frozen distinct seed starts, valid n and audits")
    arms = {
        "champion": champion_standard(6),
        "trained_naive": opening("trained"),
        "trained_coherent": H205CoherentPassiveSix("trained"),
        "highest_coherent": H205CoherentPassiveSix("highest"),
    }
    outcomes = {name:bytearray(count) for name in arms}
    stats = Counter()
    examples = {}
    for k in range(count):
        seed = start + k
        physical = deal(6,Random(seed))
        assert tuple(map(len, physical)) == (5,)*6
        histories = {}
        for name,policy in arms.items():
            won,history = play(physical,policy,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
            outcomes[name][k] = int(won)
            histories[name] = history
            if k < audit:
                assert (independent_replay(physical,history)>10)==won
                assert all(tuple(s for s,_v in moves)==tuple(range(6))
                           for _before,moves,_after in history)
        assert histories["trained_naive"][:3]==histories["trained_coherent"][:3]
        if histories["trained_naive"][:3]!=histories["champion"][:3]:
            stats["trained_opening_changed"] += 1
        if histories["highest_coherent"][:3]!=histories["trained_coherent"][:3]:
            stats["highest_opening_changed"] += 1
        if k < audit:
            for mode in MODES:
                label = mode+"_coherent"
                reference = opening(mode)
                target,public,residual=opening_only(physical,6,reference)
                assert public == histories[label][:len(public)]
                feasible=omniscient_two_rounds(target,residual)
                assert not outcomes[label][k] or feasible
                if len(public)==3 and target<=10:
                    for seat,pair in enumerate(residual):
                        assert prior_play_compatible(reference,tuple(sorted(pair)),
                                                     public,seat)
        for label in ("trained_naive","trained_coherent","highest_coherent"):
            if outcomes[label][k] and not outcomes["champion"][k]:
                examples.setdefault(label+"_rescue",seed)
            if outcomes["champion"][k] and not outcomes[label][k]:
                examples.setdefault(label+"_regression",seed)
        for mode in MODES:
            label=mode+"_coherent"
            if len(histories[label])>3:
                public=tuple(histories[label][:3])
                tables,mass,info=exact_public_team_plan_six(
                    public,10000,2,"best",REFERENCE_IDS[mode],
                    "initial","portfolio")
                if tables:
                    stats[(mode,"planned")] += 1
                    stats[(mode,"strict_objective_improvement")] += int(
                        info[2]>info[1])
                    assert 0 < mass and info[2]>=info[1]
                else:
                    stats[(mode,"skipped")] += 1
        if (k+1)%80==0:
            print("H205_PROGRESS",start,k+1,flush=True)
    print("H205_COMPLETE",start,count,"wins",
          {name:sum(bits) for name,bits in outcomes.items()},
          "diagnostics",{str(k):v for k,v in stats.items()},
          "witnesses",examples,flush=True)
    for label in ("trained_naive","trained_coherent","highest_coherent"):
        for ctrl in ("champion","trained_naive"):
            if label == ctrl:
                continue
            r = sum(x and not y for x,y in zip(outcomes[label],outcomes[ctrl]))
            l = sum(y and not x for x,y in zip(outcomes[label],outcomes[ctrl]))
            print("H205_PAIRED",start,count,label,"vs",ctrl,
                  "rescues",r,"regressions",l,
                  "delta_pp",100*(r-l)/count,
                  "exact_p",paired_p(r,l),flush=True)
    return outcomes


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int,choices=SEEDS)
    ap.add_argument("--count",type=int,default=COUNT)
    ap.add_argument("--audit",type=int,default=AUDIT)
    a=ap.parse_args()
    cohort(a.start,a.count,a.audit)
