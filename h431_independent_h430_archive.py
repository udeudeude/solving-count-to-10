"""H431 independent source archive and adversarial tests for H430 physical game comparisons.

The original deal and winner flags are not inferred from reported totals.
Archive stores the *literal* completed GitHub source records. This audit
checks cohort identity, all 600 paired flags per count, exact matched
probabilities, source replay attestation, and adversarial byte mutation.
"""
import copy
import json
import math
import unittest
from pathlib import Path

ARCHIVE = Path(__file__).with_name("H431_VERIFIED_H430_ORIGINAL_RECORDS.json")
STARTS={4:(20406140000,20406141000),
        5:(20406150000,20406151000),
        6:(20406160000,20406161000)}
FIELDS=("champion","public_nominee","changed")

def paired(a,b):
    n=len(a)
    rescues=sum(x and not y for x,y in zip(a,b))
    regress=sum(y and not x for x,y in zip(a,b))
    m=rescues+regress
    p=1.0 if m==0 else min(1.0,2*sum(math.comb(m,k) for k in range(min(rescues,regress)+1))/2**m)
    d=(rescues-regress)/n
    half=(196*max(0.,((rescues+regress)/n-d*d)/(n-1))**.5) if n>1 else 0.
    return dict(rescues=rescues,regressions=regress,
        exact_two_sided_p=p,delta_percentage_points=100*d,
        approx_half95_percentage_points=half)

def record(x):
    n=x["players"];start=x["start"];games=x["games"]
    assert x["experiment"]=="H430" and n in STARTS and start in STARTS[n]
    assert games==300 and x["all_original_physical_games_independently_replayed"] is True
    b={}
    for name in FIELDS:
        raw=bytes.fromhex(x["flags_hex"][name])
        assert len(raw)==300 and set(raw).issubset({0,1})
        b[name]=raw
    assert sum(b["champion"])==x["counts"]["champion_wins"]
    assert sum(b["public_nominee"])==x["counts"]["public_nominee_wins"]
    assert sum(b["changed"])==x["counts"]["changed_public_deals"]
    for a,c,h in zip(b["public_nominee"],b["champion"],b["changed"]):
        assert (a!=c)<=h
    assert x["paired"]==paired(b["public_nominee"],b["champion"])
    witnesses=x["witnesses"]
    for kind,flag in (("first_rescue","rescues"),("first_regression","regressions")):
        if flag in x["paired"] and x["paired"][flag]>0:
            seed=witnesses[kind]
            i=seed-start
            assert 0<=i<300
            if kind=="first_rescue":
                assert b["public_nominee"][i]==1 and b["champion"][i]==0
            else:
                assert b["public_nominee"][i]==0 and b["champion"][i]==1
        else:
            assert kind not in witnesses
    if x["counts"]["changed_public_deals"]:
        i=witnesses["first_changed"]-start
        assert 0<=i<300 and b["changed"][i]
    else:
        assert "first_changed" not in witnesses
    return True

def archive(data):
    assert data["original_run_id"]>0
    records=data["original_source_records"]
    assert len(records)==6
    seen=set()
    pooled={4:{"champion":bytearray(),"new":bytearray()},
            5:{"champion":bytearray(),"new":bytearray()},
            6:{"champion":bytearray(),"new":bytearray()}}
    for x in sorted(records,key=lambda x:(x["players"],x["start"])):
        assert record(x)
        key=x["players"],x["start"]
        assert key not in seen
        seen.add(key)
        pooled[key[0]]["champion"].extend(bytes.fromhex(x["flags_hex"]["champion"]))
        pooled[key[0]]["new"].extend(bytes.fromhex(x["flags_hex"]["public_nominee"]))
    assert seen=={(n,s) for n,starts in STARTS.items() for s in starts}
    result={}
    for n,d in pooled.items():
        assert len(d["champion"])==600==len(d["new"])
        result[str(n)]=dict(champion_wins=sum(d["champion"]),
                           nominee_wins=sum(d["new"]),
                           paired=paired(d["new"],d["champion"]))
    return result

class H431Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(ARCHIVE.read_text())
    def test_literal_archive(self):
        print("H431_VERIFIED_POOLED "+json.dumps(archive(self.data),sort_keys=True))
    def test_modify_one_winner_byte(self):
        d=copy.deepcopy(self.data)
        s=d["original_source_records"][0]["flags_hex"]["champion"]
        d["original_source_records"][0]["flags_hex"]["champion"]=("00" if s[:2]=="01" else "01")+s[2:]
        with self.assertRaises(AssertionError):archive(d)
    def test_modify_changed_byte(self):
        d=copy.deepcopy(self.data)
        s=d["original_source_records"][0]["flags_hex"]["changed"]
        d["original_source_records"][0]["flags_hex"]["changed"]=("00" if s[:2]=="01" else "01")+s[2:]
        with self.assertRaises(AssertionError):archive(d)
    def test_modify_probability(self):
        d=copy.deepcopy(self.data)
        d["original_source_records"][0]["paired"]["exact_two_sided_p"]=.111111111
        with self.assertRaises(AssertionError):archive(d)
    def test_duplicate_cohort(self):
        d=copy.deepcopy(self.data)
        d["original_source_records"][1]=copy.deepcopy(d["original_source_records"][0])
        with self.assertRaises(AssertionError):archive(d)
    def test_remove_replay_attestation(self):
        d=copy.deepcopy(self.data)
        d["original_source_records"][0]["all_original_physical_games_independently_replayed"]=False
        with self.assertRaises(AssertionError):archive(d)

if __name__=="__main__":
    unittest.main()
