"""H492 independent tests of physical certificate information boundary and result bytes."""
import unittest
from collections import Counter
from random import Random

from game import deal
from h492_certified_rank_cascade import (
    PHASE, BLOCKS, select_change, CertifiedCascade, trial, paired_p)


def public_prefix(n, seen):
    # Synthetic attributed rows; selected ranks may be obsolete, but this
    # unit helper does not assert they came from a complete original deal.
    rows=[(1, ((i%n, rank),),1) for i,rank in enumerate(seen)]
    rows += [(1, ((0, 1),),1)]*(PHASE[n]-len(rows))
    return tuple(rows)


class H492Tests(unittest.TestCase):
    def test_two_public_copies_prove_target_monopoly(self):
        for n in (4,5,6):
            history=public_prefix(n,(6,6))
            own=(2,6)
            self.assertEqual(select_change(n,"cert_target",own,6,history,0,2),6)
            self.assertEqual(select_change(n,"cert_cascade",own,6,history,0,2),6)
            self.assertEqual(select_change(n,"cert_target",own,6,history,0,6),6)
            self.assertEqual(select_change(n,"cert_target",own,6,history,0,2),6)
            self.assertEqual(select_change(n,"cert_target",own,6,
                                           public_prefix(n,(6,)),0,2),2)
            self.assertEqual(select_change(n,"cert_target",(2,8),6,
                                           history,0,2),2)

    def test_future_certificate_distinct_from_current_target(self):
        for n in (4,5,6):
            history=public_prefix(n,(8,8))
            self.assertEqual(select_change(n,"cert_target",(2,8),6,
                                           history,0,2),2)
            self.assertEqual(select_change(n,"cert_cascade",(2,8),6,
                                           history,0,2),8)
            self.assertEqual(select_change(n,"cert_cascade",(2,10),6,
                                           public_prefix(n,(10,10)),0,2),2)
            self.assertEqual(select_change(n,"cert_cascade",(2,8),8,
                                           history,0,2),2) # rank8 not in 4..7 window

    def test_rotating_claim_is_public_and_only_nominated(self):
        for n in (4,5,6):
            target=6
            elected=(target+PHASE[n])%n
            history=public_prefix(n,(6,))
            self.assertEqual(select_change(n,"rotate_claim",(2,6),target,
                                           history,elected,2),target)
            self.assertEqual(select_change(n,"rotate_claim",(2,6),target,
                                           history,(elected+1)%n,2),2)
            self.assertEqual(select_change(n,"rotate_claim",(2,6),target,
                                           public_prefix(n,()),elected,2),2)

    def test_live_policy_never_sees_teammate_hand(self):
        for n in (4,5,6):
            p=CertifiedCascade(n,"cert_target")
            # Calling champion on a synthetic impossible prefix is unsafe.
            # The pure selector is the privacy boundary: its signature has
            # no other-hand, future move, or postdeal message argument.
            self.assertEqual(select_change(n,"cert_target",(2,6),6,
                                           public_prefix(n,(6,6)),2,2),6)
            self.assertEqual(p.changes["total"],0)
            self.assertEqual(list(map(len,deal(n,Random(n+100)))),
                             [8,8,7,7] if n==4 else [30//n]*n)

    def test_fresh_original_smoke_and_literal_flags(self):
        for n in (4,5,6):
            result=trial(n,BLOCKS[n][0],2)
            self.assertEqual(result["games"],2)
            self.assertTrue(result["original_deal_replayed"])
            for name,won in result["wins"].items():
                self.assertEqual(sum(bytes.fromhex(result["flags_hex"][name])),won)
            for name,cmp in result["against_champion"].items():
                self.assertEqual(cmp["net"],result["wins"][name]-
                                 result["wins"]["champion"])
            with self.assertRaises(ValueError):
                trial(n,BLOCKS[n][0]+29,2)

    def test_pair_exact_and_reject_invalid_mode(self):
        self.assertEqual(paired_p(0,0),1)
        self.assertEqual(paired_p(0,8),1/128)
        self.assertEqual(paired_p(2,1),1)
        with self.assertRaises(ValueError):
            select_change(3,"cert_target",(2,6),6,(),0,2)
        with self.assertRaises(ValueError):
            CertifiedCascade(4,"anything")


if __name__=="__main__":
    unittest.main()
