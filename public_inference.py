"""Public negative-information experiment for 4/5/6-player Count to 10.

Hypothesis: a player's deterministic choice reveals which *more-preferred*
cards were not held. That negative information can guide the next public
target claimant without anyone revealing a hand. All inference is from
previously published selections and a pre-agreed policy.

Training: seeds 41000000..41001499; untouched validation:
42000000..42009999; skeptical replication: 43000000..43009999.
Run: python -u test_public_inference.py
     python -u public_inference.py
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random
from game import deal, play, lowest
from multiplayer_results import coordinated, NUMBER_OF_PLAYERS
from search_multiplayer_protocols import paired

TRAIN_START, TRAIN_N = 41000000, 1500
VALID_START, VALID_N = 42000000, 10000
REPEAT_START, REPEAT_N = 43000000, 10000

@dataclass(frozen=True)
class PublicInference:
    players: int
    claimant: str = "cycle"    # cycle, skip, capacity
    kind: str = "transparent"   # transparent, owner_certificate
    horizon: int = 3

    def initial_size(self, player):
        # The dealer distributes thirty cards cyclically by seat.
        return 30 // self.players + int(player < 30 % self.players)

    def owner(self, target, round_no, absent, move_counts):
        start = (target - 1 + round_no) % self.players
        eligible = [p for p in range(self.players)
                    if move_counts[p] < self.initial_size(p)]
        if self.claimant != "cycle":
            eligible = [p for p in eligible if target not in absent[p]]
        if not eligible:
            return None
        if self.claimant == "capacity":
            return max(eligible, key=lambda p:
                       (self.initial_size(p)-move_counts[p],
                        -(p-start) % self.players))
        return min(eligible, key=lambda p: (p - start) % self.players)

    def rank(self, player, target, round_no, absent, move_counts):
        """Complete priority list independent of private hand contents."""
        owner = self.owner(target, round_no, absent, move_counts)
        values = list(range(1, 11))
        owns = lambda v: (v - 1 + round_no) % self.players == player
        priority = ([target] if owner == player else [])
        priority += [v for v in values if v >= target and owns(v)]
        priority += [v for v in values if v < target and owns(v)]
        priority += [v for v in values if v < target and not owns(v)]
        priority += [v for v in values if v >= target and not owns(v)]
        return list(dict.fromkeys(priority))

    def observed_absences(self, history):
        """Conservative, sound inferences reconstructed from public events.

        The 'transparent' policy selects its top-ranked held card, so all
        higher-ranking values are absent. The certificate policy makes
        private exceptions, so ONLY a target-owner's non-target play
        certifies target absence (owner-target always has first priority).
        """
        absent = [set() for _ in range(self.players)]
        move_counts = [0] * self.players
        for r, (before, moves, _after) in enumerate(history):
            owner = self.owner(before, r, absent, move_counts)
            if self.kind == "transparent":
                priorities = {p: self.rank(p,before,r,absent,move_counts)
                              for p,_ in moves}
                for p, v in moves:
                    order = priorities[p]
                    absent[p].update(order[:order.index(v)])
            else:
                for p, v in moves:
                    if p == owner and v != before:
                        absent[p].add(before)
            for p, _v in moves:
                move_counts[p] += 1
        return absent, move_counts

    def __call__(self, hand, target, history, player, rng):
        absent, move_counts = self.observed_absences(history)
        order = self.rank(player, target, len(history), absent, move_counts)
        if self.kind == "transparent":
            return next(v for v in order if v in hand)
        owner = self.owner(target, len(history), absent, move_counts)
        if owner == player and target in hand:
            return target
        public = Counter(v for _, moves, _ in history for _, v in moves)
        certified = [v for v in sorted(set(hand))
                     if target <= v < target + self.horizon
                     and hand.count(v) + public[v] == 3]
        if certified:
            return certified[0]
        return next(v for v in order if v in hand)

def audit_absences(hands, policy, history):
    """Use true hands only OUTSIDE policy to falsify inference soundness."""
    remaining = [list(h) for h in hands]
    target = 1
    for r, (before, moves, after) in enumerate(history):
        assert before == target
        absent, counts = policy.observed_absences(history[:r])
        for p in range(policy.players):
            assert not (absent[p] & set(remaining[p])), (policy,p,r,absent[p],remaining[p])
            assert len(hands[p]) - counts[p] == len(remaining[p])
        selected = Counter(v for _,v in moves)
        assert set(p for p,_ in moves) == {p for p,h in enumerate(remaining) if h}
        for p,v in moves:
            assert v in remaining[p]
            remaining[p].remove(v)
        while target <= 10 and selected[target] == 1:
            target += 1
        assert after == target
    assert policy.observed_absences(history)[0] is not None

def run_cohort(n, start, count, policies, audit=False):
    out = {key:bytearray(count) for key in policies}
    for i in range(count):
        seed = start+i
        hands = deal(n, Random(seed))
        for key,p in policies.items():
            if audit and i < 100 and isinstance(p,PublicInference):
                win, history = play(hands,p,Random(seed+10000000),trace=True)
                audit_absences(hands,p,history)
                assert win == (history[-1][2] > 10)
            else:
                win = play(hands,p,Random(seed+10000000))
            out[key][i] = win
    return out

def report(n, title, results, base="old"):
    print("PLAYERS", n, title, "N",len(results[base]), flush=True)
    for key, values in sorted(results.items(), key=lambda kv: -sum(kv[1])):
        rescued,lost,diff,half = paired(values,results[base])
        print(" ",key, sum(values),"/",len(values),
              "rate",round(100*sum(values)/len(values),3),
              "paired diff",round(100*diff,3),"+/-",round(100*half,3),
              "rescue",rescued,"regress",lost,flush=True)

def run():
    for n in (4,5,6):
        NUMBER_OF_PLAYERS[0] = n
        horizon = 1 if n == 4 else 3
        old = coordinated(horizon=horizon, certificate_first=True)
        protocols = {
            "transparent_cycle":PublicInference(n,"cycle","transparent"),
            "transparent_skip":PublicInference(n,"skip","transparent"),
            "transparent_capacity":PublicInference(n,"capacity","transparent"),
            "owner_first_cycle":PublicInference(n,"cycle","owner_certificate",horizon),
            "owner_first_skip":PublicInference(n,"skip","owner_certificate",horizon),
            "owner_first_capacity":PublicInference(n,"capacity","owner_certificate",horizon),
        }
        train = run_cohort(n,TRAIN_START,TRAIN_N,protocols,audit=True)
        report(n,"training",{"old":run_cohort(n,TRAIN_START,TRAIN_N,{"old":old})["old"],
                             **train})
        # Select one best information-policy variant on TRAINING only.
        ranked = sorted(protocols,key=lambda k:sum(train[k]),reverse=True)
        selected = {key:protocols[key] for key in ranked[:2]}
        # Preserve both necessary ablations to isolate any information effect.
        for name in ("transparent_cycle","transparent_skip",
                     "owner_first_cycle","owner_first_skip"):
            selected[name]=protocols[name]
        finalists = {"lowest":lowest,"old":old,**selected}
        val = run_cohort(n, VALID_START, VALID_N, finalists,audit=True)
        report(n,"untouched validation",val)
        repeat = run_cohort(n, REPEAT_START, REPEAT_N, finalists,audit=True)
        report(n,"skeptical repeat",repeat)
        for key in selected:
            original = val["old"]
            opposition = val[key]
            seed = next((VALID_START+i for i,(a,b) in enumerate(zip(opposition,original))
                         if not a and b),None)
            print("  COUNTEREXAMPLE",n,key,seed,flush=True)
    print("PASS independent public-history soundness on 100 sampled games/policy/cohort",flush=True)

if __name__ == "__main__":
    run()
