"""H439: independent forensic cut-diversity conversion from archived H433 bytes.

The original 1800 physically replayed STANDARD games and their actual
per-seed winner and complete postgame cut-mask flags are source-verified
by the earlier separate H435 audit. This NEW calculation is retrospective
and never supplies true hidden cards to a live policy.
"""
import json
from math import comb
from pathlib import Path

ARCHIVE = Path(__file__).with_name("H435_VERIFIED_H433_H434_ORIGINAL_RECORDS.json")
FIELDS = ("champion","oracle","unique_cut","multi_cut")


def decode(s, length):
    values = bytes.fromhex(s)
    if len(values) != length or any(x not in (0,1) for x in values):
        raise ValueError("winner/feasibility flags must be full-length binary bytes")
    return values


def fisher_exact_twosided(unique_wins, unique_losses, multi_wins, multi_losses):
    """Independently calculate Fisher's two-sided conditional hypergeometric p.

    Conventional probability-ordering two-sided test, matching scipy.stats
    fisher_exact, with exact integer products up to normalization.
    No floating threshold applied to tiny probabilities.
    """
    a,b,c,d = map(int,(unique_wins,unique_losses,multi_wins,multi_losses))
    if min(a,b,c,d) < 0:
        raise ValueError("negative count")
    N = a+b+c+d
    if N == 0:
        raise ValueError("empty contingency table")
    S = a+c
    U = a+b
    low, high = max(0,U-(N-S)), min(U,S)
    observed_numerator = comb(S,a)*comb(N-S,U-a)
    numerator = sum(comb(S,x)*comb(N-S,U-x) for x in range(low,high+1)
                    if comb(S,x)*comb(N-S,U-x) <= observed_numerator)
    return min(1.,numerator/comb(N,U))


def decode_block(record):
    if record["experiment"]!="H433" or record["games"]!=300 or record["players"] not in (4,5,6):
        raise ValueError("only original audited H433 primary cohorts")
    f={k:decode(record["flags_hex"][k],record["games"]) for k in FIELDS}
    stats=dict(players=record["players"],start=record["start"],games=record["games"],
               champion=sum(f["champion"]),oracle=sum(f["oracle"]),
               unique_total=0,unique_won=0,multiple_total=0,multiple_won=0,
               early=0)
    for i in range(record["games"]):
        c,o,u,m=(f[k][i] for k in FIELDS)
        if c>o or u+m>1 or (u+m)>o:
            raise AssertionError(("incoherent original source flags",i))
        if not u and not m and o:
            if not c:
                raise AssertionError(("physical early victory inconsistency",i))
            stats["early"]+=1
        stats["unique_total"]+=u
        stats["unique_won"]+=u*c
        stats["multiple_total"]+=m
        stats["multiple_won"]+=m*c
    if stats["oracle"]!=stats["early"]+stats["unique_total"]+stats["multiple_total"]:
        raise AssertionError("source cut count coverage broken")
    return stats


def pooled(blocks):
    players=blocks[0]["players"]
    if len(blocks)!=2 or any(x["players"]!=players for x in blocks):
        raise ValueError("expected two independent original blocks")
    s={k:sum(x[k] for x in blocks) for k in
       ("games","champion","oracle","unique_total","unique_won",
        "multiple_total","multiple_won","early")}
    a=s["unique_won"]; b=s["unique_total"]-a
    c=s["multiple_won"]; d=s["multiple_total"]-c
    p=fisher_exact_twosided(a,b,c,d)
    s.update(players=players,unique_losses=b,multiple_losses=d,
             unique_conversion=a/s["unique_total"],
             multiple_conversion=c/s["multiple_total"],
             multiple_minus_unique_pp=100*(c/s["multiple_total"]-a/s["unique_total"]),
             fisher_exact_two_sided_p=p)
    return s


def stratified_conversion(per_player):
    """Mantel-Haenszel odds ratio and stratified common-association test.

    Under the fixed-margin no-association null, the per-stratum count of
    unique-cut wins is hypergeometric. The first two conditional moments
    give the standard one-degree chi-square test. This is exploratory,
    not a pre-registered causal experiment.
    """
    from math import erfc, sqrt
    top = bottom = deviation = variance = 0.
    for row in per_player:
        a=row["unique_won"]
        b=row["unique_losses"]
        c=row["multiple_won"]
        d=row["multiple_losses"]
        n=a+b+c+d
        if n <= 1:
            raise ValueError("invalid stratum")
        top += a*d/n
        bottom += b*c/n
        expected = (a+b)*(a+c)/n
        conditional_var = (a+b)*(c+d)*(a+c)*(b+d)/(n*n*(n-1))
        deviation += a-expected
        variance += conditional_var
    if not (bottom > 0 and variance > 0):
        raise ValueError("degenerate stratified data")
    stat = deviation**2/variance
    return dict(mantel_haenszel_unique_vs_multiple_odds_ratio=top/bottom,
                cochran_mantel_haenszel_chisq=stat,
                chi_square_one_degree_two_sided_p=erfc(sqrt(stat/2)),
                caveat="Retrospective association conditional on original full hidden hands, not a legal policy or preregistered confirmatory effect.")


def report(archive=None):
    if archive is None:
        archive=json.loads(ARCHIVE.read_text())
    rows=[decode_block(r) for r in archive["H433"]]
    if len(rows)!=6 or len({(r["players"],r["start"]) for r in rows})!=6:
        raise AssertionError("six nonoverlapping original 300-deal cohorts required")
    results=[]
    for count in (4,5,6):
        blocks=[r for r in rows if r["players"]==count]
        s=pooled(blocks)
        s["blocks"]=blocks
        results.append(s)
    return results


if __name__=="__main__":
    rows=report()
    print(json.dumps({"per_player":rows,"stratified":stratified_conversion(rows)},indent=2,sort_keys=True))
