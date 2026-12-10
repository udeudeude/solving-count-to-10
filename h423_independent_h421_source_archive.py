"""H423 independent source-byte auditor for frozen H421 original physical jobs.

Does not invoke H421's policy, compare(), oracle or outcome generator.
The six original job stdout JSON records are archived verbatim in H423 JSON.
This is deliberately an independent arithmetical and tamper gate, not a
second simulation or substitute for source independent physical replay.
"""
import copy, json, math, unittest
from collections import Counter
from math import comb
from pathlib import Path

ARCHIVE=Path(__file__).with_name("H423_VERIFIED_H421_ORIGINAL_RECORDS.json")
STARTS={4:(20405840000,20405841000),
        5:(20405850000,20405851000),
        6:(20405860000,20405861000)}
FIELDS=("champion","pull","oracle","post","single")

def flags(record):
    if set(record["flags_hex"])!=set(FIELDS):
        raise AssertionError("missing original byte field")
    out={}
    for name in FIELDS:
        b=bytes.fromhex(record["flags_hex"][name])
        if len(b)!=300 or not set(b).issubset({0,1}):
            raise AssertionError("corrupt original source outcome byte")
        out[name]=b
    return out

def audit(record):
    n=record["players"]
    start=record["start"]
    if n not in STARTS or start not in STARTS[n] or record["games"]!=300:
        raise AssertionError("wrong or duplicate cohort")
    if record.get("experiment")!="H421" or not record.get("all_original_deals_independently_replayed"):
        raise AssertionError("unverified source")
    ff=flags(record)
    if any(not(c<=p<=o) for c,p,o in zip(ff["champion"],ff["post"],ff["oracle"])):
        raise AssertionError("oracle sandwich false")
    if any(s and (c or not o) for s,c,o in
           zip(ff["single"],ff["champion"],ff["oracle"])):
        raise AssertionError("invalid single-seat witness")
    if n!=4 and ff["post"]!=ff["champion"]:
        raise AssertionError("FIVE/SIX last row is physically mandatory")
    stats=record["counts"]
    expected={"games":300,
       "champion_wins":sum(ff["champion"]),
       "pull_wins":sum(ff["pull"]),
       "oracle_before_cut":sum(ff["oracle"]),
       "oracle_after_champion_penult":sum(ff["post"]),
       "one_seat_recoverable_losses":sum(ff["single"]),
       "physically_recoverable_losses":sum(int(o and not c) for c,o in
                                               zip(ff["champion"],ff["oracle"]))}
    for k,v in expected.items():
        if stats.get(k,0)!=v:
            raise AssertionError("source count mismatch "+k)
    if stats.get("unique_pivotal_seat_cases",0)+stats.get("multiple_pivotal_seat_cases",0)!=sum(ff["single"]):
        raise AssertionError("pivotal-seat multiplicity mismatch")
    total=stats["winning_one_seat_flip_actions"]
    for k in ("last_target_flips","monopoly_flips","time_forced_flips"):
        if not 0<=stats.get(k,0)<=total:
            raise AssertionError("impossible certificate/action count")
    if stats["flips_to_higher"]+stats["flips_to_lower"]!=total:
        raise AssertionError("directional action accounting mismatch")
    if sum(stats.get("pivots_seat_"+str(s),0) for s in range(n))!=total:
        raise AssertionError("seat action accounting mismatch")
    rescues=sum(bool(a and not b) for a,b in zip(ff["pull"],ff["champion"]))
    losses=sum(bool(b and not a) for a,b in zip(ff["pull"],ff["champion"]))
    m=rescues+losses
    p=1. if m==0 else min(1., 2*sum(comb(m,k) for k in
                                      range(min(rescues,losses)+1))/2**m)
    delta=100*(rescues-losses)/300
    var=m/300-(delta/100)**2
    half=196*max(0.,var/299)**.5
    paired=record["paired"]
    for field,actual in (("rescues",rescues),("regressions",losses),
                        ("delta_pp",delta),("approx_half95_pp",half),
                        ("exact_two_sided_p",p)):
        if not math.isclose(paired[field],actual,rel_tol=1e-10,abs_tol=1e-10):
            raise AssertionError("paired-statistical mismatch "+field)
    for key,val in record["first_witnesses"].items():
        if isinstance(val,int) and not start<=val<start+300:
            raise AssertionError("witness seed outside cohort")
        if isinstance(val,dict) and not start<=val["seed"]<start+300:
            raise AssertionError("witness seed outside cohort")
    return expected

def complete_archive(payload):
    records=payload["original_source_records"]
    if len(records)!=6:
        raise AssertionError("not all SIX source jobs")
    if {(r["players"],r["start"]) for r in records}!={
        (n,s) for n,starts in STARTS.items() for s in starts}:
        raise AssertionError("duplicate/missing original cohort")
    if payload["original_run_id"]!=48603449042:
        raise AssertionError("different source provenance")
    for r in records:
        audit(r)
    return True

class H423IndependentAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original=json.loads(ARCHIVE.read_text())
    def test_exact_original_source_all_six(self):
        self.assertTrue(complete_archive(self.original))
    def test_skeptical_flip_one_winner_byte(self):
        bad=copy.deepcopy(self.original)
        r=bad["original_source_records"][0]
        b=bytearray.fromhex(r["flags_hex"]["pull"]);b[0]^=1
        r["flags_hex"]["pull"]=b.hex()
        with self.assertRaises(AssertionError):complete_archive(bad)
    def test_skeptical_mutate_p(self):
        bad=copy.deepcopy(self.original)
        bad["original_source_records"][1]["paired"]["exact_two_sided_p"]=.111111111
        with self.assertRaises(AssertionError):complete_archive(bad)
    def test_skeptical_mutate_oracle(self):
        bad=copy.deepcopy(self.original)
        bad["original_source_records"][2]["counts"]["oracle_before_cut"]+=1
        with self.assertRaises(AssertionError):complete_archive(bad)
    def test_skeptical_mutate_physical_replay_claim(self):
        bad=copy.deepcopy(self.original)
        bad["original_source_records"][3]["all_original_deals_independently_replayed"]=False
        with self.assertRaises(AssertionError):complete_archive(bad)
    def test_skeptical_duplicate_seed_block(self):
        bad=copy.deepcopy(self.original)
        bad["original_source_records"][4]["start"]=bad["original_source_records"][5]["start"]
        with self.assertRaises(AssertionError):complete_archive(bad)

if __name__=="__main__":
    unittest.main()
