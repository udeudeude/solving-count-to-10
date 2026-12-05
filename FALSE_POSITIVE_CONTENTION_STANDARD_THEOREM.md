# H103: Why a seemingly optimal contention rate can be disastrously wrong

2026-12-05. Exact model theorem plus new 4/5/6 STANDARD physical-deal
research design. H100 was deliberately conditioned on **oracle knowledge
of who can rescue a physical ending**. Players do not have that knowledge.

Suppose that exactly k contenders are genuinely capable of rescuing the
opening by taking their one-seat alternate action, but a simple local cue
(such as "I privately hold the current target") also attracts f additional
**false-positive** contenders. All k+f independently transmit with
probability q, and a successful intervention requires exactly ONE true
contender and ZERO false contenders to transmit. Then:

    P(correct singleton | k,f,q) = k q (1-q)^(k+f-1).

For k>=1, k+f>=1, differentiate:
    dP/dq = k (1-q)^(k+f-2) [1-(k+f)q].

The unique interior optimum (or endpoint when k+f=1) is
**q*=1/(k+f)**, *not* 1/k. Thus an oracle-optimal q about 0.55
from H100 can be entirely wrong when non-rescuing target holders
are mistakenly admitted to the contention set. For example, with two
actual rescuers and four false positives, q*=1/6 and
P(correct singleton)=2*(1/6)*(5/6)^5, approximately 0.134.
With no false positives, k=2 instead gives q*=1/2 and success 0.5.
These are exact **model** results, not playable win frequencies.

Important limitations: The *necessary* actual situation also includes
simultaneous compulsory fallback cards, and multiple attempts might still
succeed if different needed ranks are presented. Moreover, the H100 policy
uses a public deterministic SHA-256 hash of public history, not genuinely
independent private coins conditional on that history. Therefore no exact
Bernoulli probability is claimed for the real H100 game policy.

[proxy_contention_standard.py](proxy_contention_standard.py) independently
audits legal actual source-engine champion deals and at the last opening
constructs the H100-assist local candidate set using ONLY each seat's own
target card, publicly seen card multiplicity and its incumbent action
(computed legally). The *outside oracle* alone compares those candidates
with all full-information H98 single-seat rescue alternatives. Reports true
and false candidates, completely missed target-proxy rescue opportunities,
pairwise frequencies of k/f, and idealized Bernoulli expectations.

The only robust way to convert this diagnostic into an improved strategy
is to identify a better *locally observable* proxy for positive marginal
winning value; simply reading actual oracle membership would be a hidden
hand leak. Test on NEW paired physical DEVELOPMENT seeds, freeze independent
holdouts only after a meaningful win-rate benefit.

Falsifiable hypothesis **H103:** A large fraction of H98 single-seat
rescue opportunities are either unreachable by the naive target-holding
proxy or flooded by false-positive candidate seats, explaining why H100's
full-game win rates may diverge from its seemingly attractive oracle
contention model. No champion change follows from this theorem.


## Independent exact physical results, 2026-12-05

[All seven H103 verification and development jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47536441979). Each PRIMARY count used two distinct and untouched-for-this-experiment physical **development** cohorts, evaluating only after a legal champion game:

| STANDARD | Sampled source deals | All one-seat omniscient rescue defeats | Some *correct* own-target assist | None |
|---|---:|---:|---:|---:|
| FOUR | 480 | 31 | 4 | **27 (87.1%)** |
| FIVE | 400 | 70 | 22 | **48 (68.6%)** |
| SIX | 400 | 71 | 15 | **56 (78.9%)** |

Real contenders play only from their own hand, but the *outside auditor* labels correctness by full information. This is NOT a live hand leak. Distinct candidate-seat counts (not deals) were: useful target-assist FOUR8, FIVE31, SIX25; false-positive target-assist FOUR4, FIVE24, SIX24. In some cases both helpful and unhelpful target-holders coexist; in most rescues not one target-assist succeeds. Thus the main identified inadequacy of this simplistic H100 strategy is failing to select the *right rank* for the altered opening, not just an excessive attempt probability.

The model theorem's q*=1/(k+f) remains correct in its explicitly unrealistic independent-Bernoulli, exact-one-true-attempt framework. These observed proxy counts are NOT probabilities of actual H100 victories. Full paired **playable** H100 development on disjoint seeds found every public-hash assist/defer/both arm below the appropriate champion. No champion changes; focus next on legitimate all-rank posterior-conditioned actions and coordinated remaining-round plans.
