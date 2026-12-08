"""H255 exact sender-observation non-Blackwell-dominance witnesses, 4/5/6."""
from collections import Counter
from game import play
from final_round_reservation import independent_replay
from h251_zero_cost_noisy import noisy_action
from h253_self_preserving_pulse import safe_positive_action

FIRST = {
    4: (9, 1, 2, 8),
    5: (9, 1, 2, 8, 10),
    6: (9, 1, 2, 8, 10, 7),
}
SENDER = {
    4: {"A": (1,2,3,4,5,6,7), "B": (1,4,5,6,7,8,10),
        "C": (2,4,5,6,7,8,10)},
    5: {"A": (1,2,3,4,5), "B": (1,4,5,6,7), "C": (2,4,5,6,7)},
    6: {"A": (1,2,3,4), "B": (1,4,5,6), "C": (2,4,5,6)},
}


def original_world(players, label):
    """Construct a complete original physical 30-card deal with common prefix."""
    if players not in FIRST or label not in ("A", "B", "C"):
        raise ValueError("only frozen 4/5/6 witness worlds")
    first = FIRST[players]
    sender = SENDER[players][label]
    cards = Counter({v:3 for v in range(1,11)})
    for v in (first[0],) + sender + first[1:]:
        cards[v] -= 1
        if cards[v] < 0:
            raise AssertionError("exceeds original rank multiplicity")
    pool = [v for v in range(1,11) for _ in range(cards[v])]
    lengths = (8,8,7,7) if players == 4 else (30//players,)*players
    if len(sender) + 1 != lengths[0]:
        raise AssertionError("incorrect original sender hand size")
    hands = [(first[0],) + sender]
    for seat in range(1,players):
        n = lengths[seat] - 1
        hands.append((first[seat],) + tuple(pool[:n]))
        del pool[:n]
    if pool or Counter(v for h in hands for v in h) != Counter({v:3 for v in range(1,11)}):
        raise AssertionError("not physical original deck")
    prefix = ((1, tuple(enumerate(first)), 3),)
    if independent_replay(hands,prefix) != 3:
        raise AssertionError("first round did not reach target3")
    return tuple(hands),prefix


def baseline(own):
    return 2 if 2 in own else (1 if 1 in own else min(own))


def sender_output(players,label):
    hands,prefix=original_world(players,label)
    own=tuple(v for v in hands[0] if v!=FIRST[players][0])
    b=baseline(own)
    return (
        int(3 in own),
        noisy_action(own,3,b),
        safe_positive_action(own,3,b),
    )


def prove():
    table={}
    for n in (4,5,6):
        a,b,c=[sender_output(n,x) for x in "ABC"]
        assert a == (1,2,1),(n,a)
        assert b == (0,1,1),(n,b)
        assert c == (0,2,2),(n,c)
        # A/B old distinguishable/new identical; A/C converse.
        assert a[1]!=b[1] and a[2]==b[2]
        assert a[1]==c[1] and a[2]!=c[2]
        table[n]={"A":a,"B":b,"C":c,
                  "AB_bits_H251":1,"AB_bits_H253":0,
                  "AC_bits_H251":0,"AC_bits_H253":1}
    return table


if __name__ == "__main__":
    import json
    print("H255_EXACT "+json.dumps(prove(),sort_keys=True))
