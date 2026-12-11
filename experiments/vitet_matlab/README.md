# VITET-GO

**How many years of logs does a pumping agent need? Exact limits on learning to control seawater intrusion.**

This repository holds the MATLAB code of the article of the same title (Zeqiraj, submitted). The code
computes every number, table and figure of the article. The text is built from one results file, so a number
in the text cannot drift from the computation. *Vitet* is Albanian for "the years".

Deep reinforcement learning promises pumping rules for coastal aquifers learnt from operating records, but
not how many years of records an agent needs, or which records teach fastest. VITET-GO answers both, exactly,
for a linear-Gaussian test aquifer whose clays store salt that no well reads:

1. **The excess cost is a distance.** For any rule that uses the records only, linear or not, randomised or
   not, the long-run excess over the optimal cost is the mean square of the departure of its action from the
   optimal action on the same records (Theorem 1). A rule can therefore be certified from its own records,
   without running the optimal rule beside it (Corollary 1).
2. **The floor of the years.** A learner whose rules lie in a regular family cannot, locally and
   asymptotically, lose less than tr(G I⁻¹)/N after N months of logs, with the Fisher information I and the
   curvature G of the cost computed exactly by Stein equations (Theorem 2, Proposition 1). A rule within 1%
   of the optimum takes 21 years of logs of careful operators for a four-coefficient physical model and 45
   years for an eight-coefficient one.
3. **Which logs teach fastest.** A detuning of the operators lowers the floor in proportion to the square root
   of its extra cost, a recorded perturbation only in proportion to its cost (Theorem 3): timid operators
   produce the most informative logs, while the coverage measures of offline learning rank their logs the
   worst.
4. **Valuing a rule from one record.** The error of a critic is set by the slow modes of the clays: valuing a
   rule to 1% from one record takes about 19 800 years of logs model-free and 10 800 with the physics,
   against 21 years for controlling to 1% (Theorem 4).
5. **The tail.** Quantile critics of rare salinity and a dry decade that normal logs never contain
   (Theorem 5).
6. **The exact window.** Four past rates and the current and three past readings hold the filtered state of
   the aquifer, the hidden clay salt included, whenever the rule is observable (Theorem 6).
7. **The landscape.** Over linear rules on that window the excess is an exact quadratic form; gradient
   descent reached the optimum from every start, while policy iteration leaves the class of window rules
   (Propositions 2 and 3).
8. **Three errors of a deep agent.** Approximation, estimation and optimisation errors of tanh agents trained
   in fitted models, measured exactly; the estimation error is the floor of item 2 (Section 10).

## Requirements

* MATLAB R2016b or later, or GNU Octave 7 or later. No toolbox is needed. The results in `res/` were
  computed with GNU Octave 8.4.0, one thread per process (`OMP_NUM_THREADS=1`).
* To build the Word file only: Python 3.9 or later, `python-docx`, `lxml` and `pandoc` on the path; for the
  PDF, LibreOffice, `pdftotext` and `pypdf`.

## Running

In MATLAB or Octave, from this folder:

```matlab
vt_setup;                               % path and output folders
vt_exp_identity;                        % E1:  Theorem 1, Corollary 1
vt_exp_floor;                           % E2:  Theorem 2, Proposition 1
for p = 1:3, vt_exp_mc(p, 3, 1); end    % E3:  Monte Carlo of the learner, four coefficients (phys4)
for p = 1:2, vt_exp_mc(p, 2, 2); end    % E3:  the same, eight coefficients (phys8)
vt_exp_coverage;                        % E4:  Theorem 3
vt_exp_monitor;                         % E5:  monitoring networks judged by the floor
vt_exp_critic;                          % E6:  Theorem 4(a)
vt_exp_omega;                           % E6o: Theorem 4(b), (c)
vt_exp_tail;                            % E7:  Theorem 5
vt_exp_window;                          % E8:  Theorem 6(a)
vt_exp_window2;                         % E8b: Theorem 6(b)
for p = 1:2, vt_exp_deep(p, 2); end     % E9:  deep agents (Section 10)
vt_exp_r2dev;                           % E9b: the clay salt in the window (needs E9)
for w = 1:6, vt_exp_landscape(w); end   % E10: Proposition 2, six windows
vt_exp_hesswin;                         % E10b: Proposition 2, the exact quadratic form
vt_exp_closure;                         % E11: Proposition 3
vt_collect;                             % res/vitet.json (every number quoted by the text) and res/log_*.txt
vt_figs;                                % figs/*.pdf, figs/*.png (300 dpi), figs/hires/*.png (600 dpi)
```

