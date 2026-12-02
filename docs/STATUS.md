# What exists, what was regenerated, what is still to run

Updated 27 Nov 2026. Legend: **IN (original)** = file from the original runs, unchanged. **IN (regenerated 27 Nov)** = re-created with the committed code and fixed seeds on a 2-core container and checked against the numbers in `docs/`. **PENDING** = not run; needs Robyn or a long run on the author's machine.

## 1. Original results, unchanged
| Result | Where |
|---|---|
| Original paper: `partA_results.csv`, `partB_results.csv`, `tableA/B_paired.csv`, 6 figures | `original_paper/results/` |
| Real-data application `p4_*.csv`, 2 figures | `original_paper/results_phase4/` |
| Controlled real Robyn: `RXM_laptop.csv` (80 rows), `RXM_truth_mc.csv`, `RXM_analysis_output.txt` | `sims/results/` (reproduced exactly by `an_rxm.py`) |
| Real Robyn single-channel: `RBREAL_1000_full.csv` | `sims/results/` |
| 16 controlled-Robyn markets + `truth_mc.csv` | `sims/robyn_mc/` |

## 2. Regenerated 27 Nov 2026 (all in `sims/results/`)
| Study | Files | Check against docs |
|---|---|---|
| S1 time-varying | `S1_timevarying.csv` | matches (linear: weekly 21.6, daily 20.4) |
| S2 day-of-week | `S2_dow.csv` | no summary script; per-cell counts not re-checked |
| S3 Robyn-style emulation | `S3_full.csv` | matches (22.8 vs 31.5; 35.9 vs 42.4) |
| S4a / S4b Reviewer 3 | `S4a.csv`, `S4b.csv` | matches (e.g. weekly-true 16.5 vs 27.4) |
| S2b targeted weekday | `S2b_full.csv` | matches (A 23.9/20.6/12.1, B 22.3/29.1/13.3) |
| REC shallow saturation | `REC_full.csv` | matches (all G and X cells) |
| Selector | `SEL_full.csv`, `SEL_conf.csv` + `_analysis.txt` | analysis saved |
| Frequency tests | `TEST_SELT_full.csv`, `TEST_SELU_full.csv`, `TEST_analysis.txt`, `TEST_confirm_analysis.txt` | matches (zone 0.995, all markets 0.975) |
| Oracle bound | `ORACLE_bound_analysis.txt` | matches (0.996 / 0.989 / 0.999) |
| Multichannel A, B, C | `MC_{A,B,C}_markets.csv`, `MC_{A,B,C}_channels.csv`, `_analysis.txt` | C matches the doc table exactly; B matches (S1 up to 4.1, S2 up to 3.2) |
| Multichannel oracle, search sensitivity | `MC_oracle.csv`, `MC_sens.csv` + `_analysis.txt` | matches (0.968; sensitivity table) |
| Decision level | `DEC_main_156.csv`, `DEC_len_{78,156,260}.csv` + `_analysis.txt` | main table matches |
| Multichannel shallow saturation | `DSH_main.csv`, `DSH_main_analysis.txt` | analysis saved |
| Robyn-type engine (corrected) | `RB_full.csv`, `RB_e2e_check.csv` + `_analysis.txt` | matches the C2 table exactly; e2e -22.5 vs -37.3, corr 0.34 |
| Robyn-type engine, ridge bug (NOT used) | `RB_full_DISCARDED_ridge_scaling_bug.csv` | kept only as the record of the discarded run |
| Headline tables for studies without their own analysis script | `REGEN_check_analysis.txt` (from `an_regen_check.py`) | |

Two fixes made while regenerating:
- `rb_multi.py` in the repo was the version BEFORE the ridge-scaling fix (it reproduced the discarded run). The fix (`lambda / sd(y)`, as glmnet treats a user-supplied lambda) was re-applied; the corrected run reproduces the documented table to the decimal.
- README: stage B of the multichannel study must be run with `MCPREFIX=MCB`; without it, B is an exact copy of A.

## 2b. Robyn stability experiment: three runs (full record in `sims/DESIGN_ROBYN_STABILITY_INDEP.md`)
| Run | Where | Status |
|---|---|---|
| Seed 1, author's laptop (Windows, 15 cores), 27-28 Nov | `robyn_experiment/RXM_stability.csv`, `stab_manifest.csv`, `stability/`, `RXM_stability_analysis.txt` | Complete. The 2,000-iteration repeat is identical to the first run (Robyn is deterministic under a fixed seed on one machine), so the pre-registered noise unit is 0 |
| Seeds 2 and 3, GitHub, 28 Nov (run 46185106594) | `robyn_experiment/stability_seeds23/` | Complete, **exploratory record only**: overlapping trial seeds and mixed platforms (see its `NOTE.md`; `platform_check.txt` shows laptop vs GitHub differ by -35% / +30% on the same seed) |
| **Seeds 11, 21, 31, GitHub, 28 Nov (run 46190697553)** | `robyn_experiment/stability_indep_seeds/` (72 runs, `indep_analysis.txt`) | **Complete. The final stability result.** Analysis fixed before the run (commit d0e9126) |

## 2c. Corrections and recovered code, 2 Dec 2026
- **MIDAS arm (H1d):** `original_paper/paper_engine.py` in the repo was the version from before the `weekly_midas` arm was added (Aug 2026). The arm's code was recovered from the August working session and added back. The recovered engine was checked against `results/partA_results.csv` across all five arms for 162 markets (three replications per core design cell). The maximum absolute bias difference was below 2e-12 percentage points.
- **Linearity control:** `original_paper/linear_control.py` and `results_phase4/p4_linear_control.csv` were in the Zenodo package but never in this repo. Added; reproduces weekly 4.3%, daily 2.7%. Its header now states correctly that it is a simplified standalone check, not the engine's base cell.
- **Figure 8 / specification spread (Kaggle media-spends data) corrected.** `real_data_application.py` sorted the week labels as text (e.g. 1/11/2020 before 1/13/2018), so adstock and the rolling-origin windows ran over scrambled weeks. Fixed: weeks sorted chronologically, and the saturation point and standardisation are now fitted on the training weeks only. Regenerated `p4_spec_spread.csv`, `p4_holdout.csv`, `fig_p4_spec_spread.png`. Old -> new: Facebook share 26.7-56.8% -> 0.7-15.6%; largest ranges now organic views (1.0-42.3%) and paid views (1.6-42.3%); rolling-origin error 31.8-92.2% -> 28.8-80.8%. Only this analysis is affected (no other code uses this dataset). The Robyn benchmark uses ISO dates and is unaffected; the Dunnhumby data are not in the repo and their date handling was not re-checked here.

## 3. Pending
Nothing. Every experiment has been run. Optional only: a full re-run of `original_paper/paper_engine.py` (about a day) or of the real-Robyn experiments; their results are already IN.

## 4. Still missing (lost, not re-creatable from this repo)
`RBREAL_1000.csv`, `RBREAL_analysis.txt` (superseded by the `_full` run); helper scripts `an_rec.py`, `an_s2b.py`, `an_rb.py`, `rb_equivalence.py`, `an_s1.py` to `an_s4.py`, `an_tests2.py`, `ceiling.py`, `glmnet_scaling_check.R/.py`, `docs_extra/ROBYN_SETUP_NOTES.md`, `check_my_data.py`, `demo_check.py`. `an_regen_check.py` covers the headline tables of the first group.

## Verified
`docs/SMOKE_TEST_LOG.md` (16 Nov smoke tests) and the checks in section 2 above.
