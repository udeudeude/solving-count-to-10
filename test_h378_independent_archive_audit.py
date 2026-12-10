import unittest
from h378_independent_archive_audit import audit
class H378ArchiveSkeptic(unittest.TestCase):
    def test_all_1800_legal_complete_game_flags_and_exact_stats(self):
        d=audit()
        self.assertEqual(d,{
            4:dict(champion=448,best=422,hindsight_union=422),
            5:dict(champion=318,best=203,hindsight_union=209),
            6:dict(champion=141,best=75,hindsight_union=76)})
if __name__=="__main__":
    unittest.main()
