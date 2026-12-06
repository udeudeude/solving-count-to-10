"""H180: test private-hand hash as a public predeal anti-crowding coin.

Exact H179 Bernoulli target-1 theory motivates this UNORTHODOX empirical
physical-feasibility test. Each seat hashes ONLY its own original hand and a
public preannounced salt; no shared hidden-hand oracle or postdeal discussion.
The changed opening is NOT passed to an incompatible old Bayesian endgame.
"""
import argparse
from collections import Counter
from hashlib import sha256
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h179_rank_one_topology_standard import exact_stochastic_claim
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

MODES=("optimal_spare","optimal_high","third_spare",
       "all_claim","seat_zero")
PUBLIC_SALT="H180-first-predeal-frozen-v1"


class HashClaimOpening:
    def __init__(self, players, mode):
        if players not in CUT or mode not in MODES:
            raise ValueError("FOUR/FIVE/SIX STANDARD and registered mode only")
        self.players=players
        self.mode=mode
        self.original=champion_standard(players)
        self.p=exact_stochastic_claim(players)["optimal_local_claim_probability"]

    def wants_one(self, hand, seat):
        if self.mode=="all_claim":
            return True
        if self.mode=="seat_zero":
            return seat==0
        key=(PUBLIC_SALT+"|"+str(self.players)+"|"+str(seat)+"|"+
             ",".join(map(str,sorted(hand)))).encode("ascii")
        u=int.from_bytes(sha256(key).digest()[:8],"big")/(2**64)
        return u<(1/3 if self.mode=="third_spare" else self.p)

    def __call__(self,hand,target,history,seat,rng):
        if len(history)>=CUT[self.players]:
            return min(hand)  # never reuse old Bayes on a changed history
        normal=self.original(hand,target,history,seat,rng)
        if history or target!=1 or 1 not in hand:
            return normal
        if self.wants_one(hand,seat):
            return 1
        remaining=sorted(set(hand)-{1})
        assert remaining  # hand >=5; only three rank-1 physical cards exist
        if self.mode=="optimal_high":
            return remaining[-1]
        counts=Counter(hand)
        duplicate=[v for v in remaining if counts[v]>=2]
        return duplicate[0] if duplicate else remaining[-1]


def cohort(players,start,n,audit=4):
    if players not in CUT or n<2 or not 0<=audit<=n:
        raise ValueError("original 4/5/6 one-card STANDARD only")
    policies={"champion":champion_standard(players)}
    policies.update({name:HashClaimOpening(players,name) for name in MODES})
    outcomes={key:bytearray(n) for key in policies}
    first={key:0 for key in policies}
    modified=Counter()
    witness={}
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        assert tuple(len(h) for h in hands)==(
            (8,8,7,7) if players==4 else (30//players,)*players)
        states={}
        for name,opener in policies.items():
            state=opening_only(hands,players,opener)
            states[name]=state
            possible=omniscient_two_rounds(state[0],state[2])
            outcomes[name][i]=int(possible)
            assert not fatal_public_rank(state[0],state[1]) or not possible
            first[name]+=int(bool(state[1]) and
                             sum(value==1 for _,value in state[1][0][1])==1)
            if i<audit:
                # No illegal opponent-private leak; independently replay ALL
                # source game actions even though terminal uses MIN as a safe
                # common reference for changed openings, not old H126 Bayes.
                live=opener if name!="champion" else HashClaimOpening(players,"optimal_spare")
                won,trace=play(hands,live,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                if name!="champion":
                    assert trace[:len(state[1])]==state[1]
                assert (independent_replay(hands,trace)>10)==won
                assert not won or omniscient_two_rounds(
                    opening_only(hands,players,live)[0],
                    opening_only(hands,players,live)[2])
                assert all(tuple(seat for seat,_ in moves)==tuple(
                    p for p,h in enumerate(hands) if len(h)>j)
                    for j,(_before,moves,_after) in enumerate(trace))
        for name in MODES:
            if states[name][1] and states["champion"][1] and (
                states[name][1][0][1]!=states["champion"][1][0][1]):
                modified[name]+=1
                witness.setdefault(name+"_changed",seed)
            if outcomes[name][i] and not outcomes["champion"][i]:
                witness.setdefault(name+"_rescue",seed)
            if outcomes["champion"][i] and not outcomes[name][i]:
                witness.setdefault(name+"_regression",seed)
        if (i+1)%250==0:
            print("H180_PROGRESS",players,start,i+1,flush=True)
    totals={name:sum(outcomes[name]) for name in policies}
    print("H180_COMPLETE",players,start,n,"feasible",totals,
          "first_rank1_singleton",first,
          "first_changed",dict(modified),"witnesses",witness,flush=True)
    for name in MODES:
        r,l,d,h=paired(outcomes[name],outcomes["champion"])
        print("H180_PAIRED",players,start,name,"rescues",r,
              "regressions",l,"delta_pp",round(d,6),
              "half95_pp",round(h,6),flush=True)
    return outcomes


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=4)
    args=p.parse_args()
    cohort(args.players,args.start,args.count,args.audit)
