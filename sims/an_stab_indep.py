"""Robyn stability with truly independent seeds, all on one platform (GitHub runners).
Robyn seeds trial k with seed + k, so seeds 11, 21, 31 use trial seeds 12-16, 22-26, 32-36 (no overlap).
Usage: python an_stab_indep.py <RXM_stability_indep.csv> <robyn_mc/truth_mc.csv> <outdir>
Implements the pre-registered quantities of DESIGN_ROBYN_STABILITY.md with three independent 2,000-iteration runs:
  N = |bias(seed i) - bias(seed j)| at 2,000 iterations (all pairs, all cells)
  S = bias(4,000) - bias(2,000) within seed
  Reading: median|S| <= median N -> NO MATERIAL BUDGET EFFECT; median|S| > 1.5 median N and |mean S| > 2 SE ->
  OPTIMISATION-STABILITY PROBLEM; otherwise INCONCLUSIVE."""
import sys, itertools
from pathlib import Path
import pandas as pd

d = pd.read_csv(sys.argv[1]); truth = pd.read_csv(sys.argv[2]).set_index("market")
out = Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
d["budget"] = d.iterations.astype(int)
d["bias"] = 100*(d.est_total - d.market.map(truth.true_total))/d.market.map(truth.true_total)
d["ab"] = d.bias.abs()
seeds = sorted(d.seed.unique()); keys = ["seed", "market", "arm", "budget", "rule"]
assert not d.duplicated(keys).any(), "duplicate rows"
L = []
def emit(s=""): print(s); L.append(str(s))
emit(f"ROBYN STABILITY, INDEPENDENT SEEDS {[int(s) for s in seeds]} (one platform: GitHub ubuntu-22.04, 15 Robyn workers)")
emit("Six markets (0, 2, 4, 7, 11, 13), arms A (weekly Robyn) and B (daily-then-weekly patch), 2,000 and 4,000 iterations x 5 trials.")
emit("Descriptive: 12 cells per rule. Bias = % of true total media contribution.\n")
for rule, lab in [("errscore", "PRIMARY"), ("nrmse", "SECONDARY")]:
    x = d[d.rule == rule]
    emit(f"=========== rule: {rule} ({lab}) ===========")
    for b in (2000, 4000):
        w = x[x.budget == b].pivot_table(index=["market", "arm"], columns="seed", values="bias")
        emit(f"\nSigned bias at {b:,} iterations (columns = seed):"); emit(w.round(1).to_string())
    w2 = x[x.budget == 2000].pivot_table(index=["market", "arm"], columns="seed", values="bias")
    N = pd.concat([(w2[a] - w2[b]).abs() for a, b in itertools.combinations(seeds, 2)])
    p = x.pivot_table(index=["seed", "market", "arm"], columns="budget", values="bias"); S = p[4000] - p[2000]
    se = S.std(ddof=1)/len(S)**0.5
    emit(f"\nseed noise N (pairs at 2,000): median {N.median():.1f}, mean {N.mean():.1f}, max {N.max():.1f} points")
    emit(f"budget shift S (4,000 - 2,000, within seed): median|S| {S.abs().median():.1f}, mean S {S.mean():+.1f} (SE {se:.1f}), max|S| {S.abs().max():.1f}")
    if S.abs().median() <= N.median(): read = "NO MATERIAL BUDGET EFFECT"
    elif S.abs().median() > 1.5*N.median() and abs(S.mean()) > 2*se: read = "OPTIMISATION-STABILITY PROBLEM"
    else: read = "INCONCLUSIVE"
    emit(f"pre-declared reading: {read} (median|S| / median N = {S.abs().median()/max(N.median(), 1e-9):.2f})")
    for b in (2000, 4000):
        z = x[x.budget == b].pivot_table(index=["seed", "market"], columns="arm", values="ab"); ab = z.A - z.B
        bys = ab.groupby(level="seed").mean().round(1).to_dict()
        emit(f"A - B in |bias| at {b:,} (positive = B better): mean {ab.mean():+.1f}; by seed {bys}; B better in {(ab > 0).sum()}/{len(ab)} seed x market cells")
    conv = x.drop_duplicates(["seed", "market", "arm", "budget"])
    emit("\nconvergence (runs): " + str(pd.crosstab(conv.budget, [conv.nrmse_converged, conv.rssd_converged]).to_dict()) + "\n")
d.to_csv(out/"indep_bias_long.csv", index=False)
(out/"indep_analysis.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
