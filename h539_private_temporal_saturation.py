"""H539 private multi-rank temporal saturation theorem and live safe intervention.

When one player privately holds every surviving copy of q distinct still-needed
ranks with q legal rounds left, they MUST play one such rank every round to win.
Replacing the champion's outside-S action cannot lose a champion victory.
STANDARD FOUR is seven complete rows, FIVE six, SIX five; never an eighth FOUR.
"""
import argparse
import json
from collections import Counter
from random import Random
from game import deal,play
from standard_champions import champion_standard
from h537_cascade_window import independent_replay,exact_p,sizes

STARTS={4:(20411940000,20411941000),
        5:(20411950000,20411951000),
        6:(20411960000,20411961000)}

def private_saturation(hand,target,history,seat,n):
    """Returns certified monopoly ranks S and remaining legal simultaneous rows."""
    if n not in STARTS or not 0<=seat<n or not 1<=target<=10:
        raise ValueError("invalid STANDARD private certificate")
    public=Counter(value for _before,moves,_after in history
                   for _player,value in moves)
    R=(7 if n==4 else 30//n)-len(history)
    if not 1<=R<=7 or len(hand)!=sizes(n)[seat]-len(history):
        raise ValueError("invalid current round/hand capacity")
    private=Counter(hand)
    S=tuple(rank for rank in range(target,11)
            if private[rank]>0 and private[rank]==3-public[rank])
    return S,R

def guard_pick(hand,target,history,seat,n,proposed):
    if proposed not in hand:
        raise ValueError("proposed card absent")
    S,R=private_saturation(hand,target,history,seat,n)
    if len(S)==R and proposed not in S:
        return S[0],True,dict(owned=S,remaining_rows=R)
    return proposed,False,dict(owned=S,remaining_rows=R)

class H539Saturation:
    def __init__(self,n):
        if n not in STARTS:
            raise ValueError("only original STANDARD 4/5/6")
        self.n=n
        self.champion=champion_standard(n)
        self.changed=0
        self.fallbacks=0
        self.first_certificate=None

    def __call__(self,hand,target,history,seat,rng):
        try:
            proposed=self.champion(hand,target,history,seat,rng)
        except AssertionError as exc:
            # Once an intervention has made the champion's conditional prior
            # incoherent, its support rejection is anticipated. A legal simple
            # fallback cannot make a previously winning champion path lose:
            # the previous outside-S action had already proved that path lost.
            if self.changed==0 or not any(text in str(exc) for text in (
                "original physical prior missing own pair",
                "incorrect original-deal-conditioned own support",
                "real own hand missing from coherent posterior",
                "H396 empty true-prior seat support",
                "H384 exact public posterior has empty seat support")):
                raise
            self.fallbacks+=1
            return min((v for v in hand if v>=target),default=min(hand))
        chosen,changed,certificate=guard_pick(hand,target,history,seat,
                                               self.n,proposed)
        if changed:
            self.changed+=1
            if self.first_certificate is None:
                self.first_certificate=(len(history)+1,seat,proposed,
                                        chosen,certificate)
        return chosen

def trial(n,start,games=300):
    if n not in STARTS or start not in STARTS[n] or not 2<=games<=300:
        raise ValueError("H539 frozen ORIGINAL blocks")
    champ=bytearray(games)
    test=bytearray(games)
    changed_games=0
    changed_cards=0
    fallbacks=0
    examples={}
    triggers=Counter()
    for i in range(games):
        seed=start+i
        cards=deal(n,Random(seed))
        assert tuple(map(len,cards))==sizes(n)
        assert Counter(v for h in cards for v in h)==Counter({
            r:3 for r in range(1,11)})
        incumbent=champion_standard(n)
        a,h0=play(cards,incumbent,Random(seed+10000000),trace=True)
        bpolicy=H539Saturation(n)
        b,h1=play(cards,bpolicy,Random(seed+10000000),trace=True)
        assert independent_replay(cards,h0,n)[0]==a
        assert independent_replay(cards,h1,n)[0]==b
        champ[i]=int(a)
        test[i]=int(b)
        if bpolicy.changed:
            changed_games+=1
            changed_cards+=bpolicy.changed
            cert=bpolicy.first_certificate
            triggers[str(cert[4]["remaining_rows"])]+=1
            examples.setdefault("first_changed",dict(seed=seed,
                      champion=h0,challenger=h1,certificate=cert))
        fallbacks+=bpolicy.fallbacks
        if a and not b:
            raise AssertionError(("H539 mathematical guarantee violated",
                                  n,seed,h0,h1))
        if b and not a:
            examples.setdefault("rescue",dict(seed=seed,
                          champion=h0,challenger=h1,
                          certificate=bpolicy.first_certificate))
        if (i+1)%50==0:
            print("H539_PROGRESS",n,start,i+1,flush=True)
    rescues=sum(a==0 and b==1 for a,b in zip(champ,test))
    regress=sum(a==1 and b==0 for a,b in zip(champ,test))
    assert regress==0
    result={"experiment":"H539","players":n,"start":start,"games":games,
      "original_deck":True,"full_game":True,"correct_four_seven_rows":True,
      "private_certificates_only":True,"holdouts_used":False,
      "champion_wins":sum(champ),"challenger_wins":sum(test),
      "changed_games":changed_games,"changed_cards":changed_cards,
      "off_policy_fallbacks":fallbacks,"saturation_rounds":dict(triggers),
      "rescues":rescues,"regressions":regress,"two_sided_p":exact_p(rescues,regress),
      "examples":examples,"champion_flags_hex":bytes(champ).hex(),
      "challenger_flags_hex":bytes(test).hex()}
    print("H539_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--players",type=int,required=True,choices=(4,5,6))
    cli.add_argument("--start",type=int,required=True)
    cli.add_argument("--games",type=int,default=300)
    a=cli.parse_args()
    trial(a.players,a.start,a.games)
