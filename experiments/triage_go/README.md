# TRIAGE-GO

**Storm, drought or faulty sensor? Exact triage of extreme events in the data assimilation of coastal
aquifers.**

This repository holds the MATLAB code of the article of the same title (Zeqiraj, submitted). The code
computes every number, table and figure of the synthetic part of the article. The text is built from one
results file, so a number in the text cannot drift from the computation.

A storm surge, a drought, a new well and a faulty sensor all reach a filter as innovations that the normal
model of the aquifer cannot explain. TRIAGE-GO states, for a given aquifer and network and before any storm,
which extreme events can be told from which sensor faults, how fast, and what a wrong decision costs:

1. **What does an event write into the heads?** Closed-form kernels bound the peak and the energy that a
   storm and a drought write into the heads, give the distance beyond which a sensor cannot see a storm (the
   witness radius) and the information a storm carries about the diffusivity.
2. **When does an alarm ring?** Inside the Kalman filter, events and faults are jumps with exact signatures
   in the innovations. The Bayes factor of every anomaly is exact, the information of the normalized
   innovations equals that of the batch law, and a scan over a dictionary of anomalies is more powerful than
   any alarm on the normalized innovation squared, which dilutes a slow event. Offsets are found by a square
   law and drifts by a cube-root law of the noise.
3. **Can an extreme be told from a fault?** The probability of taking one anomaly for another is exact and
   depends on their angle; a spike and an offset are the same on their first day.
4. **Who can confirm it?** The information about an event that survives every fault of one sensor is a
   Schur complement. When it is small the sensor is lonely, and no test that keeps its size under the faults
   of that sensor can confirm the event. This turns the design of a network for triage into a computation.
5. **What does a wrong triage cost?** An ignored anomaly biases every goal through the gain, an event read as
   a fault is erased from the goals, and a clipped filter follows a jump no faster than a speed limit known
   before the data.
6. **What if several sensors fail, or the model is wrong?** The share of the information lost to faults of a
   set of sensors lies between the largest share lost to one of them and a sum bounded by the cosines between
   the sensors, which certifies how many joint faults a network tolerates. Under a wrong normal model every
   alarm changes its size through one excess of variance, computed exactly after a spin-up with the wrong
   model; its largest value over a set of models gives a threshold that holds the size over the set.

## Requirements

* MATLAB R2016b or later, or GNU Octave 7 or later. No toolbox is needed. The results in `res/` were
  computed with GNU Octave 8.4.0.
* To build the Word file only: Python 3.9 or later, `python-docx`, `lxml`, `numpy`, and `pandoc` on the path.

## Running

In MATLAB or Octave, from this folder:

```matlab
tg_exp_kernels;          % E1: Proposition 1, Corollary 1                    -> out/kernels.mat
tg_exp_detect;           % E2: Theorem 1, Corollary 2                        -> out/detect.mat
tg_exp_isolate;          % E3: Theorem 2, Corollary 3                        -> out/isolate.mat
tg_exp_witness;          % E4: Theorem 3, Corollary 4                        -> out/witness.mat
tg_exp_cost;             % E5: Theorem 5                                     -> out/cost.mat
tg_exp_tolerance;        % E7: Theorem 4, Corollary 5                        -> out/tolerance.mat
tg_exp_misspec;          % E8: Proposition 3                                 -> out/misspec.mat
tg_exp_exact;            % E9: Proposition 2, Lemma 1                        -> out/exact.mat
tg_exp_year('piezo');    % E6: the stormy year, four piezometers             -> out/year_piezo.mat
tg_exp_year('gauge');    %     with a tide gauge                             -> out/year_gauge.mat
tg_exp_year('design');   %     with the gauge and the witness of Section 8.5 -> out/year_design.mat
tg_collect;              % res/triage_go.json (every number quoted by the text) and res/log_*.txt
tg_figs;                 % figs/*.pdf, figs/*.png (300 dpi), figs/hires/*.png (600 dpi)
```

