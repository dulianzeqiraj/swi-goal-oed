# PR-GO-OED

**Where to drill when the prior is disputed: goal-oriented monitoring design that is robust to the choice of
prior, with application to the Fushë-Kuqe aquifer, Albania.**

This folder holds the MATLAB code of the article of the same title. The code computes every number, table
entry and figure of the article and writes the numbers to one result file, `res/prgo.json`. It needs base
MATLAB only (R2019a or newer, no toolboxes) and runs unchanged in GNU Octave 8.

## What the code does

A monitoring network (which `k` of `m` candidate wells to measure) is designed for one prediction, the goal,
when the prior of the conductivity field is disputed. The analyst lists the priors that cannot be ruled out.
For a network `S` the code computes

* the risk (mean-square error) of any affine estimate of the goal under each prior, from the second moments of
  the candidate observations and of the goal (`pr_pre`, `pr_pre_mom`, `pr_risks`);
* the minimax estimate, the least-favourable mixture of the priors and a bracket of the robust risk
  (`pr_minimax`);
* the robust risk when the weights of the priors lie in a Kullback-Leibler ball around nominal weights
  (`pr_kl`);

and for the choice of the network

* the global optimum by enumeration with a screen (`pr_enum`, `pr_enum_bayes`) or a local optimum by greedy
  steps and exchanges (`pr_design`);
* an upper bound from one ordinary design solve with an envelope of the class (`pr_envelope`);
* a certified lower bound from a convex-concave relaxation (`pr_relax`);
* what a network cannot see of the goal when the priors grow wide (`pr_wide`).

## Reproduce the results

```matlab
pr_setup;                  % path and output folders
pr_exp_identities;         % E1: every statement on 200 random linear problems        -> out/identities.mat
pr_exp_facies;             % E2: two-facies example, E3: 300 random facies problems    -> out/facies.mat
pr_exp_fk_moments;         % field study, step 1: 2 x 13 x 4000 runs of the flow model -> out/fk_moments.mat
pr_exp_fk;                 % field study, step 2: designs, bounds, validation          -> out/fk.mat
pr_collect;                % res/prgo.json (every number quoted by the text)
pr_figs;                   % figs/*.pdf, figs/*.png (300 dpi), figs/hires/*.png (600 dpi)
```

With GNU Octave 8.4 on one processor core, E1 takes about 8 min, E2 and E3 less than 1 min, the moments of
the field study about 26 min and the field study itself a few minutes. The seeds are fixed in the scripts.
MATLAB draws other random numbers than Octave from the same seeds, so in MATLAB the numbers that depend on
random draws differ from those in `res/` within their sampling errors; the identities hold to rounding in
both.

## The field study

`lib/pr_fk_model.m` calls the published builder `src/fushe_kuqe_field_design.m` of this repository unchanged
(confined areal flow on the polygon of the aquifer, 0.25 km grid, conductivity interpolated from the wells,
twelve pilot zones, goal = intruded area) and reads the data workbook `data/Fushe_Kuqe_All_Data.xlsx`. In GNU
Octave the two sheets are read from the CSV copies of `experiments/prova_go/data` through the stand-ins of
`experiments/prova_go/octave_compat`. `lib/pr_fk_class.m` defines the class of priors: the ends of the
published interval of the correlation between facies, three correlation lengths and two ways of mapping the
mean conductivity. `lib/pr_fk_solver.m` is a vectorised form of the flow operator of the builder; the two
agree to the last digit (checked in `res/log_fk.txt`).

The data are the property of the Albanian Geological Survey and of Arjan Beqiraj and are used with their
permission; see `data/README.txt`.

## Files

```
lib/         functions (pr_*.m)
pr_exp_*.m   experiments
pr_collect.m, pr_figs.m
res/         prgo.json, logs of the experiments, refs_prgo.json (Crossref records of the references)
out/         result files of the experiments (*.mat)
figs/        figures
```
