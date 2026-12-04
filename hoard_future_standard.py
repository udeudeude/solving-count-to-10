"""Prospective STANDARD 4/5/6 short-horizon hoarding versus productive early release.

Cross-disciplinary hypothesis H40b: inventory preservation can beat throughput:
defer OWNED far-future values behind disposable obsolete cards, instead of
transmitting them as early as possible. In an advancing-chain game this could
instead hurt because distant high values sometimes complete a chain.

Training-only cohorts: 103200000..103201199 for n=4,5,6 separately.
Do not promote a candidate from a maximum among many without fresh holdout.

Public-owner, private monopoly-certificate, one-card engine untouched.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import sys

from game import deal, play
from public_inference import PublicInference
from five_exact import five_champion
from evolved_codebook import BookSix
from plurality_rescue import PluralityRescue


@dataclass(frozen=True)
class HoardFuture(PublicInference):
    """Move owned future cards with distance > gap behind obsolete cards."""
    gap: int = 3

    def __post_init__(self):
        if not 0 <= self.gap <= 9:
            raise ValueError("gap must be between 0 and 9")

    def rank(self, player, target, round_no, absent, move_counts):
        claimant=self.owner(target,round_no,absent,move_counts)
        values=list(range(1,11))
        own=lambda v:(v-1+round_no)%self.players==player
        cutoff=target+self.gap
        order=([target] if claimant==player else [])
        order += [v for v in values if target<=v<=cutoff and own(v)]
        order += [v for v in values if v<target and own(v)]
        order += [v for v in values if v<target and not own(v)]
        order += [v for v in values if v>cutoff and own(v)]
        order += [v for v in values if v>=target and not own(v)]
        return list(dict.fromkeys(order))


def paired(a,b):
    n=len(a)
    saved=sum(x and not y for x,y in zip(a,b))
    lost=sum(y and not x for x,y in zip(a,b))
    d=(saved-lost)/n
    from math import sqrt
    variance=((saved+lost)/n-d*d)*n/(n-1)
    return saved,lost,round(d*100,5),round(196*sqrt(variance/n),5)


def training(start=103200000,n=1200):
    for players in (4,5,6):
        horizon=1 if players==4 else 3
        unhoarded=PublicInference(players,"cycle","owner_certificate",horizon)
        established=({4:PluralityRescue,5:five_champion,6:BookSix}[players])()
        policies={"base_inference":unhoarded,"established":established}
        for gap in (0,1,2,4,6,9):
            policies[f"hoard_{gap}"]=HoardFuture(
                players,"cycle","owner_certificate",horizon,gap)
        out={k:bytearray(n) for k in policies}
        regression={}
        for i in range(n):
            seed=start+i
            hands=deal(players,Random(seed))
            for name,policy in policies.items():
                out[name][i]=play(hands,policy,
                    Random(seed+10000000),cards_per_turn=1)
                if (not out[name][i]) and out["base_inference"][i] and name!="base_inference":
                    regression.setdefault(name,seed)
        print("HOARD_TRAINING",players,start,n,
              {k:sum(v) for k,v in out.items()},flush=True)
        for name in policies:
            if name!="base_inference":
                print("HOARD_PAIRED",players,name,
                    paired(out[name],out["base_inference"]),
                    "first_regression",regression.get(name),flush=True)
        # h9 and the original policy should be EXACTLY the same at every
        # pre-terminal observed private/public state, not just same win rate.
        assert out["hoard_9"]==out["base_inference"]
    return None


if __name__=="__main__":
    training(int(sys.argv[1]) if len(sys.argv)>1 else 103200000,
             int(sys.argv[2]) if len(sys.argv)>2 else 1200)
