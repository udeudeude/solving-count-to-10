"""H621 skeptical independent brute force against factorized public-router bound."""
import json
import unittest
from itertools import product
from pathlib import Path

from h620_public_history_router import ARMS
from h621_exact_public_routing_envelope import exact_envelope, brute_force_small


class H621Tests(unittest.TestCase):
    def test_factorization_matches_exhaustive_small_unusual_payoff_tables(self):
        arms = ("champion", "one", "two")
        rows = [
            {"champion":4,"one":1,"two":8},
            {"champion":3,"one":7,"two":3},
            {"champion":8,"one":8,"two":2},
        ]
        self.assertEqual(brute_force_small(rows,arms),23)
        self.assertEqual(sum(max(x.values()) for x in rows),23)

    def test_empty_and_tied_buckets_do_not_create_artificial_gain(self):
        rows = [{"champion":5,"alt":5}, {"champion":0,"alt":0}]
        self.assertEqual(brute_force_small(rows,("champion","alt")),5)

    def test_all_actual_training_source_partitions_match_full_enumeration(self):
        for n,filename in ((4,"FOUR"),(5,"FIVE"),(6,"SIX")):
            path=Path("H620_CAPTURED_ORIGINAL_"+filename+".json")
            if not path.exists():
                continue
            archive=json.loads(path.read_text())
            result=exact_envelope(n,archive)
            self.assertEqual(result["players"],n)
            bucket=archive["extracted_unmodified"]["training"]["buckets"]
            groups=[{a:v["scores"][a]["wins"] for a in ARMS[n]}
                    for k,v in bucket.items() if k != "None"]
            # All absent public keys have identically zero effect. Enumerate
            # every possible choice for each *observed* public bucket.
            self.assertEqual(
                result["public_bucket_oracle_wins"],
                archive["extracted_unmodified"]["training"]["buckets"]
                    .get("None",{"scores":{"champion":{"wins":0}}})
                    ["scores"]["champion"]["wins"]
                +brute_force_small(groups, ARMS[n]))
            self.assertEqual(result["total_possible_six_key_maps"],
                             len(ARMS[n])**6)

    def test_exact_known_source_four_five(self):
        for n,filename,expected in ((4,"FOUR",0),(5,"FIVE",1)):
            archive=json.loads(Path("H620_CAPTURED_ORIGINAL_"+filename+
                                    ".json").read_text())
            result=exact_envelope(n,archive)
            self.assertEqual(result["in_sample_gain"],expected)
            self.assertGreaterEqual(result["public_bucket_oracle_wins"],
                                    result["champion_wins"])
            self.assertEqual(result["eligible_games"], {4:36,5:76}[n])
            self.assertEqual(result["immutable_ineligible_champion_losses"],
                             {4:17,5:172}[n])
            self.assertLessEqual(result["public_bucket_oracle_wins"],
                                 result["unrealistic_all_eligible_rescued_ceiling"])


if __name__=="__main__":
    unittest.main()
