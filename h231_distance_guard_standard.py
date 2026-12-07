"""H231: preregistered distance-gated resource protection for STANDARD.

Distinguish future cards that can participate in the current simultaneous
count chain from remote scarce cards. Original-physical deal and attributable
history only; hidden opponents' hands never enter live policy decisions.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h196_bidirectional_six import H196BidirectionalSix, exact_paired_p
from h219_last_copy_guard import SIZES
from standard_champions import champion_standard, pre_h126_six

DISTANCES = (2, 3, 4)
REFERENCES = {2: "h231_distance2", 3: "h231_distance3",
              4: "h231_distance4"}
SCREEN_STARTS = {
    4: (1621400000, 1622400000),
    5: (1621500000, 1622500000),
    6: (1621600000, 1622600000),
}
SIX_STARTS = (1631600000, 1632600000)
SCREEN_N = 500
SIX_N = 400


def select_distance_guard(hand, target, history, intended, distance):
    """Only reserve scarce future ranks at least distance steps ahead.

    Note: this does NOT prove that reservation improves actual wins.
    """
    if (distance not in DISTANCES or not hand or intended not in hand or
            not 1 <= target <= 10):
        raise ValueError("unregistered distance or illegal current card")
    if intended < target + distance:
        return intended
    spent = Counter(v for _before, moves, _after in history
                    for _seat, v in moves)
    own = Counter(hand)
    if spent[intended] + own[intended] > 3:
        raise ValueError("inconsistent original 3-copy physical deck")
    scarce = spent[intended] >= 1 or own[intended] == 3 - spent[intended]
    if not scarce:
        return intended
    obsolete = sorted(set(v for v in hand if v < target))
    if not obsolete:
        return intended
    return max(obsolete, key=lambda v: (own[v], spent[v], v))


@dataclass(frozen=True)
class H231Opening:
    players: int
    distance: int

    def __post_init__(self):
        if self.players not in SIZES or self.distance not in DISTANCES:
            raise ValueError("only original 4/5/6 and registered distances")

    def __call__(self, hand, target, history, seat, rng):
        if len(history) >= CUT[self.players]:
            return min(hand)  # Never recycle a mismatched frozen posterior.
        intended = champion_standard(self.players)(
            hand, target, history, seat, rng)
        return select_distance_guard(hand, target, history,
                                     intended, self.distance)


@dataclass(frozen=True)
class H231CoherentSix:
    distance: int
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.distance not in DISTANCES or self.cap != 10000 or self.passes != 2:
            raise ValueError("H231 frozen SIX prior and computational budget")

    def __call__(self, hand, target, history, seat, rng):
        if len(history) < 3:
            return H231Opening(6, self.distance)(hand, target, history, seat, rng)
        if len(history) != 3 or len(hand) != 2:
            return pre_h126_six()(hand, target, history, seat, rng)
        tables, mass, stats = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes, "best",
            REFERENCES[self.distance], "initial", "portfolio")
        if not tables:
            return pre_h126_six()(hand, target, history, seat, rng)
        pair = tuple(sorted(hand))
        if pair not in tables[seat]:
            raise AssertionError(("H231 changed opening excluded own pair",
                                  self.distance, seat, pair))
        card = tables[seat][pair]
        if card not in hand:
            raise AssertionError("H231 selected card absent from own hand")
        return card


def screen_cohort(players, start, count=SCREEN_N, audit=3):
    if (players not in SCREEN_STARTS or start not in SCREEN_STARTS[players]
            or not 2 <= count <= SCREEN_N or not 0 <= audit <= count):
        raise ValueError("only registered count-specific physical ceiling cohort")
    arms = {"champion": champion_standard(players)}
    arms.update({str(d): H231Opening(players,d) for d in DISTANCES})
    outcomes = {k: bytearray(count) for k in arms}
    stats = Counter()
    witness = {}
    for k in range(count):
        seed = start + k
        actual = deal(players,Random(seed))
        assert tuple(map(len,actual)) == SIZES[players]
        traces = {}
        for name, rule in arms.items():
            target,public,left = opening_only(actual,players,rule)
            possible = bool(omniscient_two_rounds(target,left))
            assert not fatal_public_rank(target,public) or not possible
            outcomes[name][k] = int(possible)
            traces[name] = public
            stats[(name,"extinct")] += int(fatal_public_rank(target,public))
            stats[(name,"early_win")] += int(target > 10)
            for rnd,(_t,moves,_a) in enumerate(public):
                assert tuple(seat for seat,_v in moves) == tuple(
                    seat for seat, hand in enumerate(actual) if rnd<len(hand))
            if k<audit:
                won,full = play(actual,rule,Random(seed+10000000),
                                trace=True,cards_per_turn=1)
                assert (independent_replay(actual,full)>10) == won
                assert full[:len(public)] == public
        for d in DISTANCES:
            name=str(d)
            if traces[name] != traces["champion"]:
                stats[(name,"changed_opening")] += 1
            if outcomes[name][k] and not outcomes["champion"][k]:
                witness.setdefault((name,"rescue"),seed)
            if outcomes["champion"][k] and not outcomes[name][k]:
                witness.setdefault((name,"regression"),seed)
    print("H231_SCREEN",players,start,count,
          "physical_ceiling",{name:sum(v) for name,v in outcomes.items()},
          "stats",{str(k):v for k,v in stats.items()},
          "witnesses",{str(k):v for k,v in witness.items()},flush=True)
    for d in DISTANCES:
        a,b=outcomes[str(d)],outcomes["champion"]
        r=sum(int(x and not y) for x,y in zip(a,b))
        l=sum(int(y and not x) for x,y in zip(a,b))
        print("H231_SCREEN_PAIR",players,start,d,
              "rescue",r,"regression",l,
              "delta_pp",100*(r-l)/count,"exact_p",exact_paired_p(r,l),
              flush=True)
    return outcomes


def six_cohort(start,count=SIX_N,audit=4):
    if start not in SIX_STARTS or not 2 <= count <= SIX_N or not 0<=audit<=count:
        raise ValueError("only independently preregistered original SIX cohorts")
    arms={"H196":H196BidirectionalSix()}
    arms.update({str(d):H231CoherentSix(d) for d in DISTANCES})
    wins={name:bytearray(count) for name in arms}
    stats=Counter()
    witness={}
    for k in range(count):
        seed=start+k
        physical=deal(6,Random(seed))
        assert tuple(map(len,physical)) == (5,)*6
        traces={}
        for name,policy in arms.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            wins[name][k]=int(won)
            traces[name]=trace
            assert (independent_replay(physical,trace)>10)==won
            for rnd,(_before,moves,_after) in enumerate(trace):
                assert tuple(seat for seat,_v in moves)==tuple(range(6))
        for d in DISTANCES:
            name=str(d)
            public=tuple(traces[name][:3])
            stats[(name,"changed_opening")]+=int(public!=tuple(traces["H196"][:3]))
            if wins[name][k] and not wins["H196"][k]:
                witness.setdefault((name,"rescue"),seed)
            if wins["H196"][k] and not wins[name][k]:
                witness.setdefault((name,"regression"),seed)
            if len(traces[name])<=3:
                stats[(name,"early_win")]+=1
                continue
            spent=Counter(v for _t,moves,_a in public for _seat,v in moves)
            extinct=any(spent[v]==3 for v in range(public[-1][2],11))
            stats[(name,"extinct")]+=int(extinct)
            tables,mass,score=exact_public_team_plan_six(
                public,10000,2,"best",REFERENCES[d],"initial","portfolio")
            if not tables:
                stats[(name,"cap_nonextinct")]+=int(not extinct)
            else:
                stats[(name,"eligible")]+=1
                assert mass>0 and score[2]>=score[1] and score[0]<=10000
                if k<audit:
                    remaining=[list(h) for h in physical]
                    for _before,moves,_after in public:
                        for seat,v in moves:remaining[seat].remove(v)
                    for seat in range(6):
                        pair=tuple(sorted(remaining[seat]))
                        assert prior_play_compatible(
                            H231Opening(6,d),pair,public,seat)
                        assert pair in tables[seat]
                        assert dict(traces[name][3][1])[seat]==tables[seat][pair]
        if (k+1)%100==0:
            print("H231_SIX_PROGRESS",start,k+1,
                  {name:sum(v) for name,v in wins.items()},flush=True)
    print("H231_SIX_COMPLETE",start,count,"actual_wins",
          {name:sum(v) for name,v in wins.items()},
          "stats",{str(k):v for k,v in stats.items()},
          "witnesses",{str(k):v for k,v in witness.items()},flush=True)
    for d in DISTANCES:
        candidate,reference=wins[str(d)],wins["H196"]
        r=sum(int(a and not b) for a,b in zip(candidate,reference))
        l=sum(int(b and not a) for a,b in zip(candidate,reference))
        print("H231_SIX_PAIRED",start,d,
              "rescues",r,"regressions",l,
              "delta_pp",100*(r-l)/count,
              "exact_p",exact_paired_p(r,l),flush=True)
    return wins


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("task",choices=("screen","six"))
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--players",type=int,choices=(4,5,6))
    args=parser.parse_args()
    if args.task=="screen":
        if args.players is None:parser.error("screen requires --players")
        screen_cohort(args.players,args.start,args.count)
    else:
        if args.players is not None:parser.error("six uses six players only")
        six_cohort(args.start,args.count)
