"""H447 independent H445 original-deck source and public-surplus audit.

Compares literal original 1,800 complete-game winner, secret-cut and PUBLIC
signal bytes, and independently permutes labels within fixed public targets.
The real residual hands appear ONLY in a separate OFFLINE physical replay.
"""
import argparse
from collections import Counter, defaultdict
from copy import deepcopy
import json
from pathlib import Path
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h433_temporal_cut_spectrum_standard import CUT,BEFORE,ROUNDS,cut_spectrum
from standard_champions import champion_standard

ARCHIVE=Path(__file__).with_name("H447_CAPTURED_H445_ORIGINAL_RECORDS.json")
STARTS={4:(20407040000,20407041000),
        5:(20407050000,20407051000),
        6:(20407060000,20407061000)}
FIELDS=("champion","oracle","unique","multiple","early")
N=300


def as_bytes(hexvalue,count,name):
    if not isinstance(hexvalue,str) or len(hexvalue)!=2*count:
        raise AssertionError(("wrong source byte length",name))
    try:
        x=bytes.fromhex(hexvalue)
    except ValueError as e:
        raise AssertionError(("invalid source hex",name)) from e
    if len(x)!=count:
        raise AssertionError(("bad source length",name))
    return x


def record_rows(data):
    if data.get("experiment")!="H445" or data.get("games")!=N:
        raise AssertionError("source identity mismatch")
    f={k:as_bytes(data["flags_hex"][k],N,k) for k in FIELDS}
    for key,b in f.items():
        if set(b)-{0,1}: raise AssertionError(("nonbinary flag",key))
    targets=as_bytes(data["public_target_hex"],N,"public-target")
    spare=as_bytes(data["public_spare_hex"],N,"public-spare")
    cuts=as_bytes(data["absolute_cut_mask_u16_hex"],2*N,"cuts")
    masks=[int.from_bytes(cuts[2*i:2*i+2],"little") for i in range(N)]
    stats=Counter()
    rows=[]
    for i in range(N):
        won,oracle,unique,multiple,early=(f[k][i] for k in FIELDS)
        if (masks[i]>>11) or won>oracle or unique+multiple>1:
            raise AssertionError(("oracle/flag mismatch",i))
        stats["champion_wins"]+=won
        if early:
            if not (won==oracle==1 and unique==multiple==0 and masks[i]==0
                    and targets[i]==spare[i]==255):
                raise AssertionError(("early source corruption",i))
            stats["early"]+=1
            continue
        mask=masks[i]
        if not (1<=targets[i]<=10 and spare[i]<=20):
            raise AssertionError(("public predictor byte invalid",i))
        if (int(bool(mask)),int(mask.bit_count()==1),int(mask.bit_count()>1))!=(
                oracle,unique,multiple):
            raise AssertionError(("secret cut byte corruption",i))
        stats["feasible"]+=oracle
        stats["unique"]+=unique
        stats["multiple"]+=multiple
        stats["unique_wins"]+=won*unique
        stats["multiple_wins"]+=won*multiple
        rows.append(dict(target=targets[i],spare=spare[i],
                         champion=won,oracle=oracle,
                         unique=unique,multiple=multiple,
                         seed=data["start"]+i))
    if dict(stats)!=data["counts"]:
        raise AssertionError(("published source counts corrupted",stats,data["counts"]))
    if stats["early"]+sum(1 for r in rows)!=N:
        raise AssertionError("source counts not exhaustive")
    return rows,dict(stats)


def u_within_target(rows,label):
    """Independent U-statistic using positive-negative cross-pairs."""
    groups=defaultdict(list)
    for row in rows:groups[row["target"]].append(row)
    u2=pairs=0
    for group in groups.values():
        positive=Counter(r["spare"] for r in group if r[label]==1)
        negative=Counter(r["spare"] for r in group if r[label]==0)
        for s,n in positive.items():
            for t,m in negative.items():
                u2+=n*m*(2 if s>t else (1 if s==t else 0))
                pairs+=n*m
    return u2,pairs


def one_sided_conditional_permutation(rows,label,upper,seed=447,B=10000):
    """Exact conditional null simulated with public target held fixed.

    Monte Carlo p uses add-one convention. Positive counts per stratum are
    frozen so no spurious target-difficulty signal contaminates the test.
    """
    observed,pairs=u_within_target(rows,label)
    if pairs==0:raise AssertionError("no within-target comparable cases")
    grouping=defaultdict(list)
    for row in rows:
        grouping[row["target"]].append(row)
    groups=[sorted(group,key=lambda r:r["spare"]) for _,group in sorted(grouping.items())]
    rng=Random(seed)
    extreme=0
    for _ in range(B):
        u=0
        for group in groups:
            flags=[1]*sum(r[label] for r in group)
            flags+=[0]*(len(group)-len(flags))
            rng.shuffle(flags)
            # Count positive-above-negative with ties in O(n), sorted by
            # public surplus. No use of true other hands.
            below=0
            for i in range(0,len(group)):
                if i>0 and group[i]["spare"]==group[i-1]["spare"]:
                    continue
                j=i
                pos=neg=0
                while j<len(group) and group[j]["spare"]==group[i]["spare"]:
                    if flags[j]: pos+=1
                    else: neg+=1
                    j+=1
                u+=2*pos*below+pos*neg
                below+=neg
        if (upper and u>=observed) or (not upper and u<=observed):
            extreme+=1
    return dict(auc=observed/(2*pairs),comparable_pairs=pairs,
                extreme=extreme,permutations=B,
                one_sided_p=(extreme+1)/(B+1))


