"""H443 independent prospective H442 six-source archive, cut mask, Fisher audit.

This is an independent verifier of H442 original literal source winner flags
and postgame temporal-cut flags. Live policies never receive secret hands.
"""
import argparse
from collections import Counter
from copy import deepcopy
from math import comb, erfc, sqrt
import json
from pathlib import Path
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h433_temporal_cut_spectrum_standard import CUT, BEFORE, ROUNDS, cut_spectrum
from standard_champions import champion_standard

ARCHIVE=Path(__file__).with_name("H443_CAPTURED_H442_ORIGINAL_RECORDS.json")
STARTS={4:(20406640000,20406641000),5:(20406650000,20406651000),6:(20406660000,20406661000)}
JOBS=(149529097105,149529097174,149529097171,149529097056,149529097202,149529097126)
FLAG_NAMES=("champion","oracle","unique","multiple","early")
N=300


def decode_flag(text, n):
    if not isinstance(text,str) or len(text)!=2*n:
        raise AssertionError("missing or truncated source winner or cut classification bytes")
    try: b=bytes.fromhex(text)
    except ValueError as e: raise AssertionError("non-hex source winner bytes") from e
    if len(b)!=n or set(b)-{0,1}:
        raise AssertionError("winner flags must be binary bytes")
    return b


def decode_masks(text, n):
    if not isinstance(text,str) or len(text)!=4*n:
        raise AssertionError("missing or truncated 16-bit cut masks")
    try: data=bytes.fromhex(text)
    except ValueError as e: raise AssertionError("non-hex cut masks") from e
    masks=[int.from_bytes(data[2*i:2*i+2],"little") for i in range(n)]
    if any(mask>>11 for mask in masks):
        raise AssertionError("temporal cut outside fixed 0..10 boundary")
    return masks


def fisher_two_sided(a,b,c,d):
    """Exact fixed-margin, two-sided probability-ordering Fisher test."""
    if min(a,b,c,d)<0 or a+b+c+d==0:
        raise ValueError("invalid contingency table")
    total=a+b+c+d
    wins=a+c
    unique=a+b
    observed=comb(wins,a)*comb(total-wins,unique-a)
    numerator=0
    for x in range(max(0,unique-(total-wins)),min(unique,wins)+1):
        weight=comb(wins,x)*comb(total-wins,unique-x)
        if weight<=observed:
            numerator+=weight
    return min(1.,numerator/comb(total,unique))


def stratified(rows):
    top=bottom=deviation=variance=0.
    for row in rows:
        a=row["unique_wins"]
        b=row["unique"]-a
        c=row["multiple_wins"]
        d=row["multiple"]-c
        n=a+b+c+d
        if n<=1:
            raise AssertionError("invalid stratum")
        top+=a*d/n
        bottom+=b*c/n
        deviation+=a-(a+b)*(a+c)/n
        variance+=(a+b)*(c+d)*(a+c)*(b+d)/(n*n*(n-1))
    if not bottom or not variance:
        raise AssertionError("degenerate stratification")
    chisq=deviation**2/variance
    return {"unique_vs_multiple_odds_ratio":top/bottom,
            "cochran_mantel_haenszel_chisquare":chisq,
            "p_two_sided":erfc(sqrt(chisq/2))}


