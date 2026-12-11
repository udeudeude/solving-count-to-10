# H471: self-certifying two-round obsolete-order information channel

**2026-12-10 Eastern, original one-card STANDARD FOUR/FIVE/SIX.** This exact theorem refines H470's preregistered warning: **an ineligible sender cannot fake the properly defined two-round public signature**. This does not by itself make the signaling policy free or competitively useful.

## Formal claim: public verification without hand revelation

At a preagreed public signal phase beginning with required target t, designate an identifiable seat s. Let C_s be its complete private remaining multiset immediately BEFORE this phase. Set

    Eligible(C_s,t) iff there are distinct a,b in C_s with a < b < t.

If eligible, the sender commits two *different* cards strictly less than t for its next two full simultaneous rows, in **ascending** order for message bit 0 and **descending** order for message bit 1. The pair may be chosen by an arbitrary deterministic preagreed rule, e.g. the two lowest distinct obsolete ranks. If ineligible, the sender follows some defined fallback policy and cannot produce the valid signal signature.

At the end of the second row, all receivers can inspect the sender's TWO attributable public ranks x and y, plus the first row's public starting target t. They accept a signal *if and only if*

    x < t, y < t, and x != y.

They decode 0 when x < y and 1 when x > y. If the signature is absent, they decode an erasure (no claim about whether the sender tried to signal). These checks are purely public, so **no hidden-hand access** is required.

### Proof: zero false positives

Cards are never drawn or transferred during the game. Both x and y must have been in the sender's C_s at phase start, and each is strictly below the publicly observed initial target t. Their inequality proves the sender held at least two *distinct* obsolete ranks at the beginning. Hence an ineligible sender cannot emit a passing signature. If an eligible sender obeys the two-row commitment and the second row actually occurs, the signature always passes and its strict ordering recovers the chosen bit exactly. The channel is an authenticated, zero-error *conditional* one-bit channel with a possible erasure if the game ends before completion or the sender does not follow the code.

### Proof: fixed-other-action counting neutrality

If every OTHER seat's actions in these two rows are held fixed while the sender reverses its two obsolete cards, the starting target and first-row singleton needed-rank counts are identical. At row two its remaining obsolete card is also below the (nondecreasing) target. Therefore both after-row targets match, and all players have the same remaining cards after two rows. This is H470's exact commutation lemma.

### What the theorem does NOT establish

1. It does not guarantee that the sender's precommitted obsolete choices match the champion's preferred choices. Imposing the phase can lose victories compared to H384/H398/H196, even if swapping the two chosen obsolete cards is neutral.
2. Other seats can interpret the sender's FIRST public card and respond differently in the second row, invalidating the fixed-other-actions assumption. A prospective team code must freeze or correctly account for such response.
3. The message becomes decodable only AFTER the second public reveal. There must still be a live later round for an action to exploit it. Eligibility is PRIVATE at the beginning but retrospectively PUBLICLY CERTIFIED from the two observed ranks.
4. The zero-error statement assumes each designated eligible sender follows its preagreed ordering rule. A deliberately noncompliant sender can send the opposite bit, as for any signaling protocol. If the game ends before row two, no valid signature has been completed.
5. This is a mathematics and communications theorem, not evidence that enough strategically useful private bits can be delivered at no opportunity cost, or that an actually playable champion improvement has been found.

## Independent skeptical verification

[h471_verified_order_decoder.py](h471_verified_order_decoder.py) implements this public-only decoder and the mathematical claim. [test_h471_verified_order_decoder.py](test_h471_verified_order_decoder.py) exhausts short rank multisets for ineligible no-false-positive, verifies eligible bidirectional decodes, and constructs physical original-deck 4/5/6 witnesses and adversarial singleton row sequences. It never allows a live policy to read other hands.

**Research direction:** H470's original-game census quantifies how frequently these opportunities EXIST. Test prospective sender election, two-round frozen response charts and meaningful messages such as impending monopoly/collision ownership, compare matched original victories on both development blocks per count, and independently verify all signal erasures and downstream response behavior before using any untouched championship holdout. Three-player two-distinct-card remains secondary. No rewrite of the December 2–8 pilot.
