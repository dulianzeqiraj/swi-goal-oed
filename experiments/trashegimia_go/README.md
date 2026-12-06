# TRASHËGIMIA-GO: the prior of the inheritance, reduced to the footprint of the sample

*Trashëgimia* is Albanian for the inheritance: the salt that was already in the aquifer when pumping began. This
experiment builds on DEFTERI-GO (`experiments/defteri_go`), the exact salt and water ledger of one sample.

**The question.** A sample with high chloride can come from relic seawater left in the aquifer before pumping, or
from modern intrusion caused by the pumping. By Proposition 2 of DEFTERI-GO, no conservative ratio can tell the two
apart. The answer then rests on a prior over the onset field c0 (hundreds or thousands of cell values) and over
the parameters (here the freshwater inflow Q). Which part of such a prior does the sample actually see?

**The idea.** Take a variable-density model whose time steps have converged. Along that trajectory the transport
step is affine, and one backward sweep of DEFTERI-GO gives the footprint of the sample, w = S^1 lam^1 >= 0. For
the fluxes of the trajectory:

    G = w' c0 + (seawater that entered after the onset)

* **Proposition 3 (reduction of the prior).** For given fluxes, the sample depends on the onset field only through
  the scalar R = w' (c0 - cn), where cn is the natural state.
  * Any prior pi(c0) on the whole field acts on the sample only through the prior it implies on the relic share
    rho = w' (c0 - cn) / G.
  * That one-dimensional prior can be checked by Monte Carlo before any inference, with no extra model run.
  * Directions with w' dc0 = 0 are invisible to the sample.
* **Corollary (derivative and Jacobian).** For a family c0(a) = cn + a (1 - cn) e, the footprint also gives
  dG/da = w' ((1 - cn) e). Along the hypotheses that reproduce the sample, p(Q | G*) ∝ pi_Q(Q) pi_a(a*(Q)) / |dG/da|.
  The prior sensitivity follows from power scaling as dE[kappa]/dalpha = Cov_post(kappa, log pi).

Under density coupling the fluxes themselves depend on c0, so Proposition 3 is exact for the frozen fluxes and
approximate for the full model. The experiment measures how good the approximation is.

## Numerical proof (synthetic section of DEFTERI-GO, no site data)

* **Setting.** Same section, wells and pumping schedule as DEFTERI-GO. The one sample is the pumped water in mid-2001
  under the relic hypothesis HR: 1746.4 mg/L of chloride.
* **Hypotheses.** Relic water of amplitude a in the low-permeability zone, c0 = cn + a (1 - cn) on those cells, and a
  freshwater inflow Q from 0.71 to 2.8 m²/d.
* **Truth.** The test case is Q = 0.86 m²/d (the HX inflow of DEFTERI-GO), which needs a* = 0.173.
* **Run.** Logged in `out/run_log.txt` and `out/figs/log_tr.txt` (GNU Octave 8.4, one core, 9.3 min).
* **Caused share kappa.** Pumped minus natural trajectory from the same onset field, as a share of the chloride of
  the sample (the same measure as the 12 / 98 / 54 % of DEFTERI-GO).

**Every inflow from 0.71 to 2.8 m²/d explains the same sample**

| Q (m²/d) | 0.71 | 0.78 | 0.86 | 1.0 | 1.2 | 1.4 | 2.0 | 2.8 |
|---|---|---|---|---|---|---|---|---|
| relic amplitude a* | 0 | 0.097 | 0.173 | 0.264 | 0.335 | 0.375 | 0.500 | 0.711 |
| relic share rho | 0 | 0.34 | 0.63 | 0.89 | 0.99 | 1.00 | 1.00 | 1.00 |
| caused share of the chloride kappa | 0.98 | 0.75 | 0.56 | 0.34 | 0.18 | 0.14 | 0.12 | 0.10 |
| pumped Cl in 1985 (mg/L) | 92 | 454 | 724 | 1087 | 1429 | 1650 | 2240 | 2773 |
| dCl/da, footprint / full run | 1.07 | 1.10 | 1.13 | 1.17 | 1.15 | 1.11 | 1.07 | 1.05 |

**The footprint against full runs**

* **Derivative.** The footprint derivative exceeds the full one by 5-17 %, because the extra salt makes the water
  denser and changes the flow.
* **Calibration.** From the same start, footprint plus secant steps need 5 runs and Illinois regula falsi needs 6.
  The footprint is not useful for speed.
* **Random relic fields.** Twelve Gaussian fields were tested, with correlation lengths of 200 m and 1000 m.
  * They change the sample by 33 to 975 mg/L.
  * The prediction G0 + w' dc0 has a median error of 8.2 % and a largest error of 67 mg/L.
  * Multiplied by the feedback factor measured along the hypothesis family (0.917), the median error is 1.0 % and
    the largest is 28 mg/L, which is 1.6 % of the sample.
  * Fields with the same w' dc0 give nearly the same sample, whatever their shape.