def verify_archive(source,permutations=10000):
    if (source.get("experiment")!="H447" or
        source.get("source_experiment")!="H445" or
        source.get("source_run_id")!=48661774013):
        raise AssertionError("H445 source lineage mismatch")
    records=source["records"]
    expected=[(p,s) for p,starts in STARTS.items() for s in starts]
    if len(records)!=6 or [(x["players"],x["start"]) for x in records]!=expected:
        raise AssertionError("frozen samples not present exactly once")
    blocks=[]
    by_player={}
    for rec in records:
        p=rec["players"]
        rows,counts=record_rows(rec["source_data"])
        if rec["source_data"]["players"]!=p or rec["source_data"]["start"]!=rec["start"]:
            raise AssertionError("source id differs from archive")
        if not rec.get("source_job_id"):
            raise AssertionError("original source job provenance missing")
        blocks.append(dict(players=p,start=rec["start"],rows=rows,
                           counts=counts))
    primaries=[]
    for p,label,upper in ((4,"multiple",True),(5,"champion",False)):
        selected=[b for b in blocks if b["players"]==p]
        r=[row for b in selected for row in b["rows"] if row["oracle"]]
        auc=[u_within_target([row for row in b["rows"] if row["oracle"]],label)
             for b in selected]
        block_signs=[(u>pairs if upper else u<pairs) for u,pairs in auc]
        perm=one_sided_conditional_permutation(r,label,upper,
                      seed=447000+p,B=permutations)
        primaries.append(dict(players=p,label=label,
                              block_auc=[u/(2*pairs) for u,pairs in auc],
                              correct_direction_both=all(block_signs),
                              pooled=perm,
                              predeclared_test_pass=(all(block_signs)
                               and perm["one_sided_p"]<0.025)))
    secondary=[]
    for p in (4,5,6):
        r=[row for b in blocks if b["players"]==p for row in b["rows"]]
        f=[row for row in r if row["oracle"]]
        secondary.append(dict(players=p,
              eligible=len(r),feasible=len(f),
              multiple_auc=(lambda a,b:a/(2*b) if b else None)(*u_within_target(f,"multiple")),
              victory_auc=(lambda a,b:a/(2*b) if b else None)(*u_within_target(f,"champion")),
              unconditional_victory_auc=(lambda a,b:a/(2*b) if b else None)(*u_within_target(r,"champion")),
              feasible_auc=(lambda a,b:a/(2*b) if b else None)(*u_within_target(r,"oracle"))))
    return dict(original_games=1800,
                block_counts=[dict(players=b["players"],start=b["start"],**b["counts"]) for b in blocks],
                primaries=primaries,secondary=secondary,
                threshold=0.025,
                caveat="Observable predictor association only; no new playable wins.")


def independent_original_replay(source,players,start):
    rec=next(x for x in source["records"] if
             x["players"]==players and x["start"]==start)
    data=rec["source_data"]
    f={k:as_bytes(data["flags_hex"][k],N,k) for k in FIELDS}
    t=as_bytes(data["public_target_hex"],N,"target")
    s=as_bytes(data["public_spare_hex"],N,"spare")
    masks=as_bytes(data["absolute_cut_mask_u16_hex"],2*N,"mask")
    for i in range(N):
        seed=start+i
        original=deal(players,Random(seed))
        won,hist=play(original,champion_standard(players),
                      Random(seed+10000000),trace=True,cards_per_turn=1)
        if int(won)!=f["champion"][i] or (independent_replay(original,hist)>10)!=won:
            raise AssertionError(("source champion physical mismatch",seed))
        if len(hist)>ROUNDS[players] or (not won and len(hist)!=ROUNDS[players]):
            raise AssertionError(("original round count",seed))
        mask=int.from_bytes(masks[2*i:2*i+2],"little")
        if len(hist)<=CUT[players]:
            if not (won and f["early"][i] and mask==0 and t[i]==s[i]==255):
                raise AssertionError(("early cutoff",seed))
            continue
        prefix=hist[:CUT[players]]
        shown=Counter(v for _before,moves,_after in prefix for _seat,v in moves)
        target=prefix[-1][2]
        spare=sum(max(0,2-shown[v]) for v in range(target,11))
        if (target,spare)!=(t[i],s[i]):
            raise AssertionError(("public-only signal corrupted",seed,target,spare,t[i],s[i]))
        remaining=[list(hand) for hand in original]
        for _before,moves,_after in prefix:
            for seat,v in moves:
                remaining[seat].remove(v)
        if tuple(map(len,remaining))!=BEFORE[players]:
            raise AssertionError(("real hidden-hand prefix geometry",seed))
        true_cuts=cut_spectrum(players,target,remaining)["winning_cuts"]
        true_mask=sum(1<<c for c in true_cuts)
        if true_mask!=mask:
            raise AssertionError(("independent actual-hand cut-mask mismatch",seed))
    print("H447_REPLAY_COMPLETE "+json.dumps(dict(players=players,start=start,
          independently_replayed=N,all_public_signals_and_cut_masks_match=True),
          sort_keys=True),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--players",type=int,choices=(4,5,6))
    ap.add_argument("--start",type=int)
    ap.add_argument("--permutations",type=int,default=10000)
    args=ap.parse_args()
    source=json.loads(ARCHIVE.read_text())
    r=verify_archive(source,args.permutations)
    print("H447_ARCHIVE_COMPLETE "+json.dumps(r,sort_keys=True),flush=True)
    if args.players is not None:
        if args.start not in STARTS[args.players]:
            raise ValueError("must be frozen H445 source block")
        independent_original_replay(source,args.players,args.start)