Without a display, GNU Octave draws the figures with `xvfb-run -a octave --no-gui --eval "tg_figs"`.

With GNU Octave 8.4 on one processor core each (four experiments side by side), E1 takes about 35 s, E9 40 s,
E3 45 s, E7 1 min, E4 2 min, E5 4 min, E8 5 min, E2 12 min and every network of E6 8 to 12 min. The signs of
the eigenvectors in `lib/mg_factor.m` are fixed, so the twins, and the Monte Carlo numbers in `res/`, do not change with the BLAS or its number of threads beyond rounding: the Monte Carlo lines of E4 are
identical with one thread and with four. MATLAB draws other random numbers than Octave from the same seeds, so
in MATLAB the Monte Carlo numbers differ from those in `res/` within their standard errors, and every exact
number agrees up to rounding.

To build the article (Word, every formula native OMML):

```bash
python3 build_triage_doc.py            # -> TRIAGE_GO_article.docx
```

## Layout

| Path | Content |
|---|---|
| `lib/tg_system.m` | the test aquifer read daily, with the states of the events and of the sensor faults |
| `lib/tg_dict.m`, `lib/tg_window.m` | signatures of the anomalies in a window of readings and their batch law (Section 2) |
| `lib/tg_innov.m`, `lib/tg_bayes.m`, `lib/tg_pmis.m` | innovation signatures (Section 4), exact Bayes factors (Proposition 2), misclassification (Theorem 2) |
| `lib/tg_gauss.m`, `lib/tg_triage.m` | gains of the Kalman and of the inflated filter; the triage filter with the exact correction of Lemma 1 (Section 4) |
| `lib/tg_truth.m`, `lib/tg_priors.m`, `lib/tg_nominal.m` | twins of the stormy year; priors and nominal amplitudes of the dictionary |
| `lib/tg_ncx2cdf.m` | noncentral chi-square law |
| `lib/tg_tolerance.m` | shares lost to faults of sets of sensors, the bounds of Theorem 4 and the fault tolerance (Corollary 5) |
| `lib/mg_*.m`, `mg_par.m` | the synthetic coastal aquifer, its clay layer and the batch law (shared with MIRAGE-GO) |
| `lib/tg_fk_system.m`, `lib/mg_fk_model.m`, `tg_exp_fk.m` | code of the field application (needs the field files, see below) |
| `tg_par.m`, `tg_setup.m` | parameters; path and output folders |
| `tg_exp_*.m` | experiments; each writes `out/<name>.mat` and `out/log_<name>.txt` |
| `tg_collect.m`, `tg_figs.m` | results file of the text; figures |
| `res/` | results of the synthetic experiments, logs and the verified references (`refs_triage.json`) |
| `figs/` | figures of the synthetic part |
| `build_triage_doc.py`, `text_triage*.py`, `triage_common.py` | builder of the article from `res/` |
| `tools/` | Word helpers of the builder and the LaTeX-to-OMML converter |
| `fetch_refs_triage.py` | checks every reference against Crossref and writes `res/refs_triage.json` |

The file names of the figures follow the full article: figures 9 and 10 belong to the field application.

## Field application

Section 9 of the article applies TRIAGE-GO to the Fushë-Kuqe aquifer (Albania). The code is here. The
inputs and results derived from the data of the chloride study (`res_fk/`) are not public, and neither is the
text module of that section. Without them, `tg_figs` draws the synthetic figures only, and
`build_triage_doc.py` writes the article without the field section.

## Data policy

This repository holds code, documentation and synthetic data only. Never commit: data provided by end-users
or well owners, results for an individual asset, sensor or well locations, thresholds of operational alarms,
or any file marked restricted.

## Citation

Zeqiraj, D., 2026. Storm, drought or faulty sensor? Exact triage of extreme events in the data assimilation
of coastal aquifers. Manuscript submitted for publication.
