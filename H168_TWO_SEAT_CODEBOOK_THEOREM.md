# H168: exact two-seat public-codebook reduction

**Status:** Algebraic theorem with executable exhaustive checks in `test_h168_block_codebook_six.py`. The separate numerical H168 original-physical deal experiment must be completed and checked before any empirical conclusion.

## Theorem

Let public history \(h\) and original physical-deal posterior \(\mu(w\mid h)\) be fixed. Each seat \(s\) receives precisely one remaining private-pair information set \(p_s(w)\). The baseline fourth-round action is \(a_s(p_s)\), and its alternative is \(b_s(p_s)\). Hold all but distinct seats \(i,j\) fixed. Define \(F(w,S)\) as the ultimate success indicator if each information-set entry in set \(S\) is switched, and let \(V(S)=\sum_w \mu(w\mid h)F(w,S)\).

For every specific world \(w\), **at most one** information-set entry from seat \(i\) can be relevant and similarly at most one from seat \(j\). Thus any set of flips \(X\) in seat \(i\) and \(Y\) in seat \(j\) has exact conditional expected gain

\[
V(X\cup Y)-V(\varnothing)
= \sum_{x\in X} d_x+\sum_{y\in Y} d_y
 +\sum_{x\in X}\sum_{y\in Y}I_{xy},
\]

where \(d_x=V(\{x\})-V(\varnothing)\) and \(I_{xy}=V(\{x,y\})-V(\{x\})-V(\{y\})+V(\varnothing)\). All pairs of different information sets **within the same seat** are mutually exclusive and therefore have zero interactions. No three-way interaction can arise when switching only two seats.

Fixing a candidate \(X\), every element \(y\) contributes independently
\[
d_y+\sum_{x\in X}I_{xy}.
\]
It is therefore globally optimal to choose \(Y\) containing precisely those \(y\) with positive contribution (with any convention on ties). Enumerating all \(2^{|X_{\mathrm{possible}}|}\) configurations of the smaller seat, and choosing the best response in the other, yields the **global maximum among all bilateral codebook alterations** for that fixed pair of seats and fixed other four codebooks. Repeating for all 15 seat pairs yields the optimal alteration involving at most two seats.

The theorem applies unchanged to 4- and 5-player STANDARD, and to unequal hand sizes or inactive seats, provided each player observes one private information set at a time and a fixed public predeal policy is followed. It does **not** make H168 implementation optimal on histories where its enumerated set exceeds the registered 12-bit search bound.

## Limits

1. The objective is conditional expected victory given the entire public transcript and the frozen original-deal posterior. A better expected score need not outperform on every actual deal.
2. A protocol changing the *opening* requires reconditioning the original-deal posterior on that changed policy. H168 retains H126's exact three-round opening.
3. The theorem optimizes only two seat tables while the other tables remain frozen. General six-seat optimization can contain three- through six-way interactions and arbitrarily hard local optima.
4. This search is offline/public at the onset of round four; each player's actual action uses only their own two cards and the same public history. The analysis uses hypothetical hands, not the actual other five private hands.
5. If there are more than 12 active information-set bits in the smaller seat, H168 ranks and restricts its enumerated candidates. The fallback still includes H165's best 2-entry gain but is not a certified global optimum.

## Counterintuitive prediction

A two-player coalition should coordinate **multiple responses to hypothetical cards it will never simultaneously hold**. Although those private information sets are mutually exclusive, the optimal mapping can involve simultaneous changes to many such possibilities. This is not post-deal communication; all possible branches are fixed publicly in advance.

An elementary strict example uses three hypothetical entries: \(a,b\) for one seat, \(c\) for another. Take single-entry gains \(-2,-2,-2\), pair interactions \(I_{ac}=I_{bc}=+4\). No single or two-entry flip earns a strict gain, but switching all three earns \(+2\). H165 cannot discover that coalition; the H168 two-seat block optimization can. It is a mathematical counterexample, **not an observed game advantage**.
