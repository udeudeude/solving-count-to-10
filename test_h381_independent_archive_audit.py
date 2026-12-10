"""Skeptical independent H381 source archive reproducibility and mutation test."""
import json
import tempfile
import unittest
from pathlib import Path
from h381_independent_archive_audit import SOURCE, audit

class H381IndependentAudit(unittest.TestCase):
    def test_original_source_and_all_500_per_deal_recomputed(self):
        self.assertEqual(audit(), {
            "wins":{"H196":106,"obsolete_only":114,"resource_reroute":111},
            "extinct":{"obsolete_only":271,"resource_reroute":227},
            "capped":{"obsolete_only":47,"resource_reroute":53},
            "physically_possible":{"obsolete_only":224,"resource_reroute":234}})

    def test_archive_bit_flip_is_rejected(self):
        obj=json.loads(SOURCE.read_text(encoding="utf8"))
        one=json.loads(obj["raw_original_stdout_records"][0]["stdout_json"])
        original=one["classification"]["obsolete_only"]["extinct"]["flags_hex"]
        one["classification"]["obsolete_only"]["extinct"]["flags_hex"]="02"+original[2:]
        obj["raw_original_stdout_records"][0]["stdout_json"]=json.dumps(one)
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"tampered.json"
            path.write_text(json.dumps(obj),encoding="utf8")
            with self.assertRaises(AssertionError):
                audit(path)

if __name__=="__main__":
    unittest.main()
