"""H492: legal last-choice certified numerical monopoly / rotation hypotheses.

All decisions use only own hand, current target, public attributable earlier
cards and preagreed seat index. Early rounds use independent qualified champions.
The forced final FIVE/SIX row bypasses altered-policy Bayesian posteriors.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h476_independent_endgame_hamming_audit import replay

PHASE = {4: 6, 5: 4, 6: 3}
LIMIT = {4: 7, 5: 6, 6: 5}
BLOCKS = {n: (20409100000 + n*10000, 20409101000 + n*10000)
          for n in PHASE}
MODES = ("champion", "cert_target", "cert_cascade", "rotate_claim")


def select_change(players, mode, hand, target, history, seat, proposed):
    """Pure, player-information-only intervention. No other hands argument."""
    if players not in PHASE or mode not in MODES:
        raise ValueError("invalid standard player count or mode")
    if (mode == "champion" or len(history) != PHASE[players]
            or not 4 <= target <= 7 or proposed >= target):
        return proposed
    spent = Counter(card for _, moves, _ in history for _, card in moves)
    if mode == "cert_target":
        return (target if target in hand and spent[target] == 2
                else proposed)
    if mode == "cert_cascade":
        candidates = [rank for rank in sorted(set(hand))
                      if target <= rank <= min(target+3, 10)
                      and spent[rank] == 2]
        return candidates[0] if candidates else proposed
    assert mode == "rotate_claim"
    elected = (target + PHASE[players]) % players
    return (target if seat == elected and target in hand
            and spent[target] in (1, 2) else proposed)


class CertifiedCascade:
    def __init__(self, players, mode):
        if players not in PHASE or mode not in MODES[1:]:
            raise ValueError("standard players and candidate mode required")
        self.players, self.mode = players, mode
        self.champion = champion_standard(players)
        self.changes = Counter()

    def __call__(self, hand, target, history, seat, rng):
        if len(history) > PHASE[self.players] and len(hand) == 1:
            return hand[0]  # forced after altered response; no stale Bayes
        original = self.champion(hand, target, history, seat, rng)
        chosen = select_change(self.players, self.mode, hand, target,
                               history, seat, original)
        if chosen != original:
            assert original < target and chosen in hand
            self.changes["total"] += 1
            self.changes["target_"+str(target)] += 1
            self.changes["new_"+str(chosen)] += 1
            self.changes["seat_"+str(seat)] += 1
        return chosen


def paired_p(rescues, regressions):
    total = rescues+regressions
    if not total:
        return 1.0
    k=min(rescues,regressions)
    return min(1.0, 2*sum(comb(total,j) for j in range(k+1))/2**total)


def trial(players, start, games=300):
    if players not in PHASE or start not in BLOCKS[players] or not 2 <= games <= 300:
        raise ValueError("only frozen original H492 development cohorts")
    flags={mode:bytearray(games) for mode in MODES}
    changes={mode:Counter() for mode in MODES[1:]}
    witnesses={}
    observed=Counter()
    for i in range(games):
        seed=start+i
        hands=deal(players,Random(seed))
        expect=[8,8,7,7] if players==4 else [30//players]*players
        assert list(map(len,hands))==expect
        assert Counter(c for hand in hands for c in hand)==Counter(
            {rank:3 for rank in range(1,11)})
        histories={}
        for mode in MODES:
            policy=(champion_standard(players) if mode=="champion"
                    else CertifiedCascade(players,mode))
            won, hist=play(hands,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            assert replay(hands,hist,players)==won,(seed,mode,"physical")
            assert len(hist)<=LIMIT[players] and (won or len(hist)==LIMIT[players])
            assert all(tuple(s for s,_ in moves)==tuple(range(players))
                       for _,moves,_ in hist)
            flags[mode][i]=int(won)
            histories[mode]=hist
            if mode!="champion":
                changes[mode].update(policy.changes)
        baseline=histories["champion"]
        response=PHASE[players]
        if len(baseline)>response:
            target=baseline[response][0]
            observed["target_"+str(target)]+=1
            if 4<=target<=7:
                observed["eligible_target_4_7"]+=1
        for mode in MODES[1:]:
            h=histories[mode]
            assert h[:min(response,len(h),len(baseline))] == (
                baseline[:min(response,len(h),len(baseline))]), (
                    seed,mode,"prefix must be same")
            if h!=baseline:
                observed[mode+"_history_changed"]+=1
                assert len(baseline)>response and 4<=baseline[response][0]<=7
                assert len(h)>response
                witnesses.setdefault(mode+"_changed",seed)
                if flags[mode][i]>flags["champion"][i]:
                    witnesses.setdefault(mode+"_rescue",seed)
                elif flags[mode][i]<flags["champion"][i]:
                    witnesses.setdefault(mode+"_regression",seed)
        if (i+1)%50==0:
            print("H492_PROGRESS",players,start,i+1,flush=True)
    scores={mode:sum(flag) for mode,flag in flags.items()}
    versus={}
    for mode in MODES[1:]:
        wins=flags[mode];base=flags["champion"]
        rescues=sum(a==1 and b==0 for a,b in zip(wins,base))
        regressions=sum(a==0 and b==1 for a,b in zip(wins,base))
        versus[mode]={"rescues":rescues,"regressions":regressions,
                      "net":rescues-regressions,
                      "paired_two_sided_p":paired_p(rescues,regressions)}
        assert scores[mode]-scores["champion"]==rescues-regressions
    result={"experiment":"H492","players":players,"start":start,
            "games":games,"wins":scores,"against_champion":versus,
            "changes":{k:dict(v) for k,v in changes.items()},
            "observed":dict(observed),"witnesses":witnesses,
            "flags_hex":{k:bytes(v).hex() for k,v in flags.items()},
            "original_deal_replayed":True,
            "status":"FROZEN fresh original development, not championship holdout"}
    print("H492_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=300)
    args=p.parse_args()
    trial(args.players,args.start,args.games)
