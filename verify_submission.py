"""Summarise the saved core and Figure 8 outputs from any working directory."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent / "original_paper"


def main():
    media = pd.read_csv(ROOT / "results/partA_results.csv")
    core = media.loc[media["cell"].eq("core")]
    core_bias = core.assign(abs_bias=core["bias"].abs()).groupby("arm")["abs_bias"].mean()
    print("Part A core mean absolute contribution bias (%)")
    print(core_bias.round(1).to_string())

    linearity = pd.read_csv(ROOT / "results_phase4/p4_linear_control.csv")
    print("\nLinearity control mean absolute contribution bias (%)")
    print(linearity.assign(abs_bias=linearity["bias"].abs()).groupby("arm")["abs_bias"].mean().round(1).to_string())

    controls = pd.read_csv(ROOT / "results/partB_results.csv")
    monthly = controls.loc[controls["freq"].eq(4) & controls["arm"].isin(["linear", "sma12"])]
    print("\nPart B monthly mean absolute media coefficient bias (%)")
    print(monthly.groupby("arm")["media_abs_bias"].mean().round(1).to_string())

    shares = pd.read_csv(ROOT / "results_phase4/p4_spec_spread.csv")
    ranges = shares.groupby("channel")["share"].agg(["min", "max"])
    ranges["range"] = ranges["max"] - ranges["min"]
    print("\nFigure 8 shares (%) and ranges (percentage points)")
    print(ranges.sort_values("range", ascending=False).round(1).to_string())

    holdout = pd.read_csv(ROOT / "results_phase4/p4_holdout.csv")["holdout_mape"]
    print(f"Validation MAPE: {holdout.min():.1f}%–{holdout.max():.1f}%")


if __name__ == "__main__":
    main()
