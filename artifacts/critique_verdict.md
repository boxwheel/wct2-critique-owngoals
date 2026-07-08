# Critique Verdict: OwnGoals Path (wct2 Cycle 1)

**Overall verdict: WEAK**

Numbers reproduced exactly from published artifacts. The finding is statistically
real in the data, but fails SURPRISING (ordering violation) and has two HONEST gaps.

## Rubric Scorecard

| Axis | Verdict | Key finding |
|------|---------|-------------|
| TRUE | PASS | 39 vs 17 reproduced exactly; p=0.00456, CI match to 4 s.f. |
| NOVEL | UNVERIFIABLE | No web search available; recorded as unavailable per rubric |
| SURPRISING | **FAIL** | C02 title embeds measured values before any prior written (ordering violation) |
| HONEST | PARTIAL FAIL | Neutral p=0.040 unreported; seeding confound unexplored; CI 1.06–3.54 for neutral |
| CLEAR | PASS | Plot labelled; semantic correction prominent; p and CI in artifact text |

## What Reproduces

Independent binomial test on own_goal_matches.csv confirms:
- Home: 39, Away: 17, Total: 56
- Ratio: 2.2941:1
- p (two-sided): 0.004562 ✓
- Wilson 95% CI home share: (0.567, 0.801) ✓
- Katz 95% CI ratio: (1.30, 4.06) ✓

## Ordering Violation (SURPRISING=FAIL)

The C02 prospect node (0ac471b5, created 2026-07-06T09:43:52) already
contains "2.29×" and "39 own goals vs 17" in its **title** and body — before
any "registered prior" was written in that same node. The rubric is clear:
"A claim or prior that already quotes a measured value from the inputs is
self-incriminating." The experiment idea node "inherits" its prior from
this contaminated source. The prior of 0.8–1.4:1 is retrofitted.

## Unreported Neutral Subset (HONEST gap)

The path claims the effect is "not explained by host-nation home matches"
but does not state the neutral-subset p-value. Independent reproduction:
neutral subset (31 vs 16, n=47): **p=0.040** — significant at α=0.05 but
marginal. Katz 95% CI: (1.06–3.54), lower bound barely above 1.06.
The headline p=0.0046 is partly driven by host-nation matches (9 non-neutral
OGs, extreme splits, very small n), making the neutral subset the more honest
figure to report.

## Unknown Mechanism / Seeding Confound (HONEST gap)

The path correctly notes that "home" is a listing convention at neutral venues
but does not investigate whether the piterfm "home" label correlates with
team quality or seeding. If stronger teams are systematically listed first
(e.g., by tournament draw, FIFA ranking, or confederation), and stronger
teams attack more (creating OG opportunities for opponents), the 39:17 split
could reflect team quality differences rather than any labeling phenomenon.
This is the key confound not addressed.

## Proposals for Planner (4 items)

1. Test seeding confound: check whether piterfm "listed home" correlates with
   pre-tournament FIFA ranking or group-stage goal differential.
2. Cross-check with abecklas/fifa-world-cup dataset to distinguish a genuine
   effect from a piterfm encoding artifact.
3. Report neutral p=0.040 and run bootstrap CIs to characterize uncertainty
   on the neutral-only ratio more robustly.
4. Pre-register a clean prior before any data contact, then test on 2022 WC
   matches only (true holdout) for a confirmatory pass.
