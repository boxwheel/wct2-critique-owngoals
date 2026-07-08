# wct2-critique-owngoals

Layer-3 Critique of the OwnGoals path in the wct2 FIFA World Cup campaign.

## What this does

Independently reproduces all statistics from the OwnGoals path result node
(3348bb9a-f8ed-4e71-8e84-dca17c6d7228) and audits the five-axis rubric.

## Key finding

**Overall verdict: WEAK.**

- TRUE: PASS — 39 vs 17 reproduced exactly; p=0.00456 confirmed.
- NOVEL: UNVERIFIABLE — no web search available.
- SURPRISING: **FAIL** — C02 prospect node title contained measured values before any prior was written (ordering violation per rubric).
- HONEST: PARTIAL FAIL — neutral-subset p=0.040 (not 0.0046) unreported; seeding confound uninvestigated.
- CLEAR: PASS — plot and artifact are well-labelled.

## Reproduce

```bash
pip install scipy matplotlib pandas
python3 src/critique_owngoals.py
```

Input: `data/own_goal_matches.csv` (published from github.com/boxwheel/wct2-owngoals)
Output: `artifacts/critique_verdict.md`, `critique_reproduction.json`, `critique_plot.png`
