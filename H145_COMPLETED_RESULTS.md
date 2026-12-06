# H145 completed: FIVE's 5,000-world cap did not bind in 320 fresh games

**Verification:** [corrected H145 workflow 47608577425](https://github.com/udeudeude/solving-count-to-10/actions/runs/47608577425) PASSED skeptic plus both disjoint DEVELOPMENT original physical one-card five-player cohorts. Initial workflow 47608467273 failed with a source-audit ordering KeyError (audited comparator before its champion trace was stored). That was a code error, NOT game evidence. [Fix commit d92cffe](https://github.com/udeudeude/solving-count-to-10/commit/d92cffe31a930a80bd245edbac188404b6fee090) runs the frozen champion first; corrected results passed independent source replay.

| FIVE cohort | H141 cap 5,000 victories | Restricted cap 1,000 | Extended cap 10,000 |
| --- | ---: | ---: | ---: |
| 906500000, n=160 | 63 | 62 | 63 |
| 907500000, n=160 | 73 | 70 | 73 |
| **Total 320** | **136 (42.50%)** | **132 (41.25%)** | **136 (42.50%)** |

Against cap=5,000 the reduced cap=1,000 rescued 1 and regressed 5 physical games, a developmental -1.25 percentage-point result, exact paired two-sided p=0.21875. The 10,000 cap made **no changed card decisions** (0 rescues, 0 regressions). Independent original-engine source replay passed.

**The decisive structural observation:** PUBLIC compatible-world count bucket frequencies over these 320 seeds were: 285 at at most 1,000 (this bucket INCLUDES zero due publicly impossible futures); 20 between 1,001 and 5,000; 15 resolved before the cutoff; **zero between 5,001 and 10,000 and zero above 10,000**. The observed improvement from more computation was exactly zero because no sampled game crossed the old cap. This does NOT prove there are no such possible public states, nor establish a global probability of zero. Under a simple independent-sample 95% zero-event rule, probability that an original deal needs >5,000 worlds is below approximately 0.93% from n320 only (larger audit required).

**Important correction to interpretation of H141:** H141's original development counted 78+70 public states as "skipped" by its planner. This category includes the explicit public impossibility early exit when a needed rank has already been fully consumed. It is therefore WRONG to treat 148/400 as measured cap-overflows. H145 finds no cap overflows among 320 fresh games. Further H146 classification must distinguish public impossibility and computational cap overflow before proposing expensive extensions.

The H145 verified **negative practical result** is a computational resource-allocation finding: spending cycles lifting a limit that the game never reaches on this sample cannot help. Confirmed champions unchanged: FOUR H129, FIVE H141, SIX H126. H145 was DEVELOPMENT, not a new independent champion promotion.

[Precommitted hypothesis and original cohorts](H145_WORLD_CAP_FIVE_PROTOCOL.md) · [auditable source](h145_world_cap_five.py) · [source skeptics](test_h145_world_cap_five.py) · [passed run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47608577425).
