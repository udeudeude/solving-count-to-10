"""Independent original archive and Fisher arithmetic checks for H439."""
import unittest
from copy import deepcopy
from h439_cut_diversity_conversion import (
    ARCHIVE, decode, decode_block, fisher_exact_twosided, pooled, report, stratified_conversion)
import json

class H439Tests(unittest.TestCase):
    def test_matched_exact_counts_across_all_original_deals(self):
        rows=report()
        expected={
            4:(451,515,48,35,308,257,10.5248918,0.10359616340843018),
            5:(320,402,139,93,220,184,16.7298888,0.00029622029544684443),
            6:(147,258,59,28,190,110,10.4371097,0.17856713528891693)}
        for r in rows:
            c,o,u,uw,m,mw,d,p=expected[r["players"]]
            self.assertEqual((r["champion"],r["oracle"],r["unique_total"],
                              r["unique_won"],r["multiple_total"],
                              r["multiple_won"]),(c,o,u,uw,m,mw))
            self.assertAlmostEqual(r["multiple_minus_unique_pp"],d,places=4)
            self.assertAlmostEqual(r["fisher_exact_two_sided_p"],p,places=12)

    def test_two_independent_five_blocks_show_same_direction(self):
        rows=report()
        r=next(x for x in rows if x["players"]==5)
        self.assertEqual([(x["unique_won"],x["unique_total"],
                           x["multiple_won"],x["multiple_total"])
                          for x in r["blocks"]],[(47,72,84,104),(46,67,100,116)])
        self.assertTrue(all(x["unique_won"]/x["unique_total"] <
                            x["multiple_won"]/x["multiple_total"]
                            for x in r["blocks"]))

    def test_exact_hypergeom_symmetric_and_known_simple(self):
        self.assertAlmostEqual(fisher_exact_twosided(93,46,184,36),
                               0.00029622029544684443,places=12)
        self.assertAlmostEqual(fisher_exact_twosided(184,36,93,46),
                               0.00029622029544684443,places=12)
        self.assertEqual(fisher_exact_twosided(1,1,1,1),1.)
        with self.assertRaises(ValueError):
            fisher_exact_twosided(-1,2,3,4)

    def test_count_stratified_posthoc_association(self):
        summary=stratified_conversion(report())
        self.assertAlmostEqual(
            summary["mantel_haenszel_unique_vs_multiple_odds_ratio"],
            0.5001677814687574, places=12)
        self.assertAlmostEqual(summary["cochran_mantel_haenszel_chisq"],
                               16.80443620462161, places=10)
        self.assertAlmostEqual(summary["chi_square_one_degree_two_sided_p"],
                               4.1436322655783054e-05, places=12)

    def test_tamper_detections(self):
        archive=json.loads(ARCHIVE.read_text())
        bad=deepcopy(archive)
        bad["H433"][0]["flags_hex"]["champion"]="02"+bad["H433"][0]["flags_hex"]["champion"][2:]
        with self.assertRaises(ValueError):
            report(bad)
        bad=deepcopy(archive)
        bad["H433"][0]["flags_hex"]["oracle"]="00"*300
        with self.assertRaises(AssertionError):
            report(bad)
        with self.assertRaises(ValueError):
            decode("01",300)


if __name__=="__main__":
    unittest.main()
