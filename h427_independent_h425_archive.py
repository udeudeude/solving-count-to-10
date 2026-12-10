"""H427 independent archive verifier for H425 original 30-card pair-interference census.

Rejects cross-count, mismatched binary flags, impossible aggregate statistics,
duplicate cohorts, and invalid original-deck interaction witnesses. This file
never calls a real playable strategy or loads an opponent hand as policy input.
"""
import copy
import json
import unittest
from collections import Counter
from pathlib import Path

from h425_rescuer_interference_standard import STARTS, independent_tail
from h421_pivotality_census_standard import tail_win

ARCHIVE = Path(__file__).with_name("H427_VERIFIED_H425_ORIGINAL_RECORDS.json")
FIELDS = ("champion","oracle","one_seat","multi_rescuer",
          "interference","distinct_interference","terminal_only")

def check_witness(rec, witness):
    n=rec["players"]
    assert witness["players"]==n
    seed=witness["seed"]
    assert rec["start"]<=seed<rec["start"]+rec["games"]
    original=witness["original"]
    assert len(original)==n
    counts=Counter(v for h in original for v in h)
    assert counts == Counter({r:3 for r in range(1,11)})
    assert tuple(map(len,original)) == ({4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[n])
    state=[list(h) for h in original]
    target=1
    for before,moves,after in witness["prefix"]:
        assert before==target
        assert [seat for seat,_ in moves] == list(range(n))
        cards=[]
        for seat,value in moves:
            assert value in state[seat]
            state[seat].remove(value)
            cards.append(value)
        c=Counter(cards)
        while target<=10 and c[target]==1:target+=1
        assert target==after
    assert target==witness["target"]
    assert state==witness["remaining"]
    incumbent=witness["incumbent"]
    a,b=witness["seats"]
    va,vb=witness["individually_winning"]
    assert 0<=a<b<n and va!=incumbent[a] and vb!=incumbent[b]
    original_action=tuple(incumbent)
    fa=list(original_action);fa[a]=va
    fb=list(original_action);fb[b]=vb
    both=list(original_action);both[a]=va;both[b]=vb
    assert both==witness["combined"]
    for f,expected in ((original_action,False),(fa,True),(fb,True),(both,False)):
        assert independent_tail(n,target,state,f)==expected
        assert tail_win(n,target,state,f)==expected
    assert (va==vb)==witness["same_rank"]
    return True

def check_record(rec):
    n=rec["players"];size=rec["games"];start=rec["start"]
    assert n in STARTS and start in STARTS[n] and size==300
    assert rec["experiment"]=="H425"
    assert rec["frozen_primary_original_decks"] is True
    assert rec["replay_all_champion_games"] is True
    assert rec["independently_crosschecked_all_joint_actions"] is True
    fl={}
    for name in FIELDS:
        raw=bytes.fromhex(rec["flags_hex"][name])
        assert len(raw)==size and set(raw).issubset({0,1})
        fl[name]=raw
    for a,b in zip(fl["champion"],fl["oracle"]):assert a<=b
    for a,b in zip(fl["one_seat"],fl["multi_rescuer"]):assert a>=b
    for a,b in zip(fl["multi_rescuer"],fl["interference"]):assert a>=b
    for a,b in zip(fl["interference"],fl["distinct_interference"]):assert a>=b
    c=rec["counts"]
    pairs=lambda k:c.get("pair_"+k,0)
    assert c["games"]==size
    assert c["champion_wins"]==sum(fl["champion"])
    assert c["oracle_possible"]==sum(fl["oracle"])
    assert c["one_seat_rescuable_losses"]==sum(fl["one_seat"])
    assert c["multi_rescuer_losses"]==sum(fl["multi_rescuer"])
    assert c["interference_games"]==sum(fl["interference"])
    assert c["distinct_interference_games"]==sum(fl["distinct_interference"])
    assert c["terminal_only_losing"]==sum(fl["terminal_only"])
    for a,b in zip(fl["terminal_only"],fl["one_seat"]):assert a+b<=1
    assert c["champion_wins"]+c["impossible_losses"]+c["terminal_only_losing"]+c["one_seat_rescuable_losses"]+c["two_plus_only_losses"]==size
    assert pairs("trials")==pairs("compatible")+pairs("interference")
    assert pairs("compatible")==pairs("same_rank_compatible")+pairs("distinct_rank_compatible")
    assert pairs("interference")==pairs("same_rank_interference")+pairs("distinct_rank_interference")
    assert pairs("trials")>=pairs("interference")>=c["interference_games"]
    assert pairs("trials")>=c["multi_rescuer_losses"]
    if c["interference_games"]:
        assert check_witness(rec,rec["first_interference_witness"])
    else:
        assert rec["first_interference_witness"] is None
    return True

def check_archive(data):
    assert data["original_run_id"]>0
    records=data["original_source_records"]
    assert len(records)==6
    seen=set();pooled={n:Counter() for n in STARTS}
    for rec in records:
        assert check_record(rec)
        key=rec["players"],rec["start"]
        assert key not in seen
        seen.add(key)
        for k,v in rec["counts"].items():
            pooled[rec["players"]][k]+=v
    assert seen=={(n,start) for n,starts in STARTS.items() for start in starts}
    return {str(n):dict(x) for n,x in pooled.items()}

class Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(ARCHIVE.read_text())
    def test_all_source_archive_records(self):
        pooled=check_archive(self.data)
        print("H427_POOLED_VERIFIED "+json.dumps(pooled,sort_keys=True))
    def test_tamper_one_winner_byte(self):
        d=copy.deepcopy(self.data)
        s=d["original_source_records"][0]["flags_hex"]["champion"]
        d["original_source_records"][0]["flags_hex"]["champion"]=("01" if s[:2]=="00" else "00")+s[2:]
        with self.assertRaises(AssertionError):check_archive(d)
    def test_tamper_one_distinct_interference_bit(self):
        d=copy.deepcopy(self.data)
        s=d["original_source_records"][0]["flags_hex"]["distinct_interference"]
        d["original_source_records"][0]["flags_hex"]["distinct_interference"]=("01" if s[:2]=="00" else "00")+s[2:]
        with self.assertRaises(AssertionError):check_archive(d)
    def test_tamper_aggregate(self):
        d=copy.deepcopy(self.data)
        d["original_source_records"][0]["counts"]["pair_trials"]+=1
        with self.assertRaises(AssertionError):check_archive(d)
    def test_tamper_duplicate_cohort(self):
        d=copy.deepcopy(self.data)
        d["original_source_records"][1]=copy.deepcopy(d["original_source_records"][0])
        with self.assertRaises(AssertionError):check_archive(d)

if __name__=="__main__":
    unittest.main()
