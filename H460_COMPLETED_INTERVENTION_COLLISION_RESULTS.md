# H460 completed: exact singleton cancellation and independent 3,600-deal 4/5/6 intervention forensics

**December 10, 2026 (Eastern).** All **seven H458 focused original replay / skeptical jobs PASSED** ([run 48690202766](https://github.com/udeudeude/solving-count-to-10/actions/runs/48690202766)); the independent **H459 source-byte, pooled arithmetic and deliberate-tamper verification PASSED** ([run 48690472757](https://github.com/udeudeude/solving-count-to-10/actions/runs/48690472757)). The older H456 standalone full original H455 archive/mirror/tamper audit also finally **PASSED ALL SEVEN jobs** ([run 48681627976](https://github.com/udeudeude/solving-count-to-10/actions/runs/48681627976)). No original source outcomes changed.

## Executive finding

**84/84 observed broadcast-policy regressions across FOUR, FIVE and SIX come from an exact, immediately classifiable target-multiplicity failure:** **81** added a second (or further) copy to a previously unique current target, and **3** played the third and FINAL copy into a row where two target copies were already colliding, irreversibly extinguishing that rank. All **nine broadcast rescues** created a new singleton where the incumbent row had no current target.

These are exact **POSTGAME explanations**, identified using simultaneously revealed row outcomes, **NOT signals available to agents before revealing their cards**. The named mechanisms are results of independently reconstructing actual original deals and full legal histories. They do not prove that players can anticipate the right rescue action from their restricted private/public information. Crucially, all 27 FIVE broadcast regressions required just one altered seat; blaming simultaneous *volunteer-volunteer* conflict would be wrong.

## H459 four-block disjoint-development paired comparison

The two earlier H450/H455 experiments each supplied two **distinct 300-original-game blocks** for every player count. H450's historically latent guard mismatch was never exercised in the actual H450 original deals, and H455's strict and old-policy outcomes/changed bits were identical on every separately sampled H455 deal. The cross-experiment descriptive pooling therefore assesses actually equivalent interventions, but **was assembled retrospectively**, after seeing the prior negative results. It is not a prospectively predeclared confirmation experiment.

| Original STANDARD | Qualified champion /1200 | One public nominee /1200 | Nominee rescue / regress (exact p) | All eligible responders /1200 | Broadcast rescue / regress (exact p) |
|---|---:|---:|---|---:|---|
| FOUR | **947** | 935 | 1 / 13 (0.00183105) | 912 | 0 / 35 (5.82×10⁻¹¹) |
| FIVE | **635** | 631 | 0 / 4 (0.125) | 608 | 0 / 27 (1.49×10⁻⁸) |
| SIX | **292** | 292 | 3 / 3 (1.0) | 279 | 9 / 22 (0.02945) |

The p values are exact two-sided discordant-pair binomial arithmetic, **exploratory given retrospective pooling**. They do not replace the distinct preregistered trial outcomes and gates. Four independent blocks per count are explicitly preserved in [H459 verified original-byte report](H459_VERIFIED_PAIRED_META.json). In particular SIX's first H450 block favored broadcast (6 rescues/3 regressions) but its other three blocks did not, so a blanket assertion of benefit would be untenable.

## H458 physically verified mechanism breakdown

| Broadcast, among regressions | FOUR | FIVE | SIX | All |
|---|---:|---:|---:|---:|
| Old target singleton destroyed by additional target play | **35** | **25** | **21** | **81** |
| Already-colliding target exhausted by third and last copy | 0 | 2 | 1 | **3** |
| Other or unclassified regression | 0 | 0 | 0 | **0** |
| Total regressions | 35 | 27 | 22 | **84** |
| Actual rescues by newly creating unique target | 0 | 0 | 9 | **9** |

The **nominee** interventions separately lost 20 old wins and rescued 4, with **all 20 regressions** destroying an incumbent singleton and **all four rescues** creating a fresh singleton. Cases overlap between nominee and broadcast arms and should not be mistaken for independent games. The two previous full source archives contain 3,600 distinct original deals (1,200 per player count); the H458 independent forensics reconstructed **195 changed strategy/deal cases**, replaying champion and challenger through legal original-deck physical rules, and compared them with the immutable archived individual winner and changed bytes. Every other unchanged case retained the original outcomes previously independently audited across all 3,600 deals.

### Two exact theorems, not statistical hypotheses

**1. Final-round cancellation.** For any last simultaneous one-card round in which an incumbent strategy wins from target `t`, the team must play `t` exactly once. If another player changes any non-`t` card to `t`, it makes the target nonunique, so victory becomes impossible. For FOUR H450/H455, this describes every observed seventh-round regression, **35/35 broadcast and 13/13 nominee**. There is no eighth round: FOUR uses 8/8/7/7 initial deal, seven complete rounds, two cards permanently unused.

**2. Three-copy extinction.** If a row targeting `t` plays all three original copies of `t`, the target cannot be unique that round and none remains for a later round. The game is irrevocably lost. Actual ORIGINAL witnesses: FIVE seeds `20407150236` and `20407151277`, and SIX seed `20407361039`, all changed current-target multiplicity from **2 to 3**, preventing otherwise winning incumbents. This is not merely a two-player concurrency problem: each case involved **one** overriding seat.

### An exceptionally informative converse witness

FOUR seed **`20407140095`**: after identical champion opening history, H450's **single public nominee** changed a current-target-8 row from **zero 8s to one 8**, achieving a **new victory**. H450 **broadcast** let **two eligible seats** inject an 8, changing **zero to two 8s** and failing to rescue. Thus concurrency can indeed destroy a particular rescue, while the overwhelming majority of observed original regressions came from *one* seat disrupting a different **unchanged** teammate's singleton.

### Private certificate distinction

For seat `s`, target `t`, publicly played copy count `c_t`, and its own remaining target multiplicity `m_{s,t}`, the number `3 - c_t - m_{s,t}` is an exact (not merely probabilistic) bound on all **opponents' physical target copies**. When zero, no other seat can collide by playing `t`. But a no-collision certificate is **not** a victory certificate: shifting the target may spoil the needed final-round schedule (the previously proved H422 counterexample), and agents still lack others' impending actions. H458 verified this copy arithmetic against privately known originals *offline only*.

## Integrity, judgment, and handoff

- All original interventions remained legal, using only own hands, publicly attributable prior plays, deterministic public nominee, and a frozen incumbent. The H458/H459 analysts may inspect complete hands **after** selecting archived development seeds only to verify causality; no live policy reads an opponent's private cards. H450/H455 were not rewritten.
- [H458 frozen theorem and protocol](H458_FROZEN_INTERVENTION_CANCELLATION.md), [source](h458_intervention_collision_forensics.py), [skeptical tests](test_h458_intervention_collision_forensics.py), and [immutable case record](H458_VERIFIED_INTERVENTION_CASE_RECORDS.json); [H459 independent recomputation](h459_paired_meta_standard.py), [source tamper tests](test_h459_paired_meta_standard.py), and [all-block pooled record](H459_VERIFIED_PAIRED_META.json).
- The historical seven-day December 2–8 pilot should still be judged by its actual prior original-champion improvements for FOUR/FIVE and unchanged SIX, rather than hours, runs, or reanalyses. H458/H459 add **mechanistic understanding**, not a new playable win or independent prospective achievement.
- **Next substantive hypothesis:** Instead of public stock or nomination, require a *legal, correctly conditioned joint-action prediction* that identifies a target absent from teammates' planned **simultaneous plays**, especially FIVE's fifth and SIX's fourth rounds and FOUR's earlier sixth. This requires team policy-aware original-deck posterior and a preagreed decision chart rather than retrospective knowledge; test candidate protocol separately in new disjoint paired 4/5/6 original games and protect untouched championship holdouts. Further undirected public-filler retuning would ignore this exact failure diagnosis.

**Qualified champions unchanged: FOUR H384, FIVE H398, SIX H196.** No THREE optimization, no virgin champion holdouts consumed, and no unqualified promotion.
