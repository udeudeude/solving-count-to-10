"""H435 source-independent skeptical record and deliberate tamper tests."""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from h435_independent_temporal_archive import (
    audit,load,validate_h433,validate_h434,paired,ARCHIVE
)


class H435ArchiveAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a,cls.b=load()

    def test_all_original_byte_and_exact_paired_arithmetic(self):
        self.assertTrue(audit(physical=False))

    def test_independent_original_deck_replays_and_cut_geometry(self):
        self.assertTrue(audit(physical=True))

    def test_one_winner_byte_tamper_rejected(self):
        e=copy.deepcopy(self.b[0])
        key="pair"
        h=e["flags_hex"][key]
        e["flags_hex"][key]=("01" if h[:2]=="00" else "00")+h[2:]
        with self.assertRaises(AssertionError):
            validate_h434(e)

    def test_cut_byte_or_multiplicity_tamper_rejected(self):
        e=copy.deepcopy(self.a[0])
        raw=e["absolute_cut_mask_u16_hex"]
        e["absolute_cut_mask_u16_hex"]="0000"+raw[4:]
        # Regardless of whether first cut mask is zero, corruption of
        # the category claimed for that deal MUST be rejected.
        if raw[:4]=="0000":
            e["flags_hex"]["unique_cut"]="01"+e["flags_hex"]["unique_cut"][2:]
        with self.assertRaises(AssertionError):
            validate_h433(e)

    def test_exact_paired_probability_tamper_rejected(self):
        e=copy.deepcopy(self.b[0])
        e["paired"]["reserve"]["exact_two_sided_p"]=0.123456
        with self.assertRaises(AssertionError):
            validate_h434(e)


if __name__=="__main__":unittest.main()
