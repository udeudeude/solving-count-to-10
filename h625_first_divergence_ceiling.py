"""H625 finite-sample original STANDARD signal-overlay coverage ceiling.

No NEW original games or sampled win rates. The source-verified H623
per-seed flags are independently decoded. This is an upper bound for a
rigorously RESTRICTED first-deviation wrapper, not all legal strategies.
"""
import json
from pathlib import Path
from random import Random

from game import deal, play
from standard_champions import champion_standard

ARCHIVE = "H623_CAPTURED_VERIFIED_OBSOLETE_ALPHABET.json"
CAP = {4:7, 5:6, 6:5}


def decode_block(block):
    flags = {k:list(bytes.fromhex(v)) for k,v in block["flags_hex"].items()}
    assert set(flags) == {"win","site","target_site"}
    assert all(len(v)==block["games"] for v in flags.values())
    assert all(x in (0,1) for v in flags.values() for x in v)
    rows = []
    for i,(win,site,target_site) in enumerate(zip(
        flags["win"],flags["site"],flags["target_site"])):
        assert target_site <= site
        rows.append(dict(seed=block["start"]+i,won=bool(win),
                         site=bool(site),target_site=bool(target_site)))
    actual = dict(games=len(rows), wins=sum(x["won"] for x in rows),
                  losses=sum(not x["won"] for x in rows),
                  games_with_site=sum(x["site"] for x in rows),
                  games_with_target_site=sum(x["target_site"] for x in rows),
                  losing_games_with_site=sum(x["site"] and not x["won"]
                                             for x in rows),
                  losing_games_with_target_site=sum(
                      x["target_site"] and not x["won"] for x in rows))
    for k,v in actual.items():
        assert block["totals"][k]==v,(k,v,block["totals"][k])
    return rows


def ceilings(rows):
    wins = sum(x["won"] for x in rows)
    losses = len(rows)-wins
    all_eligible = sum(not x["won"] and x["site"] for x in rows)
    target_eligible = sum(not x["won"] and x["target_site"] for x in rows)
    assert 0 <= target_eligible <= all_eligible <= losses
    return dict(games=len(rows),champion_wins=wins,champion_losses=losses,
                all_obsolete_site_rescue_ceiling=all_eligible,
                certified_target_site_rescue_ceiling=target_eligible,
                all_obsolete_best_case_wins=wins+all_eligible,
                certified_target_best_case_wins=wins+target_eligible,
                no_eligible_site_defeats=losses-all_eligible,
                no_target_site_defeats=losses-target_eligible,
                sample_witness_no_site_next=next(
                    (x["seed"] for x in rows if not x["won"] and not x["site"]),
                    None),
                sample_witness_eligible_loss_next=next(
                    (x["seed"] for x in rows if not x["won"] and x["site"]),
                    None))


class RestrictedSwapIllustration:
    """Proof-control wrapper only; never evaluate its win rate on changed games.

    After a changed public prefix, FOUR's original Bayesian continuation
    would need its own reconditioned posterior. We DO NOT run changed traces
    as a candidate legal policy; only equality on provably no-site hands.
    """
    def __init__(self,n):
        self.n=n
        self.incumbent=champion_standard(n)

    def __call__(self,hand,target,history,seat,rng):
        proposal=self.incumbent(hand,target,history,seat,rng)
        if len(history)>=CAP[self.n]-2 or target < 3:
            return proposal
        old=sorted(set(x for x in hand if x<target))
        if proposal<target and len(old)>=2:
            return next(x for x in old if x!=proposal)
        return proposal


def verify_no_site_witness(n,seed):
    """Replay a previously frozen zero-site *defeat*, checking induction."""
    hands=deal(n,Random(seed))
    base=play(hands,champion_standard(n),Random(seed+10000000),
              trace=True,cards_per_turn=1)
    swapped=play(hands,RestrictedSwapIllustration(n),Random(seed+10000000),
                 trace=True,cards_per_turn=1)
    assert base==swapped
    assert not base[0]
    return dict(seed=seed,identical_full_public_trace=True,
                legal_rows=len(base[1]))


def study(n, replay_witness=False):
    assert n in CAP
    archive=json.loads(Path(ARCHIVE).read_text())
    item=next(v for v in archive["entries"] if v["players"]==n)
    rows=[]
    per_block=[]
    for block in item["blocks"]:
        segment=decode_block(block)
        assert len(segment)==150
        per_block.append(dict(start=block["start"],**ceilings(segment)))
        rows.extend(segment)
    assert len(rows)==300 and len({x["seed"] for x in rows})==300
    totals=ceilings(rows)
    if replay_witness:
        witness=verify_no_site_witness(n,totals["sample_witness_no_site_next"])
    else:
        witness=None
    result=dict(experiment="H625",players=n,
                scope="EXACT first-divergence class ceiling on previously verified H623 original development deals, not a prospective protocol",
                full_game_new_trial=False,restriction="First action different from incumbent MUST substitute an obsolete card at an H623-certified site",
                retrospective_h623_300_seeds=True,
                blocks=per_block, combined=totals,
                skeptical_no_site_physical_replay=witness)
    print("H625_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    for players in (4,5,6):
        study(players,replay_witness=True)