Each experiment writes `out/<name>.mat`. The parts of E3 and E9 and the windows of E10 are independent and
can run in separate processes at the same time. Without a display, GNU Octave draws the figures with
`xvfb-run -a octave --no-gui --eval "vt_setup; vt_figs"`.

With GNU Octave 8.4 on one processor core each, E1, E2, E4, E5 and E6 take seconds; a part of E3 takes
about 27 min (phys4) or 75-85 min (phys8), a part of E9 about 25 min, and a window of E10 12-26 min. The
seeds are fixed in the scripts. MATLAB draws other random numbers than Octave from the same seeds, so in
MATLAB the Monte Carlo numbers differ from those in `res/` within their standard errors, and every exact
number agrees up to rounding.

To build the article (Word, every formula native OMML) and its PDF with bookmarks:

```bash
python3 build_vitet_doc.py                                  # -> VITET_GO_article.docx
soffice --headless --convert-to pdf VITET_GO_article.docx  # -> VITET_GO_article.pdf
python3 tools/pdf_outline.py VITET_GO_article.pdf VITET_GO_article_bookmarked.pdf
```

## Layout

| Path | Content |
|---|---|
| `lib/vt_par.m`, `lib/vt_model.m` | the test aquifer (monthly step) and the physical model classes, pumping as a forcing |
| `lib/vt_lqg.m`, `lib/vt_lqg_filter.m`, `lib/vt_dare.m`, `lib/vt_stein.m` | the records-only optimal rule: steady Kalman filter, Riccati and Stein equations |
| `lib/vt_logged.m`, `lib/vt_simlog.m`, `lib/vt_simrule.m`, `lib/vt_jrule.m` | the logged world of the operators; records under any rule, linear or not |
| `lib/vt_excess_lin.m` | both sides of the identity of Theorem 1 for linear rules, exactly |
| `lib/vt_fisher.m`, `lib/vt_hess.m`, `lib/vt_filtder.m`, `lib/vt_hessfd.m` | exact Fisher information and cost Hessian (Proposition 1); finite-difference checks |
| `lib/vt_datanll.m`, `lib/vt_nll_asym.m`, `lib/vt_mle.m`, `lib/vt_plugcost.m` | likelihood of the logs, the maximum-likelihood learner and the true cost of its rule |
| `lib/vt_lrv.m`, `lib/vt_acf_quad.m`, `lib/vt_cov.m`, `lib/vt_quadfeat.m`, `lib/vt_bvnup.m` | long-run variance of the logged cost (Theorem 4), features of the critic, exceedance pairs (Theorem 5) |
| `lib/vt_window.m`, `lib/vt_winsys.m`, `lib/vt_winfun.m`, `lib/vt_wincov.m`, `lib/vt_arx_of.m` | window rules: state-space form, exact cost and gradient, window covariance, window form of a filter rule |
| `lib/vt_ctrl_grad.m`, `lib/vt_cost_ctrl.m`, `lib/vt_hesswin.m` | exact cost of a linear controller and its derivatives; the quadratic form of Proposition 2 |
| `lib/vt_r2win.m`, `lib/vt_r2dev.m` | the share of the filtered clay salt that a window keeps |
| `lib/vt_mlp_*.m` | the pumping network on the window, its training by back-propagation through time and Adam, its deployment |
| `lib/vt_bfgs.m` | gradient descent with Armijo steps and BFGS |
| `lib/vt_ncdf.m`, `lib/vt_ninv.m`, `lib/vt_quantile.m`, `lib/vt_json.m`, `lib/vt_flush.m` | normal law, quantiles, JSON output and screen output, without a toolbox |
| `vt_setup.m` | path and output folders |
| `vt_exp_*.m` | experiments; each writes `out/<name>.mat` |
| `vt_collect.m`, `vt_figs.m` | results file of the text; figures |
| `res/` | results, logs of the experiments and the verified references (`refs_vitet.json`) |
| `figs/` | figures of the article (drawn by `vt_figs`) |
| `build_vitet_doc.py`, `text_vitet*.py`, `vitet_common.py` | builder of the article from `res/` |
| `tools/` | Word helpers of the builder, the LaTeX-to-OMML converter and the bookmarks of the PDF (`pdf_outline.py`) |
| `fetch_refs_vitet.py` | checks every reference against Crossref and writes `res/refs_vitet.json` |

No field data were used: the aquifer of the article is a test aquifer, defined in `lib/vt_par.m`.

## Data policy

This repository holds code, documentation and synthetic data only. Never commit: data provided by end-users
or well owners, results for an individual asset, sensor or well locations, thresholds of operational alarms,
or any file marked restricted.

## Citation

Zeqiraj, D., 2026. How many years of logs does a pumping agent need? Exact limits on learning to control
seawater intrusion. Manuscript submitted for publication.
