"""H437: forensic *postgame* audit of H434 public-cut failures/rescues.

Intentionally inspects opponents' residual hands only AFTER complete original
games. Its information is never used by a playable strategy. Frozen witness
seeds come from verified prospective H434 source results.
"""
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h433_temporal_cut_spectrum_standard import cut_spectrum
from h434_public_cut_chart_standard import CUT, H434CutChart, public_cut

WITNESSES = {
  5: (20406450004, 20406450009, 20406450001,
      20406451146, 20406451025, 20406451007),
  6: (20406460033, 20406460023, 20406461007, 20406461125),
}


def inspect(n,seed):
    if n not in WITNESSES or seed not in WITNESSES[n]:
        raise ValueError("Only archived genuine H434 first witnesses")
    hands=deal(n,Random(seed))
    assert Counter(v for h in hands for v in h)==Counter({v:3 for v in range(1,11)})
    source={}
    histories={}
    for name,policy in (("champion",champion_standard(n)),
                        ("pair",H434CutChart(n,"pair")),
                        ("reserve",H434CutChart(n,"reserve"))):
        won,hist=play(hands,policy,Random(seed+10000000),trace=True,cards_per_turn=1)
        assert (independent_replay(hands,hist)>10)==won
        source[name]=bool(won)
        histories[name]=hist
    prefix=histories["champion"][:CUT[n]]
    assert all(hist[:CUT[n]]==prefix for hist in histories.values())
    target=prefix[-1][2]
    remaining=[list(h) for h in hands]
    for _before,moves,_after in prefix:
        for s,v in moves:
            remaining[s].remove(v)
    spec=cut_spectrum(n,target,remaining)
    old=dict(histories["champion"][CUT[n]][1])
    changes={}
    for mode in ("pair","reserve"):
        chosen=dict(histories[mode][CUT[n]][1])
        changes[mode]=[(seat,old[seat],chosen[seat]) for seat in range(n)
                       if old[seat]!=chosen[seat]]
    out=dict(players=n,seed=seed,target=target,
             publicly_preagreed_cut=public_cut(target,n),
             offline_physical_winning_cuts=spec["winning_cuts"],
             offline_any_schedule=bool(spec["winning_cuts"]),
             full_original_winners=source,
             changed_penultimate_cards=changes,
             champion_penultimate=old,
             residual_actual_hidden_pairs=remaining,
             terminal_targets={name:tuple((bef,aft) for bef,_row,aft in hist[CUT[n]:])
                               for name,hist in histories.items()},
             caveat="Offline use of actual opponents' residual hands strictly forensic.")
    return out


if __name__=="__main__":
    for n,seeds in WITNESSES.items():
        for seed in seeds:
            print("H437_WITNESS "+json.dumps(inspect(n,seed),sort_keys=True),flush=True)
