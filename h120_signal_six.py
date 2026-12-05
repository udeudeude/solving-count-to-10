"""H120: SIX STANDARD third-round public signaling with exact fourth-round planning.

An early, *attributable* card can act as a signal. At history length 2 a seat
may choose between two distinct obsolete ranks only if the H116 champion also
plays an obsolete rank. The choice is a fixed code for whether the seat still
holds the current target or its successor. Every seat knows the code before
dealing; the actual card is visible only *after* simultaneous selection.

The H117 team planner's posterior is reconditioned on THIS new deterministic
opening, not the old shield opening. Every live policy receives only its own
hand, target, public history, player index, and local rng.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from last_copy_shield_standard import paired
from standard_champions import champion_standard
from exact_public_team_six import exact_public_team_plan_six, ExactPublicTeamSix


@dataclass(frozen=True)
class H120SignalOpening:
    """Precommitted binary signal on an otherwise nonprogressing third move."""
    def __call__(self, hand, target, history, player, rng):
        original = champion_standard(6)(hand, target, history, player, rng)
        if len(history) != 2 or len(hand) != 3 or original >= target:
            return original
        old = sorted(set(v for v in hand if v < target))
        if len(old) < 2:
            return original
        # Both possible actions are obsolete, hence have no effect on this
        # round's count, irrespective of what simultaneous peers select.
        # Encode a property of the hand that *remains* after this play.
        signal = target in hand or (target < 10 and target + 1 in hand)
        return old[0] if signal else old[-1]


@dataclass(frozen=True)
class H120SignaledTeamSix:
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.cap not in (100, 2000, 10000) or self.passes not in (1, 2, 3):
            raise ValueError("unregistered bounded-six complexity")
    def __call__(self, hand, target, history, player, rng):
        original = H120SignalOpening()(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2:
            return original
        tables, mass, _stats = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes, "forward", "signal")
        if not tables:
            return original
        pair = tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("H120 true pair excluded by public posterior",
                                  player, pair, history))
        chosen = tables[player][pair]
        if chosen not in hand:
            raise AssertionError("H120 table chose absent physical rank")
        return chosen


def policies():
    return {
        "h116": champion_standard(6),
        "h118": ExactPublicTeamSix(10000, 2),
        "signal_only": H120SignalOpening(),
        "signal_team_2000": H120SignaledTeamSix(2000, 2),
        "signal_team_10000": H120SignaledTeamSix(10000, 2),
    }


def cohort(start, count, audit=18):
    if count < 2:
        raise ValueError("at least two physically paired games")
    arms = policies()
    outcomes = {name: bytearray(count) for name in arms}
    stats = Counter()
    examples = {}
    for i in range(count):
        seed = start + i
        physical = deal(6, Random(seed))
        observed = {}
        for name, policy in arms.items():
            win, history = play(physical, policy, Random(seed+10_000_000),
                                cards_per_turn=1, trace=True)
            outcomes[name][i] = win
            observed[name] = history
            if i < audit:
                assert (independent_replay(physical, history) > 10) == win
                assert all(tuple(p for p, _ in moves) == tuple(range(6))
                           for _before, moves, _after in history), seed
        old = observed["h116"]
        for name, trace in observed.items():
            assert trace[:2] == old[:2], (seed, name, "opening 1-2 changed")
            if name.startswith("signal_team"):
                assert trace[:3] == observed["signal_only"][:3], (
                    seed, name, "opening deviates from new signal reference")
        if len(old) > 2:
            actual = dict(old[2][1])
            signaled = dict(observed["signal_only"][2][1])
            changed = [(p, actual[p], signaled[p])
                       for p in range(6) if actual[p] != signaled[p]]
            if changed:
                stats["signaled_deals"] += 1
                stats["changed_seats"] += len(changed)
                examples.setdefault("signal", (seed, changed))
                left = [list(h) for h in physical]
                for _before, moves, _after in old[:2]:
                    for p, v in moves:
                        left[p].remove(v)
                for p, earlier, later in changed:
                    assert earlier < old[2][0] and later < old[2][0], (
                        seed, p, earlier, later)
                    assert earlier in left[p] and later in left[p], seed
                # The same actual simultaneous rank-advance is possible for
                # any changed seat, holding all other seats' actions fixed.
                from anonymous_terminal_standard import advance
                for p, earlier, later in changed:
                    same = list(actual.values())
                    other = [later if q == p else actual[q] for q in range(6)]
                    a = Counter(same); b = Counter(other)
                    # Collision behavior of *obsolete* ranks cannot affect
                    # frontier or successor counting in the current round.
                    assert advance(old[2][0], tuple(a[v] for v in range(1,11))) == advance(
                        old[2][0], tuple(b[v] for v in range(1,11)))
            # The signal's observed transcript must admit the TRUE six-player
            # residual allocation, never a posterior built on old choices.
            sig = observed["signal_only"][:3]
            if len(sig) == 3 and i < audit:
                from exact_belief import prior_play_compatible
                residual = [list(h) for h in physical]
                for _before, moves, _after in sig:
                    for p,v in moves: residual[p].remove(v)
                for p in range(6):
                    assert prior_play_compatible(
                        H120SignalOpening(), tuple(sorted(residual[p])),sig,p),(
                            seed,p,"true physical world excluded")
        for name in arms:
            if name == "h116":
                continue
            if outcomes[name][i] and not outcomes["h116"][i]:
                examples.setdefault((name,"rescue"), seed)
            if outcomes["h116"][i] and not outcomes[name][i]:
                examples.setdefault((name,"regression"),seed)
            if i < audit or observed[name] != old:
                assert (independent_replay(physical,observed[name])>10)==outcomes[name][i]
        if (i+1) % 100 == 0:
            print("H120_PROGRESS",start,i+1,{k:sum(v) for k,v in outcomes.items()},
                  "signals",stats["signaled_deals"],flush=True)
    print("H120_SIX", start, count,
          "wins", {name:sum(x) for name,x in outcomes.items()},
          "metrics", dict(stats),
          "witnesses", {str(k):v for k,v in examples.items()},flush=True)
    for name in arms:
        if name == "h116":
            continue
        a,b,d,h=paired(outcomes[name],outcomes["h116"])
        print("H120_PAIRED", start, name, "rescues",a,"regressions",b,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return outcomes


if __name__ == "__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int)
    ap.add_argument("count",type=int)
    ap.add_argument("--audit",type=int,default=18)
    a=ap.parse_args()
    cohort(a.start,a.count,a.audit)
