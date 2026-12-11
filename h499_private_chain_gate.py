"""H499 prospective private self-blockage gate, FOUR/FIVE/SIX STANDARD.

A player can prove that a proposed certified future card cannot count this
row when the same player monopolizes a necessary intervening rank. In FIVE
and SIX, exchange the order of the two cards before the compulsory last row.
Only one's hand and attributable past plays are ever read at decision time.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from h476_independent_endgame_hamming_audit import replay
from h492_certified_rank_cascade import paired_p
from standard_champions import champion_standard

PHASE = {4: 6, 5: 4, 6: 3}
LIMIT = {4: 7, 5: 6, 6: 5}
BLOCKS = {n: (20409300000 + n * 10000, 20409301000 + n * 10000)
          for n in PHASE}
MODES = ("champion", "double_cert_current", "double_cert_gap",
         "gap_cert_any_future")


def gate_choice(mode, hand, target, history, proposed):
    """Return (card, certificate), never consulting another player's hand.

    A double certificate is two previously public copies each of an
    intervening rank r and proposed future v. The action v would expend the
    last copy of v before r could be counted, because this very seat is the
    sole surviving holder of r and can play only one card in this row.
    """
    if mode not in MODES:
        raise ValueError("unsupported gate mode")
    if (mode == "champion" or len(hand) < 2 or
            not 4 <= target <= 9 or proposed <= target):
        return proposed, None
    seen = Counter(v for _, row, _ in history for _, v in row)
    if mode != "gap_cert_any_future" and seen[proposed] != 2:
        return proposed, None
    candidates = [r for r in sorted(set(hand)) if
                  target <= r < proposed and seen[r] == 2]
    if mode == "double_cert_current":
        candidates = [r for r in candidates if r == target]
    if not candidates:
        return proposed, None
    r = candidates[0]
    return r, {"gap": r, "future": proposed,
               "future_certified": seen[proposed] == 2}


class PrivateGate:
    def __init__(self, players, mode):
        if players not in PHASE or mode not in MODES[1:]:
            raise ValueError("unsupported variant/mode")
        self.players, self.mode = players, mode
        self.champion = champion_standard(players)
        self.changes = Counter()

    def __call__(self, hand, target, history, seat, rng):
        if len(history) > PHASE[self.players] and len(hand) == 1:
            return hand[0]  # avoid invoking a stale-policy posterior
        proposal = self.champion(hand, target, history, seat, rng)
        if len(history) != PHASE[self.players]:
            return proposal
        choice, certificate = gate_choice(
            self.mode, hand, target, history, proposal)
        if choice != proposal:
            assert certificate and choice in hand
            self.changes["total"] += 1
            self.changes["seat_" + str(seat)] += 1
            self.changes["target_" + str(target)] += 1
            self.changes["gap_" + str(choice)] += 1
            self.changes["future_" + str(proposal)] += 1
            self.changes["cert_future_" +
                         str(int(certificate["future_certified"]))] += 1
        return choice


def trial(players, start, games=300):
    if players not in PHASE or start not in BLOCKS[players] or not 1 <= games <= 300:
        raise ValueError("only frozen H499 original development blocks")
    flags = {m: bytearray(games) for m in MODES}
    changes = {m: Counter() for m in MODES[1:]}
    observations = Counter()
    witnesses = {}
    for index in range(games):
        seed = start + index
        hands = deal(players, Random(seed))
        assert list(map(len, hands)) == (
            [8, 8, 7, 7] if players == 4 else [30//players]*players)
        assert Counter(x for h in hands for x in h) == Counter(
            {x: 3 for x in range(1, 11)})
        histories = {}
        for mode in MODES:
            policy = (champion_standard(players) if mode == "champion"
                      else PrivateGate(players, mode))
            win, hist = play(hands, policy, Random(seed+10000000),
                             trace=True, cards_per_turn=1)
            assert replay(hands, hist, players) == win
            assert len(hist) <= LIMIT[players]
            assert win or len(hist) == LIMIT[players]
            assert all(tuple(s for s, _ in row) == tuple(range(players))
                       for _, row, _ in hist)
            histories[mode] = hist
            flags[mode][index] = int(win)
            if mode != "champion":
                changes[mode].update(policy.changes)
        original = histories["champion"]
        if len(original) > PHASE[players]:
            observations["target_" + str(original[PHASE[players]][0])] += 1
        for mode in MODES[1:]:
            candidate = histories[mode]
            phase = PHASE[players]
            assert original[:min(phase,len(original),len(candidate))] == (
                candidate[:min(phase,len(original),len(candidate))])
            if candidate != original:
                observations[mode+"_changed_games"] += 1
                assert len(original) > phase and len(candidate) > phase
                witnesses.setdefault(mode+"_changed",seed)
                if flags[mode][index] < flags["champion"][index]:
                    witnesses.setdefault(mode+"_regression",seed)
                if flags[mode][index] > flags["champion"][index]:
                    witnesses.setdefault(mode+"_rescue",seed)
        if (index+1)%50 == 0:
            print("H499_PROGRESS",players,start,index+1,flush=True)
    wins = {m: sum(flags[m]) for m in MODES}
    vs = {}
    for mode in MODES[1:]:
        r = sum(x==1 and y==0 for x,y in zip(flags[mode],flags["champion"]))
        d = sum(x==0 and y==1 for x,y in zip(flags[mode],flags["champion"]))
        vs[mode] = {"rescues":r,"regressions":d,"net":r-d,
                    "paired_two_sided_p":paired_p(r,d)}
        assert wins[mode]-wins["champion"] == r-d
        if mode != "gap_cert_any_future":
            assert d == 0, ("H499 double-cert no-regression theorem falsified",
                            players,start,mode,witnesses)
        if players == 4 and mode != "gap_cert_any_future":
            assert r == 0, ("FOUR terminal certified future card unavailable", mode)
    result = {"experiment":"H499","players":players,"start":start,
              "games":games,"wins":wins,"against_champion":vs,
              "changes":{m:dict(c) for m,c in changes.items()},
              "observed":dict(observations),"witnesses":witnesses,
              "flags_hex":{m:bytes(b).hex() for m,b in flags.items()},
              "original_deal_replayed":True,
              "status":"fresh paired development; no untouched holdouts"}
    print("H499_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,choices=(4,5,6),required=True)
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=300)
    args=parser.parse_args()
    trial(args.players,args.start,args.games)
