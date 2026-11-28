# Seeds 2 and 3 (GitHub run 46185106594): kept as a record, NOT independent replicates

Two problems found after the run:

1. **Overlapping trials.** Robyn seeds trial k with `seed + k` (`robyn_run`, model.R: `seed = seed + ngt`). With 5 trials, seed 1 uses trial seeds 2-6, seed 2 uses 3-7 and seed 3 uses 4-8, so any two of them share 4 of 5 trials. That is why seeds 2 and 3 give identical selected models in 7-9 of 12 cells.
2. **Platform.** Seed 1 ran on the author's Windows laptop; seeds 2 and 3 ran on GitHub (Linux). `platform_check.txt`: the same cell (market 0, arm A, 2,000 iterations, seed 1) gives -35% (error score) and +30% (NRMSE) different totals on GitHub than on the laptop. Same seed + same machine reproduces exactly; across platforms it does not.

The independent-seed experiment is `../stability_indep_seeds/` (seeds 11, 21, 31; trial seeds 12-16, 22-26, 32-36; all on GitHub).
