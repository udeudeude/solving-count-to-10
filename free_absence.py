"""Free public negative-information extraction from champion-like strategies.

A public obsolete-card play proves the player held no designated future
value: otherwise that player's prearranged policy would have prioritized it.
This inference remains sound even with private certified-card exceptions.
Test whether skipping publicly disproven owners improves 4/5/6-player games.

No policy receives any other player's private cards.
Training seeds 44000000..44001499; validation 45000000..45009999;
skeptical replication 46000000..46009999.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal, play
from multiplayer_results import coordinated, NUMBER_OF_PLAYERS
from search_multiplayer_protocols import paired

@dataclass(frozen=True)
class FreeAbsence:
    players: int
    horizon: int
    mode: str = "all"  # none, target, all

    def owner(self, v, target, r, absent):
        start=(v-1+r)%self.players
        if self.mode=="none" or (self.mode=="target" and v!=target):
            return start
        for shift in range(self.players):
            player=(start+shift)%self.players
            if v not in absent[player]:
                return player
        return start

    def public_absences(self, history):
        absent=[set() for _ in range(self.players)]
        for r, (target, choices, after) in enumerate(history):
            # All choices are simultaneous: snapshot assignments first.
            future={v:self.owner(v,target,r,absent) for v in range(target,11)}
            new=[set() for _ in range(self.players)]
            for p,x in choices:
                if x<target:  # A certified card is never obsolete.
                    for v,o in future.items():
                        if o==p:
                            new[p].add(v)
            for p in range(self.players):
                absent[p].update(new[p])
        return absent

    def __call__(self, hand, target, history, player, rng):
        absent=self.public_absences(history)
        public=Counter(v for _,moves,_ in history for _,v in moves)
        values=sorted(set(hand))
        cert=[v for v in values if target<=v<target+self.horizon
              and public[v]+hand.count(v)==3]
        if cert:
            return cert[0]
        r=len(history)
        owned=lambda v: self.owner(v,target,r,absent)==player
        order=([v for v in values if v>=target and owned(v)]
              +[v for v in values if v<target and owned(v)]
              +[v for v in values if v<target and not owned(v)]
              +[v for v in values if v>=target and not owned(v)])
        return order[0]

def audit(hands, policy, hist):
    remaining=[list(h) for h in hands]
    t=1
    for r,(before,choices,after) in enumerate(hist):
        assert before==t
        absences=policy.public_absences(hist[:r])
        for p in range(policy.players):
            assert not(absences[p] & set(remaining[p])), (p,r,absences[p],remaining[p])
        seen=Counter(v for _,v in choices)
        assert len({p for p,_ in choices})==len(choices)
        assert {p for p,_ in choices}=={p for p,h in enumerate(remaining) if h}
        for p,v in choices:
            assert v in remaining[p]
            remaining[p].remove(v)
        while t<=10 and seen[t]==1: t+=1
        assert t==after

def cohort(n,start,count,policies,check=False):
    out={name:bytearray(count) for name in policies}
    for i in range(count):
        seed=start+i
        hands=deal(n,Random(seed))
        for name,policy in policies.items():
            if check and i<100 and isinstance(policy,FreeAbsence):
                won,hist=play(hands,policy,Random(seed+10000000),trace=True)
                audit(hands,policy,hist)
            else:
                won=play(hands,policy,Random(seed+10000000))
            out[name][i]=won
    return out

def report(n,stage,obs):
    print("COUNT",n,stage,"N",len(obs["old"]),flush=True)
    for k,a in sorted(obs.items(),key=lambda kv:-sum(kv[1])):
        res,lost,d,h=paired(a,obs["old"])
        print(f" {k:20s}: {sum(a):5d} ({100*sum(a)/len(a):.3f}%) "
              f"vs old {100*d:+.3f} +/- {100*h:.3f} points "
              f"rescued={res} regressions={lost}",flush=True)

def run():
    for n in (4,5,6):
        horizon=1 if n==4 else 3
        NUMBER_OF_PLAYERS[0]=n
        policies={"old":coordinated(horizon=horizon,certificate_first=True),
                  "none":FreeAbsence(n,horizon,"none"),
                  "target_reallocate":FreeAbsence(n,horizon,"target"),
                  "all_reallocate":FreeAbsence(n,horizon,"all")}
        train=cohort(n,44000000,1500,policies,check=True)
        report(n,"training",train)
        assert train["old"]==train["none"],"nonadaptive control must match champion"
        val=cohort(n,45000000,10000,policies,check=True)
        report(n,"untouched validation",val)
        assert val["old"]==val["none"]
        repeat=cohort(n,46000000,10000,policies,check=True)
        report(n,"skeptical replication",repeat)
        assert repeat["old"]==repeat["none"]
        for name in ("target_reallocate","all_reallocate"):
            first=next((45000000+i for i,(a,b) in enumerate(zip(val[name],val["old"]))
                        if not a and b),None)
            print("COUNTEREXAMPLE",n,name,first,flush=True)
    print("PASS: baseline parity and independently audited absence deductions.",flush=True)

if __name__=="__main__":
    run()
