"""H622 independently check the original H620 SIX retrospective protocol."""
import json
import unittest
from collections import Counter
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h620_public_history_router import PublicHistoryRouter
from h622_h620_six_discordant_forensics import (
    ARCHIVE, one_witness, rank_exhaustion,
)


class H622Tests(unittest.TestCase):
    def archive(self):
        return json.loads(Path(ARCHIVE).read_text())["extracted_unmodified"]

    def test_public_extinction_ignores_rank_already_counted(self):
        rows=(
            (1,tuple(enumerate((1,6,7,8,9,10))),2),
            (2,tuple(enumerate((2,6,7,8,9,10))),3),
        )
        self.assertEqual(rank_exhaustion(rows),())
        fake=(3,tuple(enumerate((4,4,4,5,5,5))),3)
        # Every public rank has at most three real physical copies.\n        self.assertTrue(all(c <= 3 for c in Counter(\n            value for _before, plays, _after in rows+(fake,)\n            for _seat, value in plays).values()))\n        self.assertEqual(rank_exhaustion(rows+(fake,)),(4,5))

    def test_original_source_has_exact_five_discordances_and_frozen_route(self):
        a=self.archive()
        self.assertEqual(a["training"]["route"],
                         {"band1_source1":"source"})
        diffs=[]
        for block in a["evaluation"]:
            f={k:bytes.fromhex(v) for k,v in block["flags_hex"].items()}
            self.assertEqual(len(f["champion"]),150)
            self.assertEqual(len(f["router"]),150)
            self.assertEqual(sum(f["champion"]),block["champion_wins"])
            self.assertEqual(sum(f["router"]),block["router_wins"])
            diffs += [(block["start"]+i,int(old),int(new))
                      for i,(old,new) in enumerate(zip(f["champion"],f["router"]))
                      if old!=new]
        self.assertEqual(len(diffs),5)
        self.assertEqual(sum(new>old for seed,old,new in diffs),1)
        self.assertEqual(sum(old>new for seed,old,new in diffs),4)
        self.assertIn((20620060124,0,1),diffs)
        self.assertIn((20620060040,1,0),diffs)
        self.assertIn((20620160102,1,0),diffs)

    def test_source_chosen_rescue_and_regression_are_genuine_original(self):
        a=self.archive()
        masks=(a["masks"]["pooled"],tuple(a["masks"]["source"]))
        for seed,expected in ((20620060124,(False,True)),
                              (20620060040,(True,False)),
                              (20620160102,(True,False))):
            hands=deal(6,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(5,)*6)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))
            old,h0=play(hands,champion_standard(6),
                         Random(seed+10000000),trace=True)
            router=PublicHistoryRouter(6,a["training"]["route"],masks)
            new,h1=play(hands,router,Random(seed+10000000),trace=True)
            self.assertEqual((old,new),expected)
            self.assertEqual(router.selected(h0[:3]),"source")
            self.assertEqual(h0[:3],h1[:3])
            self.assertEqual(independent_replay(hands,h0)>10,old)
            self.assertEqual(independent_replay(hands,h1)>10,new)
            witness=one_witness(seed,hands,h0,h1,old,new,"source")
            self.assertTrue(witness["first_different_actions"])
            self.assertEqual(witness["first_different_round_one_based"],4)


if __name__=="__main__":
    unittest.main()
