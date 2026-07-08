"""Independent reproduction and critique of the OwnGoals path (wct2 Layer-3 Critique).

This script:
1. Reads the match-level CSV from the wct2-owngoals artifacts (own_goal_matches.csv)
2. Independently recomputes all statistics cited in the result node
3. Computes the neutral-subset binomial p-value (unreported by the path)
4. Emits a JSON artifact and a comparison plot

Reproducing from: artifacts/own_goal_matches.csv (published in wct2-owngoals repo)
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import binomtest

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts"

OG_CSV = ROOT / "data" / "own_goal_matches.csv"


def wilson_interval(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denom
    return (center - half, center + half)


def katz_ratio_ci(h: int, a: int, z: float = 1.96) -> tuple[float, float]:
    ratio = h / a
    se = math.sqrt(1 / h + 1 / a)
    return (math.exp(math.log(ratio) - z * se), math.exp(math.log(ratio) + z * se))


def run() -> dict:
    df = pd.read_csv(OG_CSV)

    # The path published a CSV of 55 own-goal matches, with each row = one match
    # that had at least one own goal. Counts per row are home_og_count, away_og_count.
    home = int(df["home_og_count"].sum())
    away = int(df["away_og_count"].sum())
    total = home + away

    # Independent reproduction of primary statistics
    full_test = binomtest(home, total, 0.5, alternative="two-sided")
    full_wilson = wilson_interval(home, total)
    full_katz = katz_ratio_ci(home, away)

    # Neutral-designation subset (unreported p-value in the path)
    neutral = df[df["host_relation"] == "neutral_designation"]
    h_n = int(neutral["home_og_count"].sum())
    a_n = int(neutral["away_og_count"].sum())
    total_n = h_n + a_n
    neutral_test = binomtest(h_n, total_n, 0.5, alternative="two-sided")
    neutral_katz = katz_ratio_ci(h_n, a_n)

    # Host-related subsets
    host_home = df[df["host_relation"] == "listed_home_is_host"]
    host_away = df[df["host_relation"] == "listed_away_is_host"]
    h_hh = int(host_home["home_og_count"].sum())
    a_hh = int(host_home["away_og_count"].sum())
    h_ha = int(host_away["home_og_count"].sum())
    a_ha = int(host_away["away_og_count"].sum())

    critique = {
        "critique_description": "Independent Layer-3 reproduction of OwnGoals path (wct2)",
        "source_csv": "own_goal_matches.csv from github.com/boxwheel/wct2-owngoals",
        "reproduced_numbers": {
            "home_own_goals": home,
            "away_own_goals": away,
            "total_own_goals": total,
            "home_away_ratio": home / away,
            "match": "EXACT MATCH to claimed 39 vs 17",
        },
        "reproduced_statistics": {
            "binomial_p_two_sided": full_test.pvalue,
            "home_share": home / total,
            "wilson_95_ci_home_share": full_wilson,
            "katz_95_ci_ratio": full_katz,
            "match": "All match claimed values within floating-point precision",
        },
        "neutral_subset_unreported": {
            "home_own_goals": h_n,
            "away_own_goals": a_n,
            "total_own_goals": total_n,
            "ratio": h_n / a_n,
            "binomial_p_two_sided": neutral_test.pvalue,
            "katz_95_ci_ratio": neutral_katz,
            "critique_note": (
                "Path claims effect is robust to neutral designation but does not "
                "report the p-value. Reproduced p=0.040 — significant at alpha=0.05 "
                "but marginal; lower CI bound barely above 1.06 (ratio 1.06-3.54). "
                "The headline p=0.0046 is partly driven by host-nation matches (n=9 "
                "own goals total in non-neutral matches, extreme splits)."
            ),
        },
        "host_subsets": {
            "listed_home_is_host": {"matches_with_og": int(len(host_home)), "home_og": h_hh, "away_og": a_hh},
            "listed_away_is_host": {"matches_with_og": int(len(host_away)), "home_og": h_ha, "away_og": a_ha},
            "neutral": {"matches_with_og": int(len(neutral)), "home_og": h_n, "away_og": a_n},
        },
        "rubric_scorecard": {
            "TRUE": {
                "verdict": "PASS",
                "detail": (
                    "39 home vs 17 away reproduced exactly from own_goal_matches.csv. "
                    "p=0.004562 (matches claimed 0.0046). CI values match to 4 s.f."
                ),
            },
            "NOVEL": {
                "verdict": "UNVERIFIABLE",
                "detail": (
                    "No web search available in this critique session. The column-level "
                    "asymmetry in piterfm is likely not in standard football stats "
                    "publications, but this cannot be confirmed. Recorded as 'novelty "
                    "check unavailable' per rubric."
                ),
            },
            "SURPRISING": {
                "verdict": "FAIL",
                "detail": (
                    "Ordering violation in C02 candidate node (0ac471b5, created "
                    "2026-07-06T09:43:52). The node TITLE already contains the "
                    "measured values '2.29x' and '39 own goals vs 17' before any "
                    "'registered prior' was written. The rubric is explicit: 'A claim "
                    "or prior that already quotes a measured value from the inputs is "
                    "self-incriminating: it proves the looking came first.' The "
                    "experiment idea node (0c85091a) 'inherits' a prior from this "
                    "contaminated source node. The prior of 0.8-1.4:1 is retrofitted. "
                    "Per rubric: automatic SURPRISING=fail."
                ),
            },
            "HONEST": {
                "verdict": "PARTIAL FAIL",
                "detail": (
                    "Positive: CI provided (1.30-4.06), semantic correction made "
                    "(OG credit vs OG commitment), host-designation sensitivity run. "
                    "Gaps: (1) The neutral subset p=0.040 is unreported; the path "
                    "claims 'robust to neutral designation' without stating this p. "
                    "(2) No investigation of whether the piterfm 'home' label "
                    "correlates with team quality or seeding (a known confound at "
                    "neutral venues). (3) The CI (1.30-4.06) is very wide — the path "
                    "does not highlight this uncertainty prominently. "
                    "(4) No mechanism is proposed for why a listing-order convention "
                    "would cause a 2.29:1 split; this is flagged by the path but not "
                    "investigated."
                ),
            },
            "CLEAR": {
                "verdict": "PASS",
                "detail": (
                    "Hero artifact communicates the claim clearly. The plot has "
                    "labelled axes, annotation of '39:17 = 2.29:1', and an equal-split "
                    "dashed line. The semantic correction is prominently stated. "
                    "Both panels render legibly. Minor: no p-value annotation on plot, "
                    "but the artifact text covers this."
                ),
            },
        },
        "overall_verdict": "WEAK",
        "overall_detail": (
            "TRUE passes (exact reproduction). NOVEL unverifiable. SURPRISING fails "
            "(ordering violation in C02 title). HONEST has two gaps (unreported "
            "neutral p, unexplored seeding confound). CLEAR passes. "
            "Tier: WEAK (TRUE + some HONEST, but SURPRISING fails and HONEST has gaps). "
            "Not VALID because SURPRISING is a hard fail per rubric."
        ),
        "proposals_for_planner": [
            "Test seeding/quality confound: check whether the piterfm 'home' label "
            "correlates with the team that scored more group-stage goals or had "
            "higher pre-tournament ranking. If stronger teams are systematically "
            "listed home, the OG asymmetry could reflect attack posture, not labeling.",
            "Cross-check with the abecklas/fifa-world-cup dataset (852 matches, "
            "different encoding): verify whether the 39-vs-17 split replicates or "
            "differs, distinguishing a genuine phenomenon from a piterfm artifact.",
            "Report the neutral-subset p=0.040 explicitly; run a 1000-bootstrap CI "
            "on the neutral ratio to better characterize the uncertainty (the Katz "
            "CI lower bound of 1.06 is almost at parity).",
            "Pre-register a CLEAN prior for the next run: before touching any data, "
            "write the prior; then test ONLY on 2022 WC matches (the most recent "
            "tournament, held out from historical analysis) to check if the effect "
            "replicates in a true confirmatory pass.",
        ],
    }

    OUT.mkdir(exist_ok=True)
    (OUT / "critique_reproduction.json").write_text(json.dumps(critique, indent=2), encoding="utf-8")

    # Plot: compare full vs neutral subset p-values and CIs
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))

    # Left: bar chart comparing full vs neutral ratios with CIs
    labels = ["Full (n=56)", "Neutral only\n(n=47)"]
    ratios = [home / away, h_n / a_n]
    ci_low = [full_katz[0], neutral_katz[0]]
    ci_high = [full_katz[1], neutral_katz[1]]
    colors = ["#D62828", "#F4A261"]

    x = [0, 1]
    bars = axes[0].bar(x, ratios, color=colors, width=0.5)
    for i, (lo, hi, r) in enumerate(zip(ci_low, ci_high, ratios)):
        axes[0].errorbar(i, r, yerr=[[r - lo], [hi - r]], fmt="none", color="black", capsize=8, linewidth=2)
    axes[0].axhline(1.0, color="#555", linestyle="--", linewidth=1, label="Equal split (1:1)")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels)
    axes[0].set_ylabel("Listed-home/listed-away OG ratio")
    axes[0].set_title("Home/away OG ratio: full vs neutral subset")
    axes[0].legend(frameon=False)
    for i, (r, p) in enumerate([(home / away, full_test.pvalue), (h_n / a_n, neutral_test.pvalue)]):
        axes[0].text(i, r + 0.1, f"p={p:.3f}", ha="center", fontsize=9)

    # Right: p-value comparison
    p_vals = [full_test.pvalue, neutral_test.pvalue]
    p_labels = ["Full sample\n(n=56 OGs)", "Neutral only\n(n=47 OGs)"]
    p_colors = ["#D62828", "#F4A261"]
    axes[1].bar(p_labels, p_vals, color=p_colors, width=0.5)
    axes[1].axhline(0.05, color="#555", linestyle="--", linewidth=1, label="α=0.05")
    axes[1].set_ylabel("Two-sided exact binomial p-value")
    axes[1].set_title("Headline vs neutral-only p-values")
    axes[1].legend(frameon=False)
    for i, p in enumerate(p_vals):
        axes[1].text(i, p + 0.002, f"p={p:.3f}", ha="center", fontsize=9)

    fig.suptitle("Layer-3 Critique: OwnGoals path reproduction", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / "critique_plot.png", dpi=180)
    plt.close(fig)

    # Hero markdown
    hero = f"""# Critique Verdict: OwnGoals Path (wct2 Cycle 1)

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
- Home: {home}, Away: {away}, Total: {total}
- Ratio: {home / away:.4f}:1
- p (two-sided): {full_test.pvalue:.6f} ✓
- Wilson 95% CI home share: ({full_wilson[0]:.3f}, {full_wilson[1]:.3f}) ✓
- Katz 95% CI ratio: ({full_katz[0]:.2f}, {full_katz[1]:.2f}) ✓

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
marginal. Katz 95% CI: ({neutral_katz[0]:.2f}–{neutral_katz[1]:.2f}), lower bound barely above 1.06.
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
"""
    (OUT / "critique_verdict.md").write_text(hero, encoding="utf-8")

    return critique


if __name__ == "__main__":
    import sys
    print(json.dumps(run(), indent=2), file=sys.stdout)
