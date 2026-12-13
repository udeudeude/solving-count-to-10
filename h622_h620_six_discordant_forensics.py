"""H622 independent original SIX physical forensics of EVERY H620 outcome discordance.

Reads prior immutable H620 original winner flags; never uses hidden hands
to determine a live move. All actual card knowledge here is RETROSPECTIVE.
"""
import json
from collections import Counter
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h609_public_parity_turnstile import paired
from h620_public_history_router import PublicHistoryRouter, CAP
from standard_champions import champion_standard

ARCHIVE = "H620_CAPTURED_ORIGINAL_SIX.json"


def rank_exhaustion(history):
    spent = Counter(v for _start, row, _after in history for _seat, v in row)
    target = history[-1][2] if history else 1
    return tuple(v for v in range(target, 11) if spent[v] == 3)


def one_witness(seed, original, h0, h1, a, b, chosen):
    assert h0[:3] == h1[:3]
    divergence = next((k for k in range(min(len(h0), len(h1)))
                       if h0[k] != h1[k]), None)
    if divergence is None:
        raise AssertionError("different outcomes must have changed public actions")
    assert divergence >= 3
    r0, r1 = h0[divergence], h1[divergence]
    assert r0[0] == r1[0]
    original_public = h0[:divergence+1]
    alternative_public = h1[:divergence+1]
    old_pairs = dict(r0[1])
    new_pairs = dict(r1[1])
    changed_seats = [{
        "seat": seat, "old": old_pairs[seat], "new": new_pairs[seat]
    } for seat in range(6) if old_pairs[seat] != new_pairs[seat]]
    assert changed_seats
    return dict(seed=seed, champion_won=bool(a), routed_won=bool(b),
                routed_arm=chosen, initial_real_hands=original,
                first_different_round_one_based=divergence+1,
                first_different_actions=changed_seats,
                first_different_target_before=r0[0],
                champion_first_different_row=r0[1],
                routed_first_different_row=r1[1],
                champion_target_after_divergence=r0[2],
                routed_target_after_divergence=r1[2],
                champion_needed_rank_extinction_after_divergence=
                    rank_exhaustion(original_public),
                routed_needed_rank_extinction_after_divergence=
                    rank_exhaustion(alternative_public),
                champion_final_target=(h0[-1][2] if h0 else 1),
                routed_final_target=(h1[-1][2] if h1 else 1),
                champion_complete_public_rows=h0,
                routed_complete_public_rows=h1)


def study():
    archive = json.loads(Path(ARCHIVE).read_text())["extracted_unmodified"]
    assert archive["n"] == 6 and CAP[6] == 5
    masks = (archive["masks"]["pooled"], tuple(archive["masks"]["source"]))
    route = archive["training"]["route"]
    assert route == {"band1_source1": "source"}, route
    windows = archive["evaluation"]
    assert len(windows) == 2
    discordances = []
    results = []
    for block in windows:
        start, games = block["start"], block["games"]
        assert games == 150
        assert len(block["flags_hex"]["champion"]) == 2*games
        expected = {key:bytes.fromhex(hx) for key,hx in
                    block["flags_hex"].items()}
        flags = {k:bytearray() for k in expected}
        for i in range(games):
            seed = start+i
            original = deal(6, Random(seed))
            assert tuple(map(len, original)) == (5,)*6
            assert Counter(v for hand in original for v in hand) == Counter(
                {v:3 for v in range(1, 11)})
            a,h0=play(original, champion_standard(6),
                      Random(seed+10000000), trace=True, cards_per_turn=1)
            router=PublicHistoryRouter(6, route, masks)
            b,h1=play(original, router,
                      Random(seed+10000000), trace=True, cards_per_turn=1)
            assert (independent_replay(original, h0)>10)==a
            assert (independent_replay(original, h1)>10)==b
            for hist, won in ((h0,a),(h1,b)):
                assert len(hist) <= 5 and (won or len(hist)==5)
                assert all(tuple(s for s,_v in row)==tuple(range(6))
                           for _before,row,_after in hist)
            assert h0[:3] == h1[:3]
            flags["champion"].append(int(a))
            flags["router"].append(int(b))
            if a!=b:
                discordances.append(one_witness(
                    seed,original,h0,h1,a,b,router.selected(h0[:3])))
        assert all(bytes(flags[k])==expected[k] for k in expected), (
            "live physical outcome disagrees with archived H620 flag",start)
        p=paired(flags["router"],flags["champion"])
        assert p == block["paired"]
        results.append(dict(start=start,games=games,
                            champion_wins=sum(flags["champion"]),
                            router_wins=sum(flags["router"]),paired=p))
        print("H622_BLOCK",start,"verified",games,flush=True)
    merged=paired(
        [int(x["routed_won"]) for x in discordances],
        [int(x["champion_won"]) for x in discordances],
    )
    assert len(discordances)==5 and merged["rescues"]==1
    assert merged["regressions"]==4
    assert merged["exact_p_two_sided"]==.375
    assert [b["champion_wins"] for b in results] == [38,28]
    assert [b["router_wins"] for b in results] == [36,27]
    payload=dict(experiment="H622", original_source=ARCHIVE,
                 source_run="https://github.com/udeudeude/solving-count-to-10/actions/runs/49081933583",
                 retrospective_selected=True,
                 interpretation="All outcome-discordant SAME H620 300 games, not new independent trial",
                 complete_card_and_flag_replay=True,
                 blocks=results,paired_discordances=merged,
                 all_discordant_physical_witnesses=discordances)
    print("H622_COMPLETE "+json.dumps(payload,sort_keys=True),flush=True)
    return payload


if __name__=="__main__":
    study()
