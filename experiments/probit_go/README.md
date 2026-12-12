# PROBIT-GO

**Censored, classed and screen-averaged: exact assimilation of chloride samples of the mixing zone in coastal
aquifers.**

This repository holds the MATLAB code of the article of the same title (Zeqiraj, submitted). The code
computes every number, table and figure of the synthetic part of the article. The text is built from one
results file, so a number in the text cannot drift from the computation.

A chloride sample of a coastal aquifer rarely arrives as a clean number. The laboratory reports "< 50" or
"> 5000 mg/L", old surveys give classes, a field switch says only "above 250 mg/L", and a pumped well mixes
water over a screen tens of metres long. PROBIT-GO assimilates all of these exactly into a Gaussian model of
the depth of the mixing zone:

1. **The exact posterior.** Readings and censored, classed or switched reports enter one posterior, a normal
   law conditioned on a box of latent values (a unified skew-normal law). Its moments, its evidence and the
   probability of any goal are box probabilities of a multivariate normal law (Theorem 1).
2. **The screen transform.** The seawater fraction of a sample averaged over a screen is, after one
   monotone transform, an exact linear reading of the depth of the mixing zone, whatever the length of the
   screen (Theorem 2).
3. **The laboratory window.** A measured value is a reading only inside a window computed before the data
   from the errors of the analysis and of the end-members; outside it, it enters as an event (Lemma 2,
   Proposition 1).
4. **The worth of a report.** The share of the information of an exact reading that a report keeps has a
   closed form; a switch keeps at most 2/π, and the best classes follow the Lloyd-Max condition
   (Theorem 3, Corollary 2).
5. **What dropping and clipping cost.** Dropping censored values or replacing them by the limit biases the
   depth by amounts computed in closed form (Proposition 2).
6. **Width and roughness from the evidence.** The evidence of the exact posterior weighs the width of the
   mixing zone and the roughness of the interface; samples at two depths are needed (Theorem 4,
   Proposition 3).
7. **The exact filter.** Over time, the exact posterior is a Kalman filter for the state and the latent
   values of the events, with a bound on the error of pruning old events (Theorem 5, Lemma 3).

## Requirements

* MATLAB R2016b or later, or GNU Octave 7 or later. No toolbox is needed. The results in `res/` were
  computed with GNU Octave 8.4.0.
* To build the Word file only: Python 3.9 or later, `python-docx`, `lxml`, `numpy`, and `pandoc` on the path.

## Running

In MATLAB or Octave, from this folder:

```matlab
pb_exp_exact;      % E1: Theorem 1, Corollary 1                      -> out/exact.mat
pb_exp_screen;     % E2: Lemma 1, Theorem 2                          -> out/screen.mat
pb_exp_lab;        % E3: Lemma 2, Proposition 1                      -> out/lab.mat
pb_exp_info;       % E4: Theorem 3, Corollary 2                      -> out/info.mat
pb_exp_drop;       % E5: Proposition 2                               -> out/drop.mat
pb_exp_evidence;   % E6: Theorem 4, Proposition 3                    -> out/evidence.mat
pb_exp_filter;     % E7: Theorem 5, Lemma 3                          -> out/filter.mat
pb_exp_compare;    % E8: three years of monitoring, all statements   -> out/compare.mat
pb_exp_profile;    % E9: a logistic profile (Section 6.2)            -> out/profile.mat
pb_exp_example;    % the worked example of Appendix B                -> out/example.mat
pb_collect;        % res/probit_go.json (every number quoted by the text) and res/log_*.txt
pb_figs;           % figs/*.pdf, figs/*.png (300 dpi), figs/hires/*.png (600 dpi)
```

Without a display, GNU Octave draws the figures with `xvfb-run -a octave --no-gui --eval "pb_figs"`.

With GNU Octave 8.4 on one processor core each, E2 and the worked example take a few seconds, E1 about
2 min, E4 4 min, E5 6 min, E6 and E9 7 min, E3 20 min, E7 21 min and E8 36 min. The seeds are fixed in the
scripts. MATLAB draws other random numbers than Octave from the same seeds, so in MATLAB the Monte Carlo
numbers differ from those in `res/` within their standard errors, and every exact number agrees up to
rounding.

To build the article (Word, every formula native OMML):

```bash
python3 build_probit_doc.py            # -> PROBIT_GO_article.docx
```

## Layout

| Path | Content |
|---|---|
| `lib/pb_post.m`, `lib/pb_tmvn.m` | the exact posterior of Theorem 1; box probabilities, moments and evidence of a truncated normal law |
| `lib/pb_fbar.m`, `lib/pb_tinv.m` | seawater fraction of a sample over a port or a screen; the screen transform T (Theorem 2) |
| `lib/pb_window.m`, `lib/pb_rule.m` | the laboratory window (Proposition 1); what one analysis says about the depth (reading or event) |
| `lib/pb_psi.m` | the information fraction of a reporting scheme (Theorem 3) |
| `lib/pb_af.m` | the exact filter of Theorem 5 |
| `lib/pb_goalcdf.m` | distribution function of a goal under the exact posterior |
| `lib/pb_system.m`, `lib/pb_disc.m`, `lib/pb_net.m` | the synthetic aquifer as a discrete linear Gaussian system; its networks |
| `lib/pb_twin.m`, `lib/pb_campaign.m`, `lib/pb_draw.m`, `lib/pb_run.m` | twins, sampling campaigns, measured chloride and the methods compared in E8 |
| `lib/mg_*.m`, `mg_par.m` | the synthetic coastal aquifer and its clay layer (shared with MIRAGE-GO) |
| `pb_par.m`, `pb_setup.m` | parameters; path and output folders |
| `pb_exp_*.m` | experiments; each writes `out/<name>.mat` and `out/log_<name>.txt` |
| `pb_collect.m`, `pb_figs.m` | results file of the text; figures |
| `res/` | results of the synthetic experiments, logs and the verified references (`refs_probit.json`) |
| `figs/` | figures of the synthetic part |
| `build_probit_doc.py`, `text_probit*.py`, `probit_common.py` | builder of the article from `res/` |
| `tools/` | Word helpers of the builder, the LaTeX-to-OMML converter and the bookmarks of the PDF (`pdf_outline.py`) |
| `fetch_refs_probit.py` | checks every reference against Crossref and writes `res/refs_probit.json` |

The file names of the figures follow the full article: figures 9 and 10 belong to the field application.

## Field application

Section 5 of the article applies PROBIT-GO to the Fushë-Kuqe aquifer (Albania). The inputs, the code and the
results derived from the data of the chloride study (`res_fk/`) are not public, and neither is the text
module of that section. Without them, `pb_figs` draws the synthetic figures only, and `build_probit_doc.py`
writes the article without the field section.

## Data policy

This repository holds code, documentation and synthetic data only. Never commit: data provided by end-users
or well owners, results for an individual asset, sensor or well locations, thresholds of operational alarms,
or any file marked restricted.

## Citation

Zeqiraj, D., 2026. Censored, classed and screen-averaged: exact assimilation of chloride samples of the mixing
zone in coastal aquifers. Manuscript submitted for publication.
