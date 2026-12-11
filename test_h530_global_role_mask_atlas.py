"""H530 independent Python mathematical reconciliation of complete C++ atlas."""
import re
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path
import unittest
from h528_role_multiplex_exact import enumerate_seat_multinomial

EXPECTED={
 4:{"classes":1296,"safe":(1,6,0,6),"global":(5,6,0,7),
    "safe_success":Fraction(67789,286143),"global_success":Fraction(195497,822250),
    "global_death":Fraction(61943,35767875)},
 5:{"classes":792,"safe":(1,1,2,4,6),"global":(0,4,6,7,7),
    "safe_success":Fraction(21536,110055),"global_success":Fraction(4930787,23111550),
    "global_death":Fraction(3942,145145)},
 6:{"classes":1716,"safe":(1,1,2,2,4,4),"global":(0,0,4,6,7,7),
    "safe_success":Fraction(4539013,24036012),"global_success":Fraction(1043815,5341336),
    "global_death":Fraction(622267,24036012)}
}
class H530Tests(unittest.TestCase):
    def test_cpp_exhaustion_plus_two_independent_python_checks(self):
        with tempfile.TemporaryDirectory() as folder:
            exe=str(Path(folder)/"roleatlas")
            subprocess.run(["g++","-O3","-std=c++17","-o",exe,
                            "h530_global_role_mask_atlas.cpp"],check=True)
            output=subprocess.check_output([exe],text=True)
        sections=output.split("NUM_CLASSES=")[1:]
        self.assertEqual(len(sections),3)
        denominator=24036012000
        for n,section in zip((4,5,6),sections):
            exp=EXPECTED[n]
            self.assertTrue(section.startswith(str(exp["classes"])+" "),section[:180])
            found={}
            for kind in ("global_prefix_best","global_zero_low_death_best"):
                pattern=rf"count={n} {kind} roles=([0-7,]+) success=(\d+)/24036012000=.*? death=(\d+)/24036012000="
                match=re.search(pattern,section)
                self.assertIsNotNone(match,(n,kind,section[:500]))
                chart=tuple(map(int,match.group(1).split(",")))
                success=Fraction(int(match.group(2)),denominator)
                death=Fraction(int(match.group(3)),denominator)
                found[kind]=(chart,success,death)
                py=enumerate_seat_multinomial(n,chart)
                self.assertEqual((py[1],py[2]),(success,death))
            self.assertEqual(found["global_zero_low_death_best"][0],exp["safe"])
            self.assertEqual(found["global_zero_low_death_best"][1],exp["safe_success"])
            self.assertEqual(found["global_zero_low_death_best"][2],0)
            self.assertEqual(found["global_prefix_best"][0],exp["global"])
            self.assertEqual(found["global_prefix_best"][1],exp["global_success"])
            self.assertEqual(found["global_prefix_best"][2],exp["global_death"])
if __name__=="__main__":
    unittest.main()
