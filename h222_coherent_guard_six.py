"""H222: SIX ORIGINAL-deal coherent physical-posterior last-copy protection.

SIX H196's rank-world likelihood is only correct under the H126 opening.
Here the first 3 rounds truly use an H219 public-history sole-copy guard;
the 4th-round shared deterministic posterior is reconstructed by replaying
that *changed* complete opening. At all times live decisions see only own
cards, target, public attributed moves, player identifier and public random.
No physical oracle influences a live decision.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h196_bidirectional_six import H196BidirectionalSix
from h219_last_copy_guard import LastCopyGuard
from h202_zero_claim_rescue_standard import paired_p
from standard_champions import pre_h126_six

MODES = ("obsolete_only", "resource_reroute")
REFERENCE = {"obsolete_only": "h222_guard_obsolete",
             "resource_reroute": "h222_guard_reroute"}
SEEDS = (1512600000, 1513600000)
DEVELOPMENT_COUNT = 250


@dataclass(frozen=True)
class H222GuardedSix:
    mode: str = "obsolete_only"
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.mode not in MODES or self.cap != 10000 or self.passes != 2:
            raise ValueError("H222 frozen six-player modes/cap/passes only")

    def __call__(self, hand, target, history, player, rng):
        if len(history) < 3:
            return LastCopyGuard(6, self.mode)(
                hand, target, history, player, rng)
        # If public complexity exceeds the precommitted cap, use the
        # posterior-free H126 fallback. NEVER use H196's incompatible
        # original-opening posterior for changed-opening histories.
        if len(history) != 3 or len(hand) != 2:
            return pre_h126_six()(hand, target, history, player, rng)
        tables, _mass, _score = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes,
            "best", REFERENCE[self.mode], "initial", "portfolio")
        if not tables:
            return pre_h126_six()(hand, target, history, player, rng)
        own = tuple(sorted(hand))
        if own not in tables[player]:
            raise AssertionError(("changed-original-deal model rejects actual own pair",
                                  self.mode, player, own))
        decision = tables[player][own]
        if decision not in hand:
            raise AssertionError("H222 chose card absent from own hand")
        return decision


def cohort(start, count=DEVELOPMENT_COUNT, audit=10):
    if start not in SEEDS or not 2 <= count <= DEVELOPMENT_COUNT:
        raise ValueError("H222 only registered SIX development seeds")
    if not 0 <= audit <= count:
        raise ValueError("audit out of bounds")
    policies = {"H196": H196BidirectionalSix()}
    policies.update({mode: H222GuardedSix(mode) for mode in MODES})
    outcomes = {name: bytearray(count) for name in policies}
    seen = Counter()
    examples = {}
    for i in range(count):
        seed = start + i
        hands = deal(6, Random(seed))
        assert tuple(map(len, hands)) == (5,) * 6
        traces = {}
        for name, policy in policies.items():
            won, hist = play(hands, policy, Random(seed+10000000),
                             trace=True, cards_per_turn=1)
            outcomes[name][i] = int(won)
            traces[name] = hist
            if (independent_replay(hands, hist) > 10) != won:
                raise AssertionError(("independent physical replay disagrees",seed,name))
            for _before, moves, _after in hist:
                if tuple(p for p, _value in moves) != tuple(range(6)):
                    raise AssertionError(("non-attributable one-card SIX move",seed,name))
        for mode in MODES:
            if traces[mode][:3] != traces["H196"][:3]:
                seen[(mode, "changed_prefix")] += 1
            if outcomes[mode][i] and not outcomes["H196"][i]:
                examples.setdefault((mode, "rescue"), seed)
            if outcomes["H196"][i] and not outcomes[mode][i]:
                examples.setdefault((mode, "regress"), seed)
            if len(traces[mode]) > 3:
                public = tuple(traces[mode][:3])
                tables,mass,stats = exact_public_team_plan_six(
                    public,10000,2,"best",REFERENCE[mode],"initial","portfolio")
                seen[(mode, "eligible")] += int(bool(tables))
                seen[(mode, "cap_or_extinct")] += int(not tables)
                if tables:
                    if not mass > 0 or not stats[2] >= stats[1]:
                        raise AssertionError("posterior improvement or mass invalid")
                    seen[(mode,"strict_expected_gain")] += int(stats[2]>stats[1])
                    if i < audit:
                        residual = [list(h) for h in hands]
                        for _before,moves,_after in public:
                            for seat,value in moves:
                                residual[seat].remove(value)
                        from exact_belief import prior_play_compatible
                        # Check the actual private pair, independently of
                        # the optimizer's returned table membership.
                        guard = LastCopyGuard(6,mode)
                        for seat in range(6):
                            own = tuple(sorted(residual[seat]))
                            assert prior_play_compatible(guard,own,public,seat)
                            assert own in tables[seat],(seed,mode,seat,own)
                            assert dict(traces[mode][3][1])[seat] == tables[seat][own]
        if (i+1)%50 == 0:
            print("H222_PROGRESS",start,i+1,
                  {k:sum(x) for k,x in outcomes.items()},flush=True)
    print("H222_COMPLETE",start,count,"actual_wins",
          {k:sum(x) for k,x in outcomes.items()},"stats",
          {str(k):v for k,v in seen.items()},
          "witnesses",{str(k):v for k,v in examples.items()},flush=True)
    for mode in MODES:
        rescues=sum(int(a and not b) for a,b in zip(outcomes[mode],outcomes["H196"]))
        regress=sum(int(b and not a) for a,b in zip(outcomes[mode],outcomes["H196"]))
        half=196*((rescues+regress-((rescues-regress)**2/count))**0.5)/count
        print("H222_PAIRED",start,mode,"rescues",rescues,"regressions",regress,
              "delta_pp",100*(rescues-regress)/count,
              "approx_95_half_pp",round(half,5),
              "exploratory_exact_p",paired_p(rescues,regress),flush=True)
    return outcomes


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int,choices=SEEDS)
    parser.add_argument("count",nargs="?",type=int,default=DEVELOPMENT_COUNT)
    parser.add_argument("--audit",type=int,default=10)
    a=parser.parse_args()
    cohort(a.start,a.count,a.audit)
