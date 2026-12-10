"""H415: independent byte-by-byte archival audit of H414 original FIVE source.

Written separately from h414 policy: no import of its posterior, paired(),
or source cohort implementation. Mutation tests ensure source flags cannot
be silently edited without detection. The original engine has already been
independently replayed in BOTH H414 source jobs.
"""
import copy
import json
import math
import unittest
from pathlib import Path

ARCHIVE=Path(__file__).with_name("H415_VERIFIED_H414_ORIGINAL_RECORDS.json")
STARTS=(20405600000,20405610000)
N=300
NAMES=("H216","H396","H398","H414")


def exact_probability(rescues,regressions):
    n=rescues+regressions
    if not n:return 1.
    return min(1., 2*sum(math.comb(n,i) for i in
              range(min(rescues,regressions)+1))/2**n)


def discordance(candidate,control):
    if len(candidate)!=len(control) or not candidate:
        raise AssertionError("missing or nonpaired original flags")
    r=sum(a==1 and b==0 for a,b in zip(candidate,control))
    l=sum(a==0 and b==1 for a,b in zip(candidate,control))
    return dict(rescues=r,regressions=l,
                delta_pp=100*(r-l)/len(candidate),
                p_two_sided=exact_probability(r,l))


def check_record(record):
    if record["experiment"]!="H415_verified_H414_source":
        raise AssertionError("incorrect experiment")
    if len(record["cohorts"])!=2:
        raise AssertionError("must have exactly two independent development blocks")
    all_flags={k:[] for k in NAMES}
    all_changed=0
    for row,start in zip(record["cohorts"],STARTS):
        if (row["start"],row["games"],row["players"])!=(start,N,5):
            raise AssertionError("original cohort partition altered")
        if not row["all_arms_independently_replayed"]:
            raise AssertionError("original independent replay not completed")
        if set(row["flags_hex"])!=set(NAMES):
            raise AssertionError("source comparator arms altered")
        local={}
        for name in NAMES:
            try: flags=bytes.fromhex(row["flags_hex"][name])
            except ValueError as e: raise AssertionError("nonhex source flags") from e
            if len(flags)!=N or any(x not in (0,1) for x in flags):
                raise AssertionError("invalid independent original outcome bytes")
            if sum(flags)!=row["wins"][name]:
                raise AssertionError("source win totals disagree with bytes")
            local[name]=tuple(flags)
            all_flags[name].extend(flags)
        for name in ("H216","H396","H414"):
            recomputed=discordance(local[name],local["H398"])
            expected=row["paired_vs_H398"][name]
            for key in ("rescues","regressions","delta_pp"):
                src = "delta_pp" if key=="delta_pp" else key
                if not math.isclose(recomputed[key],expected[src],abs_tol=1e-12):
                    raise AssertionError(("cohort matched discrepancy",name,key))
            if not math.isclose(recomputed["p_two_sided"],
                                expected["exact_p_two_sided"],abs_tol=1e-12):
                raise AssertionError("source exact probability disagrees")
        against_old=discordance(local["H414"],local["H216"])
        assert against_old["regressions"]==0
        if (against_old["rescues"]!=row["H414_vs_H216"]["rescues"] or
            against_old["regressions"]!=row["H414_vs_H216"]["regressions"]):
            raise AssertionError("invalid old-champion safety evidence")
        all_changed+=row["mechanism"].get("changed_shadow_transcript",0)
        if all_changed>600:raise AssertionError("impossible changed games")
    pooled=record["pooled"]
    if pooled["games"]!=600:raise AssertionError("pooled seed count changed")
    for name in NAMES:
        if sum(all_flags[name])!=pooled["wins"][name]:
            raise AssertionError("pooled wins not source-derived")
    for name in ("H216","H396","H414"):
        actual=discordance(all_flags[name],all_flags["H398"])
        expected=pooled["paired_against_H398"][name]
        for key in ("rescues","regressions","delta_pp","p_two_sided"):
            if not math.isclose(actual[key],expected[key],abs_tol=1e-12):
                raise AssertionError(("pooled mismatch",name,key))
    old=discordance(all_flags["H414"],all_flags["H216"])
    if old["regressions"] or any(
            not math.isclose(old[key],pooled["H414_against_H216"][key],
                             abs_tol=1e-12)
            for key in ("rescues","regressions","p_two_sided")):
        raise AssertionError("old-world theorem or archive contradicted")
    if all_changed!=pooled["total_changed_H414_vs_H398"]:
        raise AssertionError("changed-transcript count altered")
    if any(a!=b for a,b in zip(all_flags["H414"],all_flags["H398"])):
        raise AssertionError("H414 should match H398 outcomes across these 600")
    return {"wins":{k:sum(v) for k,v in all_flags.items()},
            "versus_H398":discordance(all_flags["H414"],all_flags["H398"]),
            "changed_transcripts":all_changed,"H216_rescues":old["rescues"]}


class IndependentArchiveTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(ARCHIVE.read_text(encoding="utf-8"))

    def test_actual_source_archive(self):
        r=check_record(self.data)
        self.assertEqual(r["wins"],dict(H216=341,H396=348,H398=350,H414=350))
        self.assertEqual(r["changed_transcripts"],1)
        self.assertEqual(r["H216_rescues"],9)

    def test_tamper_single_outcome_byte_is_detected(self):
        d=copy.deepcopy(self.data)
        s=d["cohorts"][0]["flags_hex"]["H414"]
        d["cohorts"][0]["flags_hex"]["H414"]=("01" if s[:2]=="00" else "00")+s[2:]
        with self.assertRaises(AssertionError):check_record(d)

    def test_tamper_single_paired_stat_is_detected(self):
        d=copy.deepcopy(self.data)
        d["cohorts"][0]["paired_vs_H398"]["H414"]["rescues"]=1
        with self.assertRaises(AssertionError):check_record(d)

    def test_tamper_computational_cap_provenance(self):
        d=copy.deepcopy(self.data)
        d["cohorts"][1]["all_arms_independently_replayed"]=False
        with self.assertRaises(AssertionError):check_record(d)

    def test_tamper_pooled_count_is_detected(self):
        d=copy.deepcopy(self.data)
        d["pooled"]["wins"]["H414"]=351
        with self.assertRaises(AssertionError):check_record(d)


if __name__=="__main__":
    unittest.main(verbosity=2)
