# H95: The two-round anonymous counting cut, an exact public-versus-private obstruction

**Scope:** One-card-per-active-player STANDARD; three physical copies of each number 1..10; public attributable simultaneous plays. The *anonymous relaxation* temporarily ignores which player holds which unplayed card. It is **not a playable policy**, because players cannot assign opponents' choices.

## Necessary and sufficient cut theorem

Suppose target is t, the next two rounds contain a and b compulsory single-card reveals, and a+b cards remain. Let c(v) in {0,1,2,3} be the public number of surviving physical copies of v. If any still-needed v in {t,...,10} has c(v)=0, victory is impossible.

Otherwise let k=11-t and S=sum(c(v), v=t..10). For each cut j=0..k, count the first j still-needed numbers in round one and the remaining numbers in round two. The first round must contain exactly one copy of each number in the prefix, and the second exactly one copy of each number in the suffix. Therefore the number of **non-obsolete** cards required in the first round is

    F(j) = j + sum(c(v)-1 for v=t+j..10).

All copies of previously counted numbers can occur in the other round; all copies of yet-unneeded numbers can occur in round one. The O=a+b-S already obsolete cards are free fillers. Consequently **an anonymous winning partition exists if and only if**

    S-b <= F(j) <= a

for at least one j in {0,...,k}. This is a finite exact theorem, not a simulation heuristic.

**Proof of sufficiency:** Put one copy of each first-j number in the first round, and its surplus copies in the second. Put one copy of each suffix number in the second round, and its surplus copies in the first. Use obsolete cards to fill the first round to a and the second to b. Counting in the first round reaches at least the planned cut; should it accidentally advance further, that is harmless, since the remaining suffix still appears exactly once in the second. Counting therefore reaches 11 by the end of the second round. **Necessity:** In any winning partition, the values counted during the first round form a contiguous prefix and must occur exactly once in that round. Every later needed value occurs exactly once in round two, fixing F(j); any other first-round cards must be obsolete.

## Unexpected equal-hand corollary

For FIVE and SIX STANDARD, the final two rounds both have a=b=m. Because each needed value has at most three copies,

    F(j+1)-F(j) = 2 - c(t+j) in {-1,0,1}.

Moreover F(0)=S-k and F(k)=k. If k <= m then F(0)>=S-m and F(k)<=m; if k >= m the inequalities reverse. Thus the one-step integer path F(j) **must intersect [S-m,m]**. Therefore:

**For FIVE and SIX, preserving at least one copy of every still-required number is sufficient for an anonymous two-round winning schedule, for every physically possible residual multiset.**

This is an exact structural result about the *anonymous* relaxation. It does **not** mean real privately owned hands are winnable; seat-specific cards can make every one of the 2^m physically legal binary action profiles lose. Existing full-information terminal oracles measure that separate obstruction.

## FOUR's asymmetric exception

FOUR's final two rounds have capacities a=4,b=2, because the 8/8/7/7 deal leaves seats 2 and 3 inactive in the last round. The equal-round corollary fails. Exhaustive enumeration over **all 4,455** valid six-card residual multisets and all 2,827 target/multiset pairs with an intact needed suffix identifies **exactly four impossible anonymous states**, all target t=8, with numbers 1..7 absent from the residual and (c8,c9,c10) one of:

    (2,2,2), (2,3,1), (3,1,2), (3,2,1).

These inventories retain every necessary number, yet cannot count to 11 in the mandatory 4+2 schedule. This is a genuine aggregate capacity obstruction, independent of private ownership, unlike the earlier individual last-copy pigeonhole certificate.

## Independent exhaustive corroboration

The [C++ exhaustive census](terminal_cut_balance_census.cpp) compares two independent implementations, evaluating the O(10) cut condition against an explicitly enumerated two-round card partition using singleton counting. It covers EVERY inventory vector in {0,1,2,3}^10 with the correct two-round residual size and EVERY target with all required values present, not random samples:

| STANDARD | Valid residual inventories | Intact-suffix target states | Anonymous-impossible despite survival |
| --- | ---: | ---: | ---: |
| FOUR (4+2) | 4,455 | 2,827 | **4** |
| FIVE (5+5) | 44,803 | 55,495 | **0** |
| SIX (6+6) | 82,885 | 137,302 | **0** |

The [Python skeptical tests](test_terminal_cut_balance_standard.py) separately re-enumerate labeled physical card subsets and compare the theorem. The [physical-deal atlas](terminal_cut_balance_standard.py) goes further: it compares the *public anonymous* bound, a distinct *omniscient ownership-respecting* bound, and the legal champion on identical physical deals, recording the first round at which essential numbers disappear. Actual hidden cards enter only outside the playable policy; neither bound is a strategy.

## Wild hypothesis H95, falsifiable population forecast

Publicly irreversible losses in FIVE and SIX fall entirely into **exhaustion** (some necessary number has no unplayed copies). All other fixed-opening unwinnable cases must be caused by private physical ownership. The theorem makes this distinction exact. The untested empirical question is their **relative frequency** among champion losses and whether conserving early copies yields more actual victories than maximizing early count advances. Record paired cohorts and specific physical witnesses, not merely model calculations; do not promote a strategy based on a relaxed oracle.
