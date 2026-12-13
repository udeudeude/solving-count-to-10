"""H620 skeptical private/public rule and original physical engine checks."""
import inspect
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h620_public_history_router import (
    ARMS, CAP, EVAL, TRAIN, PublicHistoryRouter,
    build_arms, eval_block, fit_route, public_key,
    seed_partition_assertions,
)


def artificial_prefix(n):
    """Synthetic public history, used ONLY for a pure feature/parser test."""
    rows = []
    for r in range(CAP[n] - 2):
        cards = [(s, (2 if s == 1 and r == 0 else
                       1 if s == 0 and r == 1 else
                       8 + (r + s) % 3)) for s in range(n)]
        rows.append((1 if r < 2 else 2, tuple(cards), 1 if r == 0 else 2))
    return tuple(rows)


class H620RouterTests(unittest.TestCase):
    def test_original_seed_sets_are_nonoverlapping(self):
        self.assertTrue(seed_partition_assertions())
        self.assertEqual([len(TRAIN[n]) for n in (4, 5, 6)], [2, 2, 2])
        self.assertEqual(len(set(EVAL.values())), 3)

    def test_public_features_use_attributed_history_only(self):
        for n in (4, 5, 6):
            prefix = artificial_prefix(n)
            self.assertEqual(public_key(n, prefix), "band0_source1")
            self.assertIsNone(public_key(n, prefix[:-1]))
            wrong = list(prefix)
            t, row, after = wrong[0]
            wrong[0] = (t, tuple(reversed(row)), after)
            with self.assertRaises(ValueError):
                public_key(n, tuple(wrong))

    def test_mode_committed_before_penultimate_and_remains_fixed(self):
        for n in (4, 5, 6):
            prefix = artificial_prefix(n)
            table = {"band0_source1": "turnstile"}
            masks = None if n == 4 else (0, (0,) * n)
            router = PublicHistoryRouter(n, table, masks)
            self.assertEqual(router.selected(prefix[:-1]), "champion")
            self.assertEqual(router.selected(prefix), "turnstile")
            tail = ((2, tuple((s, 9) for s in range(n)), 2),)
            self.assertEqual(router.selected(prefix + tail), "turnstile")
            self.assertEqual(router.selected(prefix + tail + tail),
                             "turnstile")

    def test_training_selects_only_paired_net_good_arms(self):
        key = "band1_source0"
        champion = "champion"
        arm = "suppress"
        records = []
        for i in range(16):
            flags = {name: 0 for name in ARMS[4]}
            if i < 3:
                flags[arm] = 1
            if 3 <= i < 5:
                flags[champion] = flags[arm] = 1
            records.append((key, flags))
        routes, diag = fit_route(4, records)
        self.assertEqual(routes[key], arm)
        self.assertEqual(diag[key]["scores"][arm]["rescues"], 3)
        self.assertEqual(diag[key]["scores"][arm]["regressions"], 0)

    def test_small_bucket_and_unsupported_routing_preserve_champion(self):
        singleton = {name: 0 for name in ARMS[4]}
        route, info = fit_route(4, [("band1_source0", singleton)])
        self.assertFalse(route)
        self.assertEqual(info["band1_source0"]["n"], 1)
        with self.assertRaises(ValueError):
            PublicHistoryRouter(4, {"band0_source0": "source"}, None)
        with self.assertRaises(ValueError):
            PublicHistoryRouter(5, {"private_rank": "turnstile"}, (0, (0,) * 5))

    def test_live_interface_is_private_and_public_only(self):
        names = tuple(inspect.signature(PublicHistoryRouter.__call__).parameters)
        self.assertEqual(names, ("self", "hand", "target", "history", "seat", "rng"))
        for n in (4, 5, 6):
            masks = None if n == 4 else (0, (0,) * n)
            arms = build_arms(n, masks)
            self.assertEqual(tuple(arms), ARMS[n])
            router = PublicHistoryRouter(n, {}, masks)
            hand = (1, 3, 7, 10)
            self.assertEqual(router(hand, 1, (), 0, Random(10)),
                             champion_standard(n)(hand, 1, (), 0, Random(10)))

    def test_genuine_physical_no_route_is_exact_champion(self):
        for n in (4, 5, 6):
            seed = 20622000000 + n
            original = deal(n, Random(seed))
            self.assertEqual(tuple(map(len, original)),
                             (8, 8, 7, 7) if n == 4 else (30 // n,) * n)
            self.assertEqual(Counter(v for h in original for v in h),
                             Counter({v: 3 for v in range(1, 11)}))
            masks = None if n == 4 else (0, (0,) * n)
            champ = play(original, champion_standard(n), Random(seed + 10000000),
                         trace=True, cards_per_turn=1)
            router = play(original, PublicHistoryRouter(n, {}, masks),
                          Random(seed + 10000000), trace=True, cards_per_turn=1)
            self.assertEqual(champ, router)
            self.assertEqual(independent_replay(original, router[1]) > 10,
                             router[0])
            self.assertLessEqual(len(router[1]), CAP[n])

    def test_small_fresh_cohorts_can_be_independently_replayed(self):
        for n in (4, 5, 6):
            masks = None if n == 4 else (0, (0,) * n)
            x = eval_block(n, EVAL[n][0], 2, {}, masks)
            self.assertEqual(x["champion_wins"], x["router_wins"])
            self.assertEqual(x["paired"]["rescues"], 0)
            self.assertEqual(x["paired"]["regressions"], 0)
            self.assertTrue(x["exact_physical_replay"])


if __name__ == "__main__":
    unittest.main()
