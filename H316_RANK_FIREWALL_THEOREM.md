# H316: sharp universal first-round protected-rank firewall (2026-12-09)

## Statement (exact theorem, not a victory claim)

In original Hunter's Count to 10 STANDARD there are three physical copies of every rank, one *simultaneous* one-card play per active seat and publicly known initial hand sizes FOUR **(8,8,7,7)**, FIVE **(6,6,6,6,6)**, SIX **(5,5,5,5,5,5)**. Predeal, each protected rank is assigned at most **two publicly nominated singleton claimants**. A player may select a protected rank if (i) it holds at least two copies of that rank in its OWN private hand, or (ii) the seat is publicly nominated. All unprotected ranks are unrestricted. This never requires revealing a hand or communicating after dealing.

There is an explicit charter such that **every possible private hand has an authorized play**, and **no protected rank can have all its three copies played in the first round**. The number of simultaneously protected ranks is:

| STANDARD players | Exact first-round protected set | All first-round extinctions of protected ranks |
|---|---|---|
| FOUR | ranks **1..10** (ALL ranks) | **Impossible** |
| FIVE | ranks **1..8** | **Impossible** |
| SIX | ranks **1..6** | **Impossible** |

These are *sharp maxima for this specific fixed, at-most-two-singleton-nominee certificate architecture* with a one-seat rank1 nomination in FOUR/FIVE, two-seat rank1 nomination in SIX. This is **NOT** a universal upper bound on all conceivable no-discussion strategies, nor a theorem about victory by round 8/6/5.

## Proof and exact public witness charters

If a player holds >=2 of a protected rank r, at most one copy is outside its hand, and it can play only one card this round. Thus even if another player plays r, at most two r cards are revealed. If r is split 1+1+1 across three seats, only the at-most-two nominated singleton seats may reveal it. Therefore protected r never has three first-round plays.

For universal legality, let A_s be the set of protected ranks for which seat s is **not** nominated. If |A_s| is strictly smaller than the initial number h_s of cards held, and a player has no authorized action, every card in its hand must be a *distinct* singleton from A_s: duplicated ranks are authorized, and every unprotected/nominated rank is authorized. That would require h_s <= |A_s|, a contradiction. Hence the condition |A_s|<h_s suffices.

The exact witness charts are encoded as tuple entries in [h316_protected_rank_charters.py](h316_protected_rank_charters.py), with rank index starting at 1. Their number of nominated protected ranks per seat is:

- FOUR, 10 protected: degrees **(4,5,5,5)**, unauthorized counts (6,5,5,5), all below (8,8,7,7).
- FIVE, 8 protected: degrees **(3,3,3,3,3)**, unauthorized counts (5,5,5,5,5), all below six cards.
- SIX, 6 protected: degrees **(2,2,2,2,2,2)**, unauthorized counts (4,4,4,4,4,4), all below five cards.

FOUR rank1 nominee is seat0; FIVE rank1 nominee is seat0; SIX rank1 nominees are seats0 and3. Every rank1 player holding two/three private copies claims 1. Thus first-round rank1 uniqueness is preserved against an otherwise identical low/high H300-style claimant charter. Nonclaimants choose among the remaining authorized own cards.

### Sharpness *within this architecture*

For n equal-hand seats each with h cards, k protected ranks, and at most two nominee seats per protected rank, every seat requires >= k-(h-1) nominations for universal safety: otherwise it could hold h **distinct unauthorized** protected ranks, a physically possible private original deal, and have no legal action. This requires n(k-h+1)<=2k.

FIVE: h=6, n=5, k=9 would require 5*4=20 appointments, but only 18 are permitted (17 with the fixed one-seat rank1), impossible. SIX: h=5, n=6, k=7 would require 6*3=18 appointments, but at most 14 exist, impossible. FOUR already protects every rank, so cannot exceed ten. For FIVE/SIX the explicit witness charts meet the respective maxima, proving tightness under the stated charter model.

Independent [skeptical tests](test_h316_protected_rank_charters.py) exhaustively examine **52,890 FOUR, 22,275 FIVE, and 11,412 SIX legal single-seat multiplicity vectors across all seats**, in addition to fresh entire original physical decks and the frozen H314 first-round reference. The logical theorem does not depend on any Monte Carlo study.

## Genuine original-deck opening-only experiment (observations, not proof of winning)

Local self-contained research code used the original shuffled 30-card layout, all seats and legal own-card-only action choices, with disjoint development ranges **2815160000..2815209999** (SIX 50,000), **2815250000..2815289999** (FIVE 40,000), **2815350000..2815389999** (FOUR 40,000). Scripts and exact counters are archived in [H316_OPENING_CENSUS.json](H316_OPENING_CENSUS.json). The newly committed repository source independently reproduces these public-charter modes; five/four baseline comparator is explicitly not H216/H262. Modes were explored in development and are not pristine independent confirmation.

| Players | Duplicated-card/cyclic mode first-round triple extinctions | First-rank uniquely counted | Rank 1 and 2 both uniquely counted |
|---|---:|---:|---:|
| FOUR, 40,000 | **0** | 30,439 | 10,675 |
| FIVE, 40,000 | **105** (only ranks9..10) | 28,020 | 10,779 |
| SIX, 50,000 | **282** (only ranks7..10) | 31,537 | 17,215 |

For a *paired independent opening replication against H314* on the identical SIX 50,000 physical development deals, H314 high had 1,723 future-rank triple extinctions against 282 for H316 duplicate/cyclic: **1,701 prevented and 260 induced**, exact two-sided paired p = **5.0671e-259** (uncorrected diagnostic comparison). H314 low had 3,477 vs 282 (3,437 prevented, 242 induced). All arms uniquely counted rank1 on exactly the same 31,537 deals; thus the difference is a real distributional change, not a rank1-success denominator artifact. The independent first-round reimplementation was first checked against H314's **four completed original source cohorts**, matching all reported rank1-uniqueness, rank1 triple, and future-rank triple counts exactly.

**Crucial limitation:** Zero first-round extinction protects no rank against multi-round cumulative exhaustion, may sacrifice public counting momentum, and does not determine complete-game wins. As H314 demonstrates, no rank1-only proxy can promote a champion. H317 is a preregistered, original-engine, exact-posterior complete-game test designed to falsify the more ambitious hypothesis.

## Unexpected theoretical implication

In FOUR, it is mathematically possible to prevent **every** possible first-round catastrophic three-copy simultaneous discard without postdeal messages, without changing the designated one-seat rank1 first-turn claimant rule. In larger groups, a sharp seating-coverage obstruction appears. The relevant currency is not merely an individual player's private numerical monopoly; it is the **degree distribution of predeclared public nominator seats**. The charter is a small combinatorial block design, an unexpected connection between card coordination and covering designs.
