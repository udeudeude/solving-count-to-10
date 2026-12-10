"""H445 fresh source: publicly observable surplus predicts secretly determined cuts?

True residual hands enter ONLY the postgame oracle. Decisions remain exactly
the independently qualified original-deck H384/H398/H196 protocols.
"""
import argparse
from collections import Counter
import json
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h433_temporal_cut_spectrum_standard import cut_spectrum, CUT, BEFORE, ROUNDS
from h444_public_surplus_audit import public_surplus, ordinal_within_target_auc
from standard_champions import champion_standard

STARTS={4:(20407040000,20407041000),
        5:(20407050000,20407051000),
        6:(20407060000,20407061000)}
N=300
FLAG_NAMES=("champion","oracle","unique","multiple","early")


def physical_original(players,seed):
    hands=deal(players,Random(seed))
    expected=(8,8,7,7) if players==4 else (30//players,)*players
    if tuple(map(len,hands))!=expected:
        raise AssertionError(("original physical deal geometry",seed))
    won,hist=play(hands,champion_standard(players),
                  Random(seed+10000000),trace=True,cards_per_turn=1)
    if (independent_replay(hands,hist)>10)!=won:
        raise AssertionError(("physical replay",seed))
    if len(hist)>ROUNDS[players] or (not won and len(hist)!=ROUNDS[players]):
        raise AssertionError(("original full rounds",seed))
    if any(tuple(s for s,_v in moves)!=tuple(range(players))
           for _before,moves,_after in hist):
        raise AssertionError(("public attribution",seed))
    if Counter(v for hand in hands for v in hand)!=Counter({v:3 for v in range(1,11)}):
        raise AssertionError(("physical deck",seed))
    return hands,won,hist


def cohort(players,start,games=N):
    if players not in STARTS or start not in STARTS[players] or games!=N:
        raise ValueError("only frozen independent 300-game original H445 cohorts")
    flags={k:bytearray(games) for k in FLAG_NAMES}
    public_targets=bytearray([255]*games)
    public_spares=bytearray([255]*games)
    masks=[]
    rows=[]
    counters=Counter()
    examples={}
    for i in range(games):
        seed=start+i
        original,won,hist=physical_original(players,seed)
        counters["champion_wins"]+=int(won)
        flags["champion"][i]=int(won)
        if len(hist)<=CUT[players]:
            assert won
            flags["oracle"][i]=1
            flags["early"][i]=1
            counters["early"]+=1
            masks.append(0)
            continue
        prefix=hist[:CUT[players]]
        # The candidate PUBLIC signal is computed before any forensic
        # residual hands are built. No other inputs are allowed.
        public=public_surplus(prefix)
        public_targets[i]=public["target"]
        public_spares[i]=public["spare"]
        remain=[list(hand) for hand in original]
        for _before,moves,_after in prefix:
            for seat,v in moves:
                remain[seat].remove(v)
        if tuple(map(len,remain))!=BEFORE[players]:
            raise AssertionError(("two round geometry",seed))
        cuts=cut_spectrum(players,public["target"],remain)["winning_cuts"]
        mask=sum(1<<c for c in cuts)
        masks.append(mask)
        unique=int(len(cuts)==1)
        multiple=int(len(cuts)>1)
        oracle=int(bool(cuts))
        if won and not oracle:
            raise AssertionError(("oracle misses champion victory",seed))
        flags["oracle"][i]=oracle
        flags["unique"][i]=unique
        flags["multiple"][i]=multiple
        counters["feasible"]+=oracle
        counters["unique"]+=unique
        counters["multiple"]+=multiple
        counters["unique_wins"]+=unique*int(won)
        counters["multiple_wins"]+=multiple*int(won)
        if oracle and not won:
            examples.setdefault("recoverable_loss",dict(seed=seed,
                                public_target=public["target"],
                                public_spare=public["spare"],
                                true_postgame_cuts=cuts))
        rows.append(dict(seed=seed,**public,champion=int(won),
                         oracle=oracle,unique=unique,multiple=multiple))
        if (i+1)%50==0:
            print("H445_PROGRESS",players,start,i+1,flush=True)
    feasible=[r for r in rows if r["oracle"]]
    if len(masks)!=games:
        raise AssertionError("invalid original source record length")
    result=dict(experiment="H445",players=players,start=start,games=games,
                counts=dict(counters),
                auc=dict(feasibility=ordinal_within_target_auc(rows,"oracle"),
                         multiple_given_feasible=ordinal_within_target_auc(feasible,"multiple"),
                         victory_given_feasible=ordinal_within_target_auc(feasible,"champion")),
                flags_hex={k:bytes(f).hex() for k,f in flags.items()},
                public_target_hex=bytes(public_targets).hex(),
                public_spare_hex=bytes(public_spares).hex(),
                absolute_cut_mask_u16_hex=b"".join(m.to_bytes(2,"little")
                                                for m in masks).hex(),
                examples=examples,
                all_champion_original_games_physically_replayed=True,
                public_signal_never_receives_hidden_cards=True,
                note="New disjoint original physical H445 samples. True masks for postgame evaluation only.")
    print("H445_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--players",type=int,choices=(4,5,6),required=True)
    ap.add_argument("--start",type=int,required=True)
    args=ap.parse_args()
    cohort(args.players,args.start)