* **Footprints of two samples.** The mid-2001 sample draws on 336 cells with weight above 1e-3, and 33 % of its
  weight lies in the low-K zone. The 1985 sample has 21 % of its weight there. The cosine between the two footprints
  on the relic field is 0.57, so the record sees the inheritance from a different direction.

**The prior that field priors imply (20 000 draws, no model runs)**

| prior on the relic field (amplitude uniform on 0-0.4) | mean rho | 5-95 % | P(rho > 1): impossible |
|---|---|---|---|
| uniform shape in the low-K zone | 0.72 | 0.08-1.37 | 0.31 |
| random shape, 200 m correlation | 0.36 | 0.04-0.76 | 0.002 |
| random shape, 1000 m correlation | 0.36 | 0.03-0.82 | 0.009 |

* A prior that looks harmless at the level of the field puts 31 % of its mass on relic shares the sample excludes.
* The choice of shape halves the prior mean of the relic share. The correlation length matters much less.

**Posterior of the caused share (truth 0.563)**

| prior on (Q, a) | sample alone: mean | 5-95 % | power-scaling (sd) | with the 1985 record: mean | 5-95 % |
|---|---|---|---|---|---|
| P1: PC prior on a, P(a > 0.5) = 0.05 | 0.370 | 0.111-0.914 | 0.98 | 0.567 | 0.489-0.649 |
| P2: flat in Q and a | 0.173 | 0.105-0.530 | 0.00 | 0.562 | 0.484-0.642 |
| P3: lognormal on Q (median 1.6, sd 0.2) | 0.140 | 0.114-0.194 | -0.15 | 0.542 | 0.464-0.620 |

**What the numbers show**

* **The sample alone leaves the answer to the prior.** The three priors give a caused share between 0.14 and 0.37.
  P3 is confident and wrong: its 90 % interval excludes the truth.
* **A flat prior is not neutral.** The relic hypotheses occupy most of the inflow range, and the sample is less
  sensitive to a there, which raises the Jacobian 1/|dG/da|. A flat prior on (Q, a) therefore votes for relic water.
* **Power scaling alone does not catch it.** It flags P1 (0.98 posterior sd) but not P3 (-0.15 sd), and a flat prior
  cannot be power-scaled at all. Comparing priors along the manifold catches all three, and the footprint makes that
  comparison cheap: three or four runs per inflow and one backward sweep.
* **The record decides.** With the 1985 chloride (724 ± 72 mg/L), all three priors agree to within 0.03 and cover
  the truth.

## Files

| file | content |
|---|---|
| `tr_base.m` | section, natural state, steps and pumping up to the sample (reuses DEFTERI-GO) |
| `tr_relic.m` | onset field cn + a (1 - cn) e (relic water of amplitude a and shape e) |
| `tr_march.m` | pumped march of the coupled variable-density model to the sample |
| `tr_footprint.m` | **TRASHËGIMIA-GO**: footprint w = S^1 lam^1 of the sample (one backward sweep of DEFTERI-GO) |
| `tr_newton.m` | relic amplitude that gives the sample (footprint derivative, then secant) |
| `tr_modern.m` | sample under modern intrusion only (used when the DEFTERI-GO calibration cache is absent) |
| `tr_grf.m` | random relic shapes Phi(Z), Z a Gaussian field with exponential covariance |
| `tr_posterior.m` | posterior along the manifold, interval of kappa, power-scaling sensitivity |
| `tr_experiment.m` | the numerical proof; writes `out/tr_results.mat` |
| `tr_figs.m` | three figures (PNG 300 dpi and PDF) in `out/figs` and `out/figs/log_tr.txt` with every number drawn |
| `out/run_log.txt`, `out/figs/log_tr.txt` | logs of the run reported here (`.mat`, `.png` and `.pdf` are not tracked) |

## Run

From the repository root, in GNU Octave 8 or MATLAB:

    octave --no-gui --eval "run('experiments/trashegimia_go/tr_experiment.m')"   % about 10 min
    xvfb-run -a octave --no-gui --eval "cd('experiments/trashegimia_go'); tr_figs"

The experiment adds `experiments/defteri_go`, its `lib` and `chloride_fk/matlab` to the path. It reads the
calibration cache `experiments/defteri_go/out/df_calib.mat` when present and computes the calibration otherwise.

## Data

The section is synthetic, with typical values for a confined coastal sand aquifer. The code contains no site
data, well locations or results for an individual asset.
