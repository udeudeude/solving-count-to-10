# Adaptive obsolete alphabets and certified next-round target relay (Session 70)

## Scope

FOUR/FIVE/SIX STANDARD only: one simultaneous publicly attributable card per active seat, deck with exactly three of each value 1..10, no communication or hand reveal after dealing, uneven 8/8/7/7 FOUR hands. This describes a prearranged legal protocol. It does NOT prove a population victory-rate improvement.

## Theorem 1: public alphabet occupancy, with an important limitation

At a chosen slot, let m(v)=3 minus the publicly discarded copies of value v, N=sum m(v), and h the publicly known sender's current hand size. Consider uniformly redistributing these N labeled residual cards to the sender, **without conditioning on earlier policy decisions**.

For two distinct obsolete values a,b below the current target, the number of sender hands containing both values is exactly:

    S(a,b) = C(N,h) - C(N-m(a),h) - C(N-m(b),h)
             + C(N-m(a)-m(b),h).

Here C(n,h)=0 for n<h. Inclusion-exclusion proves the expression, and S divided by C(N,h) is the unconditional occupancy probability. Maximizing S among publicly surviving obsolete pairs therefore maximizes the *unconditioned* probability of holding both words. It is NOT the true posterior after publicly attributable strategy-dependent plays. The prearranged "maxprob" alphabet is the maximizer, "recent" takes the highest two surviving obsolete values, and "fixed" attempts 1 and 2. Tie-breaking is public.

## Theorem 2: exact zero-error erasure

The sender nominates a seat and round before dealing, with one of the public alphabet rules. If target is at least 3, the sender has at least four cards, **every other seat will still hold at least three cards in the following round**, and its ordinary action is already obsolete, it may transmit:

1. With both codewords a and b in hand, play a to certify that it has the current target, or b to certify absence of that target.
2. Without both codewords, replace any ordinary a/b play with a card outside the alphabet, a publicly unambiguous **erasure**.
3. Otherwise play the ordinary action.

Why an erasure is always available: without both values, at most three cards could all belong to the one available codeword, whereas sender has at least four. No nontransmitting hand can emit a codeword in an eligible public slot. A receiver decodes attributed a/b solely from prior public history, public hand size, public target and nominated codebook. It never needs opponents' private cards. True transmissions replace one obsolete card with another; therefore **immediate counting is invariant**. An erasure sentinel can change counting and may be harmful. Signal availability and net game gain are separate empirical questions.

## Theorem 3: conditional guaranteed target relay

A decoded ONE certifies that the sender retained at least one copy of previous target t. If the next public round still targets t, preagree that the sender plays t and all other players avoid t. At most two t-cards can be in other hands because the sender possesses one of the three physical copies. **The explicit public safety gate** also requires every other seat to have at least three cards on the relay round. This is necessary because FOUR deals unequally: if an eight-card sender attempts to signal in round index 4 (its fifth reveal), a seven-card opponent has only two cards in the following round and could hold both remaining target copies, so the supposed collision-free relay would be false without the gate. FIVE and SIX uniform hand sizes make this guard automatic when the sender still has four cards. With the guard, every opponent has a non-t choice. Exactly one t is revealed, and counting **must** advance beyond t. This is a conditional round-progress guarantee, not a guarantee of eventual victory.

## Test design and limitations

Source: [adaptive_obsolete_beacon.py](adaptive_obsolete_beacon.py).
A separate counterexample audit detected and repaired the late FOUR unequal-hand corner case before reporting results. The published fixed second-round cohorts are unaffected.

Skeptical tests: [test_adaptive_obsolete_beacon.py](test_adaptive_obsolete_beacon.py).
Frozen development workflow:
[adaptive-obsolete-beacon.yml](.github/workflows/adaptive-obsolete-beacon.yml).

The workflow studies 2,500 FOUR, 2,000 FIVE and 1,200 SIX identical physical deals per alphabet, then separately tests five-player 150 and six-player 75 full-game deals against their own correctly conditioned advanced incumbents. Full-game ablations include fixed codewords without response, fixed codewords plus response, recent plus response and hypergeometric plus response. Source-engine independent replay and true-deal posterior support are checked. These are DEVELOPMENT arms, not independent confirmatory champion tests.

**Unorthodox hypotheses ledger:** H70a, an adaptive public codebook may beat fixed 1/2 in true signal frequency; H70b, a signal about ownership of the stalled target might create guaranteed relay progress; H70c, choosing pairs by the exact *unconditioned* hypergeometric occupancy may be worse than merely choosing recent obsolete values once the true history-dependent policy likelihood is considered. Each can be falsified empirically. No oracle or retrospective full-hand selection is allowed inside a playable policy.

**Important falsification gate:** If additional genuine signals are overwhelmed by forced sentinels, their effects on progress, or zero informative ONE relay opportunities, reject the protocol as a champion regardless of its mathematical elegance. Record all negative outcomes rather than optimizing on untouched validation seeds.
