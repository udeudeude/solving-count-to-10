import json
import unittest
from copy import deepcopy
from h397_independent_archive import ARCHIVE,verify

class H397IndependentAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source=json.loads(ARCHIVE.read_text())
    def test_actual_original_recalculation(self):
        self.assertEqual(verify(self.source)["h394"]["H394_rescues"],16)
    def test_bit_tampering_detected(self):
        bad=deepcopy(self.source)
        b=bad["h391"][0]
        bits=b["bitpacked_lsb"]["window_changed"]
        b["bitpacked_lsb"]["window_changed"]=("01" if bits[:2]!="01" else "00")+bits[2:]
        with self.assertRaises(AssertionError): verify(bad)
    def test_counter_tampering_detected(self):
        bad=deepcopy(self.source)
        bad["h391"][0]["verified_counts"]["window_forced"]+=1
        with self.assertRaises(AssertionError):verify(bad)
    def test_shadow_winner_tampering_detected(self):
        bad=deepcopy(self.source)
        h=bad["h394"][0]["flags_hex"]["H394"]
        bad["h394"][0]["flags_hex"]["H394"]=("00" if h[:2]!="00" else "01")+h[2:]
        with self.assertRaises(AssertionError):verify(bad)

if __name__=="__main__": unittest.main()
