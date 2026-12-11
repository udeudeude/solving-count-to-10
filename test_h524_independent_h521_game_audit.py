"""H524 independent tamper tests, frozen cohort check, true own-hand replay."""
import copy
import unittest
from h524_independent_h521_game_audit import (
    STARTS,MODES,get_archive,decode_archive,fresh_original_deal,
    independent_game,probability)
from standard_champions import champion_standard

class H524AuditTests(unittest.TestCase):
    def test_exact_source_flags_and_literal_physical_deck(self):
        archive=get_archive()
        self.assertEqual(tuple(archive),STARTS)
        for start in STARTS:
            self.assertEqual(sum(map(len,fresh_original_deal(start))),30)
            from collections import Counter
            cards=fresh_original_deal(start)
            self.assertEqual(tuple(map(len,cards)),(5,)*6)
            self.assertEqual(Counter(v for hand in cards for v in hand),
                             Counter({v:3 for v in range(1,11)}))
        for seed in (STARTS[0],STARTS[1]):
            won,hist=independent_game(seed,champion_standard(6))
            row=archive[STARTS[0] if seed==STARTS[0] else STARTS[1]]
            self.assertEqual(won,bytes.fromhex(row["flags_hex"]["H196"])[0])
            self.assertTrue(won or len(hist)==5)
            self.assertEqual(tuple(s for s,_ in hist[0][1]),tuple(range(6)))

    def test_independent_archive_tamper_rejected(self):
        original=get_archive()
        obj={"experiment":"H521","source_run_id":48836389636,
             "cohorts":[copy.deepcopy(original[k]) for k in STARTS]}
        self.assertEqual(set(decode_archive(obj)),set(STARTS))
        bad=copy.deepcopy(obj)
        old=bad["cohorts"][0]["flags_hex"]["H521"]
        bad["cohorts"][0]["flags_hex"]["H521"]=(
            ("01" if old[:2]=="00" else "00")+old[2:])
        with self.assertRaises(ValueError):
            decode_archive(bad)
        bad=copy.deepcopy(obj)
        bad["cohorts"][1]["start"]+=1
        with self.assertRaises(ValueError):
            decode_archive(bad)
        bad=copy.deepcopy(obj)
        bad["cohorts"][0]["flags_hex"]["H196"]="00"*299
        with self.assertRaises(ValueError):
            decode_archive(bad)
        bad=copy.deepcopy(obj)
        bad["cohorts"][0]["paired"]["H196"]["rescues"]+=1
        with self.assertRaises(ValueError):
            decode_archive(bad)

    def test_exact_p_two_sided_independent(self):
        self.assertEqual(probability(0,0),1.)
        self.assertEqual(probability(0,10),1/512)
        self.assertEqual(probability(4,4),1.)

if __name__=="__main__":
    unittest.main()
