"""Tamper tests for independent per-original-game source archive checks."""
import copy
import json
import unittest
from h399_independent_five_archive_audit import ARCHIVE,inspect

class H399Tests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(ARCHIVE.read_text())

    def test_all_original_source_flags(self):
        result=inspect(self.data)
        self.assertEqual(result["H396"]["wins"]["H396_bayes"],339)
        self.assertEqual(result["H398"]["wins"]["H398_shadow"],317)

    def test_modified_victory_flag_rejected(self):
        copydata=copy.deepcopy(self.data)
        d=copydata["cohorts"][0]["source_result"]["baseline"]
        a=bytearray.fromhex(d["flags_hex"])
        a[0]^=1
        d["flags_hex"]=a.hex()
        with self.assertRaises(AssertionError):inspect(copydata)

    def test_swapped_start_rejected(self):
        copydata=copy.deepcopy(self.data)
        copydata["cohorts"][0]["start"]+=1
        with self.assertRaises(AssertionError):inspect(copydata)

    def test_changed_regression_counter_rejected(self):
        copydata=copy.deepcopy(self.data)
        copydata["cohorts"][-1]["source_result"]["comparison"]["H398_shadow"]["regressions"]=1
        with self.assertRaises(AssertionError):inspect(copydata)

if __name__=="__main__":
    unittest.main()