def verify(data):
    if data.get("experiment")!="H443" or data.get("source_experiment")!="H442" or data.get("source_run_id")!=48651798948:
        raise AssertionError("archive lineage mismatch")
    rr=data["records"]
    expected=[(players,start) for players,starts in STARTS.items() for start in starts]
    if len(rr)!=6 or [(r["players"],r["start"]) for r in rr]!=expected:
        raise AssertionError("unexpected original sample identifiers/order")
    if tuple(r["source_job_id"] for r in rr)!=JOBS:
        raise AssertionError("original source jobs changed")
    counts_by_player={}
    all_stats=[]
    for rec in rr:
        players,start,games=rec["players"],rec["start"],rec["games"]
        if games!=N or rec.get("experiment")!="H442":
            raise AssertionError("frozen original game count or experiment changed")
        f={k:decode_flag(rec["flags_hex"][k],games) for k in FLAG_NAMES}
        masks=decode_masks(rec["absolute_cut_mask_u16_hex"],games)
        acc=Counter()
        for i,mask in enumerate(masks):
            c,o,u,m,e=(f[k][i] for k in FLAG_NAMES)
            if c>o or u+m>1:
                raise AssertionError(("secret-late-feasibility inconsistent",start,i))
            if e:
                if (c,o,u,m,mask)!=(1,1,0,0,0):
                    raise AssertionError(("illegal early victory cut mask",start,i))
                acc["early"]+=1
            else:
                if o!=int(mask>0) or u!=int(mask.bit_count()==1) or m!=int(mask.bit_count()>1):
                    raise AssertionError(("source flag/mask mismatch",start,i))
                acc["feasible"]+=o
                acc["unique"]+=u
                acc["multiple"]+=m
                acc["unique_wins"]+=u*c
                acc["multiple_wins"]+=m*c
            acc["champion_win"]+=c
        if dict(acc)!=rec["counts"]:
            raise AssertionError(("source count arithmetic corruption",start,dict(acc),rec["counts"]))
        if acc["champion_win"]!=acc["early"]+acc["unique_wins"]+acc["multiple_wins"]:
            raise AssertionError("winner cutoff impossible")
        all_stats.append(dict(players=players,start=start,**dict(acc)))
    for players in STARTS:
        subset=[x for x in all_stats if x["players"]==players]
        d={key:sum(row.get(key,0) for row in subset)
           for key in ("champion_win","early","feasible","unique","multiple","unique_wins","multiple_wins")}
        a,b,c,diff=(d["unique_wins"],d["unique"]-d["unique_wins"],
                     d["multiple_wins"],d["multiple"]-d["multiple_wins"])
        d.update(players=players,games=600,
                 unique_rate=a/d["unique"],multiple_rate=c/d["multiple"],
                 multiple_minus_unique_pp=100*(c/d["multiple"]-a/d["unique"]),
                 fisher_p_two_sided=fisher_two_sided(a,b,c,diff))
        counts_by_player[players]=d
    combined=stratified([counts_by_player[p] for p in (4,5,6)])
    five=counts_by_player[5]
    five_positive_blocks=all(
        s["multiple_wins"]/s["multiple"] > s["unique_wins"]/s["unique"]
        for s in all_stats if s["players"]==5
    )
    bonferroni=0.05/3
    primary_pass=(five_positive_blocks and five["multiple_minus_unique_pp"]>0
                  and five["fisher_p_two_sided"]<bonferroni)
    return dict(original_deals=1800,block_stats=all_stats,
                by_players=counts_by_player,stratified=combined,
                five_positive_both_blocks=five_positive_blocks,
                declared_five_fisher_threshold=bonferroni,
                primary_five_threshold_pass=primary_pass,
                provenance="Six complete original 300-game H442 jobs; H443 audit independent of source reporting.")


def physical_replay(source,players,start):
    rec=next(r for r in source["records"] if (r["players"],r["start"])==(players,start))
    f={k:decode_flag(rec["flags_hex"][k],N) for k in FLAG_NAMES}
    masks=decode_masks(rec["absolute_cut_mask_u16_hex"],N)
    for i in range(N):
        seed=start+i
        original=deal(players,Random(seed))
        if Counter(x for h in original for x in h)!=Counter({v:3 for v in range(1,11)}):
            raise AssertionError(("original deck corrupted",seed))
        expected=(8,8,7,7) if players==4 else (30//players,)*players
        if tuple(map(len,original))!=expected:
            raise AssertionError(("original hand size",seed))
        won,hist=play(original,champion_standard(players),Random(seed+10000000),
                      trace=True,cards_per_turn=1)
        if (independent_replay(original,hist)>10)!=won:
            raise AssertionError(("physical independent target mismatch",seed))
        if int(won)!=f["champion"][i] or len(hist)>ROUNDS[players]:
            raise AssertionError(("source victory or length mismatch",seed))
        if not won and len(hist)!=ROUNDS[players]:
            raise AssertionError(("illegal early loss",seed))
        if any(tuple(seat for seat,_v in moves)!=tuple(range(players))
               for _before,moves,_after in hist):
            raise AssertionError(("unattributed original seat",seed))
        if len(hist)<=CUT[players]:
            if not won or f["early"][i]!=1 or masks[i] or f["oracle"][i]!=1:
                raise AssertionError(("early cutoff source mismatch",seed))
            continue
        remain=[list(h) for h in original]
        for _before,moves,_after in hist[:CUT[players]]:
            for seat,value in moves: remain[seat].remove(value)
        if tuple(map(len,remain))!=BEFORE[players]:
            raise AssertionError(("wrong final TWO round geometry",seed))
        cuts=cut_spectrum(players,hist[CUT[players]-1][2],remain)["winning_cuts"]
        mask=sum(1<<c for c in cuts)
        if mask!=masks[i] or (int(bool(mask)),int(mask.bit_count()==1),
                            int(mask.bit_count()>1),0)!=(f["oracle"][i],
                              f["unique"][i],f["multiple"][i],f["early"][i]):
            raise AssertionError(("independent exhaustive cut mask mismatch",seed,mask))
    out=dict(players=players,start=start,games=N,all_original_deals_physically_replayed=True,
             all_winner_and_cut_mask_bytes_matched=True)
    print("H443_REPLAY_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6))
    p.add_argument("--start",type=int)
    args=p.parse_args()
    source=json.loads(ARCHIVE.read_text())
    out=verify(source)
    print("H443_ARCHIVE_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    if args.players is not None:
        if args.start not in STARTS[args.players]:
            raise ValueError("only frozen original cohort starts")
        physical_replay(source,args.players,args.start)
