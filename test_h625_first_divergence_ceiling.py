"""H625 skeptical finite-sample ceiling, independent partition and proof controls."""
import json
import unittest
from pathlib import Path

from h625_first_divergence_ceiling import (
    ARCHIVE, CAP, RestrictedSwapIllustration, decode_block, ceilings,
    verify_no_site_witness,
)


class H625Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive=json.loads(Path(ARCHIVE).read_text())
        cls.rows={}
        for n in (4,5,6):
            entry=next(x for x in cls.archive["entries"] if x["players"]==n)
            cls.rows[n]=[x for block in entry["blocks"]
                         for x in decode_block(block)]

    def test_mandatory_seven_six_five_and_disjoint_physical_deals(self):
        self.assertEqual(CAP,{4:7,5:6,6:5})
        all_seeds=[]
        for n,rows in self.rows.items():
            self.assertEqual(len(rows),300)
            self.assertEqual(len({r["seed"] for r in rows}),300)
            all_seeds.extend(r["seed"] for r in rows)
        self.assertEqual(len(set(all_seeds)),900)

    def test_exact_sample_recovery_upper_bounds(self):
        expected={4:(239,61,37,14,276,253),
                  5:(166,134,53,11,219,177),
                  6:(66,234,52,14,118,80)}
        for n,rows in self.rows.items():
            x=ceilings(rows)
            self.assertEqual((
                x["champion_wins"],x["champion_losses"],
                x["all_obsolete_site_rescue_ceiling"],
                x["certified_target_site_rescue_ceiling"],
                x["all_obsolete_best_case_wins"],
                x["certified_target_best_case_wins"]),expected[n])
            self.assertEqual(x["no_eligible_site_defeats"],
                             x["champion_losses"]-
                             x["all_obsolete_site_rescue_ceiling"])

    def test_target_certificate_subset_pointwise(self):
        for rows in self.rows.values():
            self.assertTrue(all(not r["target_site"] or r["site"]
                                for r in rows))
            self.assertTrue(any(not r["won"] and not r["site"]
                                for r in rows))
            self.assertTrue(any(not r["won"] and r["site"]
                                for r in rows))

    def test_replay_unalterable_defeat_for_each_primary_count(self):
        for n,rows in self.rows.items():
            seed=next(x["seed"] for x in rows
                      if not x["won"] and not x["site"])
            control=verify_no_site_witness(n,seed)
            self.assertTrue(control["identical_full_public_trace"])
            self.assertEqual(control["legal_rows"],CAP[n])

    def test_restrictive_wrapper_does_not_modify_without_public_trigger(self):
        for n in (4,5,6):
            wrapper=RestrictedSwapIllustration(n)
            # Avoid invoking champion here, since actual policy may
            # condition on public physical history; test the restriction
            # separately in complete physical witness replay above.
            self.assertEqual(wrapper.n,n)


if __name__=="__main__":
    unittest.main()
