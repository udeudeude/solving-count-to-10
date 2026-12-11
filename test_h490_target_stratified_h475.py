"""H490 skeptical target stratification on previously H476-verified literal archive."""
import unittest
from collections import Counter
from h490_target_stratified_h475 import study, load_record
from h475_endgame_hamming_census import STARTS


class H490Tests(unittest.TestCase):
    def test_all_six_original_archive_references_and_small_physical_replays(self):
        for n in (4,5,6):
            for start in STARTS[n]:
                row=load_record(n,start)
                self.assertEqual(row["games"],300)
                self.assertEqual(row["players"],n)
                out=study(n,start,2)
                self.assertEqual(out["counts"]["all_games"],2)
                self.assertEqual(sum(x.get("seen",0) for x in
                                     out["by_public_target"].values())+
                                 out["counts"].get("early_wins",0),2)
                self.assertTrue(out["archive_exact_winner_bits_verified"])
                for r in out["by_public_target"].values():
                    self.assertEqual(r.get("oracle_wins",0),
                        r.get("champion_wins",0)+r.get("repairable_losses",0))
                    self.assertEqual(r.get("seen",0),
                        r.get("champion_wins",0)+r.get("champion_losses",0))
                    self.assertEqual(r.get("champion_losses",0),
                        r.get("repairable_losses",0)+r.get("irreparable_losses",0))

    def test_archive_source_referenced_is_complete(self):
        for n in (4,5,6):
            for start in STARTS[n]:
                rec=load_record(n,start)
                for k in ("champion","oracle","one_flip","two_flips"):
                    self.assertEqual(len(bytes.fromhex(rec["flags_hex"][k])),300)

    def test_invalid_blocks_refused(self):
        with self.assertRaises(ValueError):
            study(3,20408230000,2)
        with self.assertRaises(ValueError):
            study(5,12345,2)
        with self.assertRaises(ValueError):
            study(6,STARTS[6][0],301)


if __name__=="__main__":
    unittest.main()
