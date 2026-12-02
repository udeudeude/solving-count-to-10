"""Search and test one-card coordination protocols for 4, 5, and 6 players.

All exploratory candidates are chosen solely using training seeds. Validation
seeds are distinct, paired across strategies, and never used for tuning.
Run: python search_multiplayer_protocols.py
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from game import deal, play, lowest
from multiplayer_results import coordinated, NUMBER_OF_PLAYERS

TRAIN_START = 33000000
TRAIN_N = 1000
VALID_START = 34000000
VALID_N = 10000
SKEPTICAL_START = 35000000
SKEPTICAL_N = 10000

@dataclass(frozen=True)
class Protocol:
    players: int
    phase: str = "time"
    horizon: int = 1
    order: str = "standard"
    owner_target_first: bool = False
    cert_first: bool = True

    def __call__(self, hand, target, history, player, rng):
        # The only inputs are legal observations plus the pre-agreed player count.
        own = Counter(hand)
        public = Counter(v for _, moves, _ in history for _, v in moves)
        r = len(history)
        if self.phase == "time":
            offset = r
        elif self.phase == "twice":
            offset = 2*r
        elif self.phase == "slow":
            offset = r//2
        elif self.phase == "stall":
            offset = 0
            for before, _, after in reversed(history):
                if before == after == target:
                    offset += 1
                else:
                    break
        elif self.phase == "progress":
            offset = target - 1
        elif self.phase == "fixed":
            offset = 0
        else:
            raise ValueError(self.phase)
        owner = lambda v: (v - 1 + offset) % self.players == player
        values = sorted(own)
        if self.owner_target_first and target in own and owner(target):
            return target
        certified = [v for v in values
                     if target <= v < target + self.horizon
                     and own[v] + public[v] == 3]
        if self.cert_first and certified:
            return certified[0]
        if self.order == "standard":
            groups = ([(v) for v in values if v >= target and owner(v)],
                      [v for v in values if v < target and owner(v)],
                      [v for v in values if v < target and not owner(v)],
                      [v for v in values if v >= target and not owner(v)])
        elif self.order == "dump":
            groups = ([v for v in values if v < target and owner(v)],
                      [v for v in values if v < target and not owner(v)],
                      [v for v in values if v >= target and owner(v)],
                      [v for v in values if v >= target and not owner(v)])
        elif self.order == "soft_dump":
            groups = ([v for v in values if v >= target and owner(v) and v == target],
                      [v for v in values if v < target],
                      [v for v in values if v >= target and owner(v) and v != target],
                      [v for v in values if v > target and not owner(v)],
                      [v for v in values if v == target and not owner(v)])
        elif self.order == "frontier":
            groups = ([v for v in values if v == target and owner(v)],
                      [v for v in values if v < target],
                      [v for v in values if v > target and owner(v)],
                      [v for v in values if v >= target and not owner(v)])
        elif self.order == "reverse":
            groups = ([v for v in reversed(values) if v >= target and owner(v)],
                      [v for v in values if v < target],
                      [v for v in values if v >= target and not owner(v)])
        else:
            raise ValueError(self.order)
        if not self.cert_first and certified:
            return certified[0]
        return next(v for group in groups for v in group)

def old_champion(n):
    NUMBER_OF_PLAYERS[0] = n
    return coordinated(horizon=1 if n == 4 else 3, certificate_first=True)

def candidates(n):
    # Search scheduling and dump-versus-play conventions, not just horizons.
    for phase in ("time", "slow", "twice", "stall", "progress", "fixed"):
        for order in ("standard", "soft_dump", "dump", "frontier", "reverse"):
            for horizon in (1, 3):
                yield Protocol(n, phase, horizon, order, False, True)
    # More radical prospect: reserve the designated target before every other card.
    for phase in ("time", "slow", "stall"):
        for horizon in (1, 3, 5):
            yield Protocol(n, phase, horizon, "soft_dump", True, True)

def cohort(n, start, count, policies, audit=False):
    out = {key: bytearray(count) for key in policies}
    regressions = {key: None for key in policies}
    for i in range(count):
        seed = start+i
        hands = deal(n, Random(seed))
        for key, policy in policies.items():
            if audit and i < 35:
                win, history = play(hands, policy, Random(seed+10000000),
                                    trace=True, cards_per_turn=1)
                replay_target = 1
                remaining = [list(h) for h in hands]
                for before, plays, after in history:
                    assert before == replay_target
                    unique = Counter(v for _,v in plays)
                    ids = [p for p,_ in plays]
                    assert len(set(ids)) == len(ids)
                    assert set(ids) == {p for p,h in enumerate(remaining) if h}
                    for p,v in plays:
                        assert v in remaining[p]
                        remaining[p].remove(v)
                    while replay_target <= 10 and unique[replay_target] == 1:
                        replay_target += 1
                    assert after == replay_target
                assert win == (replay_target > 10)
            else:
                win = play(hands, policy, Random(seed+10000000),
                           cards_per_turn=1)
            out[key][i] = win
    return out

def paired(x, y):
    n = len(x)
    rescued = sum(a and not b for a,b in zip(x,y))
    lost = sum(b and not a for a,b in zip(x,y))
    difference = (rescued-lost)/n
    # Sample variance of paired {-1,0,+1} differences.
    var = ((rescued+lost)/n - difference*difference)*n/(n-1)
    half = 1.96*sqrt(var/n)
    return rescued, lost, difference, half

def report(n, stage, result, reference="old"):
    base=result[reference]
    print(f"PLAYERS={n} STAGE={stage} N={len(base)}")
    for key, obs in sorted(result.items(),
                           key=lambda item: sum(item[1]), reverse=True):
        rescue, lost, d, h=paired(obs,base)
        print(f"  {key:42s} {sum(obs):5d} / {len(obs)} = "
              f"{100*sum(obs)/len(obs):6.2f}%  "
              f"vs {reference}: {100*d:+6.2f} +/- {100*h:.2f} pp "
              f"rescued={rescue} lost={lost}")

def run():
    for n in (4, 5, 6):
        NUMBER_OF_PLAYERS[0] = n
        choices = {f"try_{idx:02d}_{p.phase}_{p.order}_h{p.horizon}_lead{int(p.owner_target_first)}": p
                   for idx,p in enumerate(candidates(n))}
        training = cohort(n, TRAIN_START, TRAIN_N, choices)
        ranked=sorted(choices, key=lambda key: sum(training[key]),reverse=True)
        print(f"TRAINING {n} top 12 of {len(choices)} (seeds {TRAIN_START}..{TRAIN_START+TRAIN_N-1})")
        for key in ranked[:12]:
            print(f"  {key}: {sum(training[key])}/{TRAIN_N}")
        finalists={key: choices[key] for key in ranked[:5]}
        # Frozen baseline, old champion, and five training-selected finalists.
        finalists={"lowest":lowest, "old":old_champion(n), **finalists}
        result=cohort(n, VALID_START, VALID_N, finalists, audit=True)
        report(n,"validation",result)
        skepticism=cohort(n, SKEPTICAL_START, SKEPTICAL_N, finalists, audit=True)
        report(n,"skeptical",skepticism)
        for key in finalists:
            if key not in ("lowest","old"):
                reg=next((SKEPTICAL_START+i for i,(a,b) in
                          enumerate(zip(skepticism[key],skepticism["old"]))
                          if not a and b),None)
                print(f"  candidate regression vs old: {key} seed={reg}")
        # Hard check that the previously published benchmark actually replays.
        if n == 4:
            assert sum(cohort(n,32000000,10000,{"old":old_champion(n)})["old"]) == 6227
        elif n == 5:
            assert sum(cohort(n,32000000,10000,{"old":old_champion(n)})["old"]) == 2968
        else:
            assert sum(cohort(n,32000000,10000,{"old":old_champion(n)})["old"]) == 1180
    print("PASS: archived champion outcomes match original seeded benchmarks.")

if __name__=="__main__":
    run()
