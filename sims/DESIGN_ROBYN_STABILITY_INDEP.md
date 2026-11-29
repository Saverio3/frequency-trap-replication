# Robyn stability: final experiment with independent seeds 11, 21, 31

Written 29 Nov 2026, after the run. It records decisions that were fixed BEFORE the run and gives the dated evidence for each. The original designs (`DESIGN_ROBYN_STABILITY.md`, 4 Nov 2026, and `DESIGN_ROBYN_STABILITY_FOLLOWUP.md`) are kept unchanged.

## Timeline (all times UTC, from the git history of this repository)
| When | What | Evidence |
|---|---|---|
| 4 Nov 2026 | Original design: same-seed repeat (`rep2000`) vs first run (`orig2000`) to measure noise; `inc4000` to measure the budget effect | `DESIGN_ROBYN_STABILITY.md` |
| 27-28 Nov 2026 | Laptop run (seed 1, Windows, 15 cores). The repeat is identical to the first run in all 24 rows: Robyn is deterministic under a fixed seed on the same machine, so the noise unit N is 0 and the original reading rule cannot be applied | `robyn_experiment/RXM_stability_analysis.txt`, commit 9e8098c |
| 28 Nov 2026, 19:00-21:00 | Follow-up with seeds 2 and 3 on GitHub. Found afterwards: (a) Robyn seeds trial k with `seed + k` (`robyn_run()`, `seed = seed + ngt`), so seeds 1, 2, 3 share 4 of their 5 trial seeds; (b) the same cell with seed 1 gives -35% (error score) and +30% (NRMSE) different totals on GitHub than on the laptop | `robyn_experiment/stability_seeds23/` incl. `NOTE.md`, `platform_check.txt`; GitHub run 46185106594 |
| **28 Nov 2026, 21:15:58** | **This design fixed and committed together with the workflow that started the run:** seeds 11/21/31, analysis script `sims/an_stab_indep.py` with the N, S and threshold definitions below | **commit d0e9126** |
| 28 Nov 2026, 22:46:42 | Results committed automatically by the workflow | commit 92ca7cc; GitHub run 46190697553 |

The analysis definitions therefore precede the results of this experiment. They were written AFTER seeing the seed-1 and seed-2/3 results, so this is an adaptation of the 4 Nov pre-registration, not part of it, and must be described that way.

## What was changed and why
1. **Noise unit.** The 4 Nov design measured noise as the difference between two runs with the same seed. That difference is exactly 0 on one machine, so it measures nothing. Replaced by the difference between runs with different, non-overlapping seeds.
2. **Seeds 11, 21, 31.** With 5 trials, Robyn uses trial seeds 12-16, 22-26 and 32-36: no overlap (seeds 1, 2, 3 would share 4 of 5). The values were chosen only for this spacing.
3. **One platform.** All 72 runs on GitHub-hosted `ubuntu-22.04` runners, so seed effects are not mixed with the Windows-vs-Linux effect. The seed-1 laptop runs are NOT pooled with these.
4. **Same search as the laptop.** Robyn passes `cores` to Nevergrad as `num_workers` (batch size), so the core count changes the search path. All runs use 15 workers, as on the laptop (`ROBYN_FORCE_DETECTCORES=15`; the core count Robyn actually used is recorded in each output row).

## What was kept from the 4 Nov design (unchanged)
- Markets 0, 2, 4, 7, 11, 13, arms A and B. The six markets were chosen from the first experiment's outcomes (large A-B differences or large bias), so results describe these markets and are not a sample of all 16.
- Data `sims/robyn_mc/market_XX_*.csv`, Robyn 3.12.1 with the same arm-B patch (checked byte for byte against `robyn_experiment/patch/transformation_patched_full.R` in every job), same hyperparameter bounds, Prophet settings, 5 trials, budgets 2,000 and 4,000 iterations.
- Selection rules: PRIMARY Robyn `error_score`; SECONDARY validation NRMSE.
- Bias = 100 x (estimated total - true total) / true total, true totals from `sims/robyn_mc/truth_mc.csv`.
- Decision thresholds (same numbers as 4 Nov).

## Analysis (sims/an_stab_indep.py), per selection rule, 12 market x arm cells
- **Seed noise N:** |bias(seed i) - bias(seed j)| at 2,000 iterations, all 3 seed pairs in all 12 cells (36 values).
- **Budget shift S:** bias(4,000) - bias(2,000) within the same seed (36 values).
- **Reading:** median|S| <= median N -> NO MATERIAL BUDGET EFFECT; median|S| > 1.5 x median N and |mean S| > 2 SE(S) -> OPTIMISATION-STABILITY PROBLEM; anything else -> INCONCLUSIVE.
- Note: with independent seeds, the expected median|S| under no budget effect is about equal to median N (both are differences of two independent runs), whereas the 4 Nov rule expected about 0.87 x N because S was taken against a mean of two runs. The thresholds were kept as they were rather than re-tuned.
- Also reported: A minus B in |bias| by seed and budget, number of seed x market cells in which B has the lower |bias|, and Robyn's NRMSE and DECOMP.RSSD convergence flags separately.
- Descriptive only: 12 cells per rule, six outcome-selected markets.

## Results (robyn_experiment/stability_indep_seeds/indep_analysis.txt)
| | Error score (primary) | NRMSE (secondary) |
|---|---|---|
| Seed noise N, median (max) | 3.7 (38.6) points | 6.7 (39.8) points |
| Budget shift median\|S\| ; mean S (SE) | 3.8 ; +4.7 (3.0) | 4.8 ; -1.3 (1.7) |
| Reading | INCONCLUSIVE (ratio 1.04, just above the 1.0 cut-off) | NO MATERIAL BUDGET EFFECT (ratio 0.71) |
| A minus B in \|bias\|, 2,000 / 4,000 | -1.6 / -5.2 points | -11.5 / -9.0 points |
| B has lower \|bias\|, of 18 cells, 2,000 / 4,000 | 5 / 5 | 4 / 6 |

Convergence (both criteria met): 14 of 36 runs at 2,000 iterations, 17 of 36 at 4,000.

## How to report this in the paper
- Do not call the independent-seed analysis pre-registered. Suggested wording: "The pre-registered same-seed repeat proved degenerate: on a given machine Robyn is deterministic under a fixed seed. We therefore replaced it with three runs using non-overlapping seeds on one platform and applied the pre-registered decision thresholds; this adaptation was fixed before the runs (repository commit d0e9126)."
- Correct the 4 Nov design statement that Robyn is "NOT reproducible under the same seed": it is reproducible on the same machine; it is not reproducible across platforms (laptop vs GitHub, same seed).
- The seed-2/3 run is an exploratory record only (overlapping trial seeds, mixed platforms).
