# MIRAGE-GO

**What head records can learn about the initial and boundary conditions of coastal aquifers, and when the
estimate deceives.**

This repository holds the MATLAB code of the article of the same title (Zeqiraj, submitted). The code
computes every number, table and figure of the synthetic part of the article. The text is built from one
results file, so a number in the text cannot drift from the computation.

MIRAGE-GO answers four questions for each goal (an initial head, the legacy of past pumping stored in a clay
layer, the offset of the sea, unlicensed abstraction), before any data are taken:

1. **What can a record learn?** A diffusing clay layer is exactly a countable set of compartments. A record
   bound then limits what any record, however long, can learn about initial heads and clay states. Boundary
   constants are learnt at the rate 1/n.
2. **How fast does the filter forget?** A wrong start is forgotten: a Lyapunov function of the filter never
   increases. A missing source does not make the filter diverge. Instead, the filter moves it into the
   unknowns it carries, and its intervals no longer cover the truth.
3. **When does the estimate deceive?** When a term is omitted, the standardized error of a goal is Gaussian
   with variance 1 + ρ² and mean β. The deception index ρ and the bias β are computed from the gain and the
   signatures of the omitted terms.
4. **What does honesty cost, and what should be measured?** Carrying the omitted term costs a variance factor
   Π ≤ 1/sin²ϑ₁, where ϑ₁ is the smallest principal angle between the signatures. The price is the confounding
   of the goal with the omitted terms, Π = 1/(1 − R²). Residuals see only the part of the omitted signal
   orthogonal to the carried signatures, so a residual check cannot certify a goal. Candidate measurements
   are ranked three ways: by the reported error, the true error and the honest error.

## Requirements

* MATLAB R2016b or later, or GNU Octave 7 or later. No toolbox is needed. The results in `res/` were
  computed with GNU Octave 8.4.0.
* To build the Word file only: Python 3.9 or later, `python-docx`, `lxml`, `numpy`, and `pandoc` on the path.

## Running

In MATLAB or Octave, from this folder:

```matlab
mg_exp_lift;      % Proposition 1: the clay as compartments              -> out/lift.mat
mg_exp_learn;     % Lemma 1, Theorem 1, Propositions 2 and 3, Corollary 1  -> out/learn.mat
mg_exp_forget;    % Theorem 2: forgetting, a missing source               -> out/forget.mat
mg_exp_deceive;   % Theorems 3 and 4, Corollaries 2 to 5, Proposition 4   -> out/deceive.mat
mg_exp_residual;  % Proposition 5, Corollary 6                            -> out/residual.mat
mg_collect;       % res/mirage_go.json (every number quoted by the text) and res/log_*.txt
mg_figs;          % figs/*.pdf, figs/*.png (300 dpi), figs/hires/*.png (600 dpi)
```

Without a display, GNU Octave draws the figures with `xvfb-run -a octave --no-gui --eval "mg_figs"`.

On one processor core with GNU Octave 8.4, the learning experiment takes about 13 s, the deception
experiment about 41 s and the residual experiment under 1 s.

To build the article (Word, every formula native OMML):

```bash
python3 build_mirage_doc.py            # -> MIRAGE_GO_article.docx
```

## Layout

| Path | Content |
|---|---|
| `lib/mg_clay.m` | rates, capacities and lumped remainder of the clay compartments (Proposition 1) |
| `lib/mg_build.m` | operator, storage and generator of the full state (Lemma 1) |
| `lib/mg_disc.m` | transition matrix and process noise by the block exponential of Van Loan, with doubling |
| `lib/mg_batch.m`, `lib/mg_batch_lr.m` | batch law of the record; factored process noise for large states |
| `lib/mg_post.m` | posterior covariance and gain |
| `lib/mg_deceive.m` | deception index, standardized bias and exact coverage of nominal intervals (Theorem 3) |
| `lib/mg_kf.m`, `lib/mg_simdata.m` | Kalman filter; synthetic twins drawn from the batch law |
| `lib/mg_testbed.m`, `lib/mg_tb_system.m`, `mg_par.m` | the synthetic coastal aquifer and its parameters |
| `lib/mg_fk_model.m`, `mg_exp_fk.m`, `mg_fk_export.py` | code of the field application (needs the field files, see below) |
| `mg_exp_*.m` | experiments; each writes `out/<name>.mat` and `out/log_<name>.txt` |
| `mg_collect.m`, `mg_figs.m` | results file of the text; figures |
| `res/` | results of the synthetic experiments, logs and the verified references (`refs_mirage.json`) |
| `figs/` | figures of the synthetic part |
| `build_mirage_doc.py`, `text_mirage*.py`, `mirage_common.py` | builder of the article from `res/` |
| `tools/` | Word helpers of the builder and the LaTeX-to-OMML converter |
| `fetch_refs_mirage.py` | checks every reference against Crossref and writes `res/refs_mirage.json` |

The file names of the figures follow the full article: figures 7 and 8 belong to the field application, and
`mg_fig9_residual` is Fig. 9.

## Field application

Section 9 of the article applies MIRAGE-GO to the Fushë-Kuqe aquifer (Albania). The code is here. The
inputs and results derived from the data of the chloride study (`res_fk/`) are not public, and neither is the
text module of that section. Without them, `mg_figs` draws the synthetic figures only, and
`build_mirage_doc.py` writes the article without the field section.

## Data policy

This repository holds code, documentation and synthetic data only. Never commit: data provided by end-users
or well owners, results for an individual asset, sensor or well locations, thresholds of operational alarms,
or any file marked restricted.

## Citation

Zeqiraj, D., 2026. What head records can learn about the initial and boundary conditions of coastal aquifers,
and when the estimate deceives. Manuscript submitted for publication.
