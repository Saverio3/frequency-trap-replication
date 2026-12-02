# The Frequency Trap — replication package

This snapshot includes the simulation code, study designs, saved model outputs and analysis scripts. The main paper uses the **corrected chronological e-commerce analysis** for Figure 8 and the **independent-seed run** for the Robyn stability results. Use the files listed below for those results. Earlier runs are retained as historical records.

## 1. Install

Use Python 3.10 or later. From the folder containing this README, create a virtual environment, activate it, then install the dependencies.

```sh
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 2. Verify the submitted numbers from saved results

From the repository root, run:

```sh
python verify_submission.py
cd sims
python an_regen_check.py
python an_dec.py results/DEC_main_156.csv
python an_rxm.py results/RXM_laptop.csv
python an_stab_indep.py ../robyn_experiment/stability_indep_seeds/RXM_stability_indep.csv robyn_mc/truth_mc.csv results/stability_recheck
cd ..
```

The verification script summarises the core results and Figure 8. The later commands rebuild the extension, decision and Robyn summaries from saved market-level outputs. Compare the Robyn summaries with `sims/results/RXM_analysis_output.txt` and `robyn_experiment/stability_indep_seeds/indep_analysis.txt`. The stability archive contains 72 runs, with two model-selection rules per run.

## 3. Rerun from inputs

Work in a separate copy if you want to retain the submitted CSVs verbatim. Full studies can take hours.

- **Figure 8.** Download [Sample Media Spends Data](https://www.kaggle.com/datasets/yugagrawal95/sample-media-spends-data) if the source CSV is absent. Place it at `original_paper/data/raw/kaggle_media_spends/Sample_Media_Spend_Data.csv`. From `original_paper/`, run `python real_data_application.py --module 2`. This writes `results_phase4/p4_spec_spread.csv`, `p4_holdout.csv` and `fig_p4_spec_spread.png`. Expected validation MAPE is 28.8%–80.8%. Paid and organic views have spreads of 40.7 and 41.3 percentage points, respectively. The code parses dates before aggregation and fits the transformations within each training window.
- **Core simulations.** From `original_paper/`, run `python paper_engine.py`. Set `SMOKE = True` in a disposable copy for a small check. The full run uses the original Facebook campaign CSV in `data/raw/kaggle_fb_campaign/`. If missing, download [Facebook Ad Campaign](https://www.kaggle.com/datasets/madislemsalu/facebook-ad-campaign) and restore the study CSV as `fb_campaign.csv`. Use the study data vintage when comparing exact results. All five core Part A arms, including weekly MIDAS, and Part B are runnable.
- **Linearity control (Table 3).** From `original_paper/`, run `python linear_control.py`. This writes `results_phase4/p4_linear_control.csv`. The standalone design uses a linear response to adstocked spend and 60 seeded replications. Expected mean absolute bias is 4.3% weekly and 2.7% daily.
- **Extensions.** From `sims/`, use the commands in [the study-by-study run index](docs/REPLICATION_HISTORY.md#4-every-study-design---code---command---result), then compare with `sims/results/`. For study 11 use the final independent-seed outputs identified in Step 2. The extension simulator expects a copy of the Facebook CSV at `sims/fb.csv`.
- **Other applications.** From `original_paper/`, run `python real_data_application.py --module 1` for the UK time series, `--module 3` for Dunnhumby, and `--module 4` for the Robyn demo. The Dunnhumby input requires a separate download from [dunnhumby Source Files](https://www.dunnhumby.com/source-files/). Data locations and provenance are in [Data sources](data_notes/DATA.md). The saved results use the study vintages.
- **Fit Robyn models again.** Use Robyn 3.12.1 with the included Arm B patch. The [independent-seed workflow](.github/workflows/robyn-stability-indep.yml) contains the pinned package installation and run commands. The [controlled runner](sims/run_robyn_mc.R) takes market, arm, iterations, trials, output path, workers and seed. Use 2,000 iterations and five trials for the controlled runs (A and B on markets 0–15, C on markets 0–7). Use the recorded seeds, budgets, platform and worker settings for the [stability runs](sims/DESIGN_ROBYN_STABILITY_INDEP.md). Fresh fits can differ across computing setups. Step 2 recreates the reported summaries from the exact archived estimates.

## 4. Replication coverage

- **Weekly MIDAS.** The recovered core runner implements the archived within-week weighting arm. A verification run matched saved bias and decay values across all five arms for three replications in each of the 54 core design cells (162 markets). The full archived core grid gives 24.5% mean absolute contribution bias for weekly MIDAS and 24.0% for unweighted weekly.
- **Linearity control.** The runner reproduced all 120 saved estimates to numerical precision. This standalone check and the S4b linear-response study are separate experiments.
- **Robyn stability.** The final analysis uses seeds 11, 21 and 31. Same-seed and seed-2/3 runs are retained for provenance. [Bundle inventory](docs/STATUS.md).

The reviewer export omits Git history and selected third-party inputs. The run instructions identify how to obtain those inputs.
