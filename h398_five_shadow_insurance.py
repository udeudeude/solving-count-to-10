"""H398: private shadow-execution insurance for FIVE STANDARD.

Every agent remembers only its own fourth-round deviation bit, never other
agents' bits. The fifth-round original H216 table is a LEGAL preagreed
instruction on changed prefixes, but NOT claimed to be a valid posterior
there; absent or incompatible tables fall back to H396's correctly
conditioned original-deal posterior. H396 is frozen and unmodified.
"""
from collections import Counter
from dataclasses import dataclass,field
from math import comb
from random import Random
import argparse,json

from game import deal,play
from final_round_reservation import independent_replay
from h186_count_certificate_standard import CountCertificateCharter
from h216_five_portfolio import H216FivePortfolio
from h396_five_early_window import H396Opening,H396Five,paired,MODE

STARTS=(20403600000,20403610000)
GAMES=300

@dataclass
class H398ShadowFive:
    """Agent-private one-bit perfect recall, keyed ONLY by the acting seat."""
    changed_by_seat: dict = field(default_factory=dict)

    def __call__(self,hand,target,history,seat,rng):
        if not 0<=seat<5:
            raise ValueError("FIVE STANDARD seat required")
        if len(history)<4:
            candidate=H396Opening()(hand,target,history,seat,rng)
            if len(history)==3:
                original=CountCertificateCharter(5,MODE)(
                    hand,target,history,seat,rng)
                self.changed_by_seat[seat]=bool(candidate!=original)
            return candidate
        if len(history)!=4 or len(hand)!=2:
            return min(hand)
        if seat not in self.changed_by_seat:
            raise AssertionError("own fourth-round flag not recorded")
        # Agent reads its OWN earlier action flag, not other players' flags.
        if not self.changed_by_seat[seat]:
            try:
                return H216FivePortfolio()(hand,target,history,seat,rng)
            except (AssertionError,ValueError):
                # H216 likelihood may be incompatible when OTHERS changed.
                # A fixed exception/fallback rule is still a legal policy.
                pass
        return H396Five("bayes")(hand,target,history,seat,rng)


def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("H398 frozen independent development seeds")
    flags={name:bytearray(games) for name in
           ("H216","H396_bayes","H398_shadow")}
    counters=Counter()
    witnesses={}
    for i in range(games):
        seed=start+i
        original=deal(5,Random(seed))
        assert tuple(map(len,original))==(6,)*5
        assert Counter(v for h in original for v in h)==Counter({
            v:3 for v in range(1,11)})
        arms={"H216":H216FivePortfolio(),
              "H396_bayes":H396Five("bayes"),
              "H398_shadow":H398ShadowFive()}
        histories={}
        for name,policy in arms.items():
            won,trace=play(original,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            flags[name][i]=int(won)
            histories[name]=trace
            if i<audit:
                assert (independent_replay(original,trace)>10)==won
            assert len(trace)<=6 and (won or len(trace)==6)
            assert all(tuple(s for s,_v in moves)==(0,1,2,3,4)
                       for _t,moves,_a in trace)
        old,new=histories["H216"],histories["H398_shadow"]
        assert old[:3]==new[:3]
        assert new[:4]==histories["H396_bayes"][:4]
        changed=old[:4]!=new[:4]
        counters["changed_fourth_public"]+=int(changed)
        if changed:
            assert not flags["H216"][i],(
                "changed a provably necessary H216 winning move",seed)
            witnesses.setdefault("changed",seed)
        # The mathematical shadow-invariance certificate is checked on
        # EVERY ORIGINAL physical game, not inferred from aggregate wins.
        assert not(flags["H216"][i] and not flags["H398_shadow"][i]),(
            "H398 NONREGRESSION FAILURE",seed)
        if flags["H398_shadow"][i] and not flags["H216"][i]:
            witnesses.setdefault("shadow_rescue",seed)
        if flags["H396_bayes"][i] and not flags["H216"][i]:
            witnesses.setdefault("bayes_rescue",seed)
        if flags["H396_bayes"][i]!=flags["H398_shadow"][i]:
            witnesses.setdefault("shadow_bayes_disagree",seed)
        if (i+1)%50==0:
            print("H398_PROGRESS",start,i+1,flush=True)
    result=dict(experiment="H398",players=5,games=games,start=start,
         verified_original_30_card_deck=True,
         all_three_arms_independently_physically_replayed=(audit==games),
         wins={name:sum(v) for name,v in flags.items()},
         flags_hex={name:bytes(v).hex() for name,v in flags.items()},
         comparison={name:paired(flags[name],flags["H216"])
                     for name in ("H396_bayes","H398_shadow")},
         shadow_vs_bayes=paired(flags["H398_shadow"],flags["H396_bayes"]),
         mechanisms=dict(counters),first_witnesses=witnesses,
         caveat="Development-only FIVE original games. Shadow nonregression is a theorem under an own-memory model; changed-prefix H216 instruction is not presented as a calibrated Bayesian likelihood. No holdouts consumed.")
    print("H398_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=GAMES)
    parser.add_argument("--audit",type=int,default=GAMES)
    args=parser.parse_args()
    cohort(args.start,args.games,args.audit)
