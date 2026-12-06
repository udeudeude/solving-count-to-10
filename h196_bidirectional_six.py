"""H196: SIX bidirectional multistart Bayesian codebooks, a NEW combination.

Preagreed public plan chooses the better of forward and reverse coordinate
orders, each with all five H133 initial tables.  Original physical likelihood
is conditioned on the same H126 opening.  No live opponent hand is consulted.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h194_public_portfolio_six import H194PortfolioSix
from last_copy_shield_standard import paired
from standard_champions import champion_standard, pre_h191_standard


@dataclass(frozen=True)
class H196BidirectionalSix:
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.cap != 10000 or self.passes != 2:
            raise ValueError("H196 frozen original-physical 10000, 2 passes")

    def __call__(self, hand, target, history, seat, rng):
        reference = pre_h191_standard(6)
        if len(history) != 3 or len(hand) != 2:
            return reference(hand, target, history, seat, rng)
        tables, mass, stats = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes, "best",
            "h116", "initial", "portfolio")
        if not tables:
            return reference(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H196 original physical prior missing own pair",
                                  seat, own))
        chosen = tables[seat][own]
        if chosen not in hand:
            raise AssertionError("H196 attempted nonphysical card")
        return chosen


def exact_paired_p(rescues, losses):
    """Two-sided discordant-pair exact binomial test under equal probabilities."""
    n = rescues + losses
    if not n:
        return 1.0
    s = sum(comb(n, k) for k in range(min(rescues, losses) + 1))
    return min(1.0, 2 * (s / 2**n))


def cohort(start, count, audit=8):
    if count < 2 or not 0 <= audit <= count:
        raise ValueError("at least two physically paired games; valid audit")
    policies = {"h126": champion_standard(6),
                "h194": H194PortfolioSix(),
                "h196": H196BidirectionalSix()}
    outcomes = {key: bytearray(count) for key in policies}
    diagnostics = Counter()
    examples = {}
    expected_gain_old = 0.0
    expected_gain_port = 0.0
    for k in range(count):
        seed = start + k
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,)*6
        histories = {}
        for name, policy in policies.items():
            won, history = play(physical, policy, Random(seed+10000000),
                                trace=True, cards_per_turn=1)
            outcomes[name][k] = int(won)
            histories[name] = history
            if k < audit:
                assert (independent_replay(physical, history)>10) == won
                for _, moves, _ in history:
                    assert tuple(p for p,_v in moves) == tuple(range(6))
        for name in ("h194","h196"):
            assert histories[name][:3] == histories["h126"][:3], (seed,name)
            if outcomes[name][k] and not outcomes["h126"][k]:
                examples.setdefault((name, "rescued_h126"), seed)
            if outcomes["h126"][k] and not outcomes[name][k]:
                examples.setdefault((name, "lost_h126"), seed)
        if outcomes["h196"][k] and not outcomes["h194"][k]:
            examples.setdefault(("h196","rescued_h194"),seed)
        if outcomes["h194"][k] and not outcomes["h196"][k]:
            examples.setdefault(("h196","lost_h194"),seed)

        if len(histories["h126"]) > 3:
            public = tuple(histories["h126"][:3])
            old, oldmass, oldscore = exact_public_team_plan_six(
                public,10000,2,"forward","h116","initial","baseline")
            port, portmass, portscore = exact_public_team_plan_six(
                public,10000,2,"forward","h116","initial","portfolio")
            best, bestmass, bestscore = exact_public_team_plan_six(
                public,10000,2,"best","h116","initial","portfolio")
            assert bool(old)==bool(port)==bool(best), seed
            if best:
                assert oldmass==portmass==bestmass>0, seed
                assert bestscore[2]>=portscore[2]>=oldscore[2], seed
                assert bestscore[0]==portscore[0]==oldscore[0], seed
                diagnostics["eligible_prefixes"] += 1
                diagnostics["strict_above_h126"] += (bestscore[2]>oldscore[2])
                diagnostics["strict_above_h194"] += (bestscore[2]>portscore[2])
                expected_gain_old += (bestscore[2]-oldscore[2])/bestmass
                expected_gain_port += (bestscore[2]-portscore[2])/bestmass
                if bestscore[2]>portscore[2]:
                    examples.setdefault(("h196","extra_exact_gain"),seed)
                if k < audit:
                    remaining = [list(h) for h in physical]
                    for _target, moves, _after in public:
                        for seat,value in moves:
                            remaining[seat].remove(value)
                    for seat, hand in enumerate(remaining):
                        own=tuple(sorted(hand))
                        assert own in old[seat] and own in port[seat] and own in best[seat]
                        assert dict(histories["h196"][3][1])[seat]==best[seat][own]
            else:
                assert oldmass==portmass==bestmass==0
                diagnostics["skipped_prefixes"]+=1
        if (k+1)%100==0:
            print("H196_PROGRESS",start,k+1,flush=True)
    print("H196_COMPLETE",start,count,"wins",
          {name:sum(v) for name,v in outcomes.items()},
          "diagnostics",dict(diagnostics),
          "expected_gain_h126_pp",round(100*expected_gain_old/count,8),
          "expected_gain_h194_pp",round(100*expected_gain_port/count,8),
          "witnesses",{str(key):value for key,value in examples.items()},
          flush=True)
    for name in ("h194","h196"):
        r,l,d,h=paired(outcomes[name],outcomes["h126"])
        print("H196_PAIRED",start,name,"vs_h126","rescues",r,
              "regressions",l,"delta_pp",round(d,8),
              "half95_pp",round(h,8),"exact_p",exact_paired_p(r,l),
              flush=True)
    r,l,d,h=paired(outcomes["h196"],outcomes["h194"])
    print("H196_PAIRED",start,"h196 vs_h194","rescues",r,
          "regressions",l,"delta_pp",round(d,8),
          "half95_pp",round(h,8),"exact_p",exact_paired_p(r,l),
          flush=True)
    return outcomes


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--audit",type=int,default=8)
    a=parser.parse_args()
    cohort(a.start,a.count,a.audit)
