# DEFTERI-GO: the exact salt and water ledger of a sample in a variable-density coastal aquifer

Innovation of the world survey "Who else is chasing the chloride? A world survey of how the source of chloride is
identified in seawater-intrusion cases" (96 verified studies). *Defteri* is Albanian for the ledger.

Not to be confused with GJURMA-GO (`experiments/gjurma_go`, review 42: multi-species transport with a
stoichiometric learned closure).

**The question.** Where and when did the salt of this water sample enter the aquifer, and where and when did its
water enter? The survey finds no study that answers this exactly for one sample. Tracers and ratios tell how much
seawater a sample holds. Models draw maps and scenarios. Adjoint backward probabilities (Neupauer and Wilson,
1999, 2001) assume a given, density-independent flow and no salt at the start.

**The idea.** Take a variable-density model whose time steps have converged. Along that trajectory the face
fluxes of every step are fixed, so the transport step is affine in the seawater fraction c:

    J^n c^n = S^n c^(n-1) + sum_g b_g^n,        J^n 1 = S^n 1 + sum_g w_g^n   (water, discrete continuity),

where S^n is the storage matrix (phi vol / dt), b_g^n is the seawater entering through gateway g (sea face,
lateral exchange) and w_g^n is the water entering through gateway g (the inland fresh boundary included).

For a sample G = o' c^N (weights o >= 0 on the screened cells), one backward sweep

    (J^N)' lam^N = o,        (J^n)' lam^n = S^(n+1) lam^(n+1),   n = N-1, ..., 1

gives two exact ledgers:

    G      = (S^1 lam^1)' c^0 + sum_n sum_g (lam^n)' b_g^n     (salt: by cell at the onset, gateway and step)
    o' 1   = (S^1 lam^1)' 1   + sum_n sum_g (lam^n)' w_g^n     (water: the same, for the water)

* **Proposition 1.** The ledgers are exact; no linearisation is involved. If every J^n is an M-matrix (monotone
  scheme), every term is non-negative and each ledger is a distribution.
* **Corollary 1.** The two ledgers differ only through the salt present at the onset and through the fresh
  inflows. A sample can be old in its salt and young in its water; an age tracer of the water dates only the
  water ledger.
* **Proposition 2.** For conservative ions moving with the same operator, the composition of the sample is
  C = f + G (s - f) whatever the history. No conservative ratio (Cl/Br included) can tell relic seawater from
  modern seawater.

DEFTERI-GO answers where the salt came from (provenance). How much chloride the pumping caused is a different
question, and BINJAKU-T (`lib/bt_sweep.m`) answers it exactly by comparing the pumped and natural trajectories.
The experiment computes both.

## Numerical proof (synthetic section, no site data)

* **Section.** A confined coastal section 5 km long and 80 m thick: 1000 cells of 100 m x 4 m.
  * Conductivity 30 m/d, with a 3 m/d zone between 1 and 3 km from the shore and 40-80 m deep.
  * Porosity 0.25; dispersivities 10 m and 1 m.
* **Wells.** A well field screened 8-28 m deep, 1.4-1.6 km from the shore. It pumps from 1965 in quarterly
  steps until 2030.
* **Hypotheses.** Three hypotheses are tuned by Illinois regula falsi to give the same chloride in the pumped
  water in mid-2001:
  * **HR:** relic seawater in the low-permeability zone, with a strong freshwater inflow;
  * **HM:** modern intrusion only, with a lower freshwater inflow;
  * **HX:** a mixture of the two.

Results of the run logged in `out/run_log.txt` and `out/figs/log_df.txt` (GNU Octave 8.4, one core). All three
hypotheses give 1746 mg/L of chloride in the pumped water in mid-2001, and by Proposition 2 the same conservative
chemistry.

**Verification of the ledger**

| | HR | HM | HX |
|---|---|---|---|
| salt ledger closure (relative) | 4.5e-15 | 9.4e-16 | 2.7e-15 |
| agreement with 5 forward tag runs | 4.7e-16 | 2.3e-16 | 4.7e-16 |
| one backward sweep / five tag runs (s) | 0.88 / 4.26 | 0.71 / 4.17 | 0.83 / 3.84 |

**Where the salt of the mid-2001 sample sat or entered (%)**

| | low-K zone, 1965 | elsewhere, 1965 | sea face 1965-75 | sea face 1975-90 | sea face 1990-2001 |
|---|---|---|---|---|---|
| HR | 100.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| HM | 30.81 | 67.29 | 1.62 | 0.28 | 0.00 |
| HX | 71.40 | 27.80 | 0.69 | 0.10 | 0.00 |

**What the numbers show**

* **The salt was already there.** Even under modern intrusion only (HM), 98 % of the pumped salt was in the
  aquifer before pumping began in 1965. The pumping moved the natural wedge; it did not bring new salt within
  36 years.
* **Water-age tracers cannot separate the hypotheses.** The water present in 1965 makes up 99.98 % (HR), 99.83 %
  (HM) and 99.93 % (HX) of the sample, so tritium or radiocarbon in the pumped water would read the same in all
  three.
* **Provenance is not causation** (BINJAKU-T, closure within 8.1e-4 of the effect).
  * Each sample splits into chloride without pumping plus chloride caused by the pumping:
    * HR: 1534 + 212 mg/L (12 % caused);
    * HM: 35 + 1711 mg/L (98 % caused);
    * HX: 796 + 950 mg/L (54 % caused).
  * In HM the pumping of 1975-90 caused 973 mg/L, while the salt that entered in 1975-90 contributes 4.8 mg/L.
* **The chloride record decides.** The pumped chloride in 1975 is 1823, 37 and 483 mg/L (HR, HM, HX).
  * Under HR it peaks at 2243 mg/L in 1984.
  * Under HM it is 160 mg/L in 1990 and peaks at 3102 mg/L in 2010.
  * In space, a sample at 0.95 km and 42 m depth separates HR from HM by 10 931 mg/L.

## Files

| file | content |
|---|---|
| `df_cfg.m` | parameters of the synthetic section (geometry, conductivity, pumping schedule, relic water) |
| `df_section.m` | grid, low-permeability zone and well field, built on `fkcl_vd_init` (`chloride_fk/matlab`) |
| `df_natural.m` | steady natural state without pumping |
| `df_run.m` | initial field (with or without relic water) and the pumped march 1965-2030 |
| `df_ledger.m` | **DEFTERI-GO**: one backward sweep, the exact salt and water ledgers of a sample |
| `df_tag.m` | forward tag run along the realised fluxes (independent check of the ledger) |
| `df_illinois.m` | Illinois regula falsi (calibration of HM and HX) |
| `df_experiment.m` | the numerical proof: calibration, ledgers, tag runs, BINJAKU-T split; writes `out/df_results.mat` |
| `df_figs.m` | five figures (PNG 300 dpi and PDF) in `out/figs`, and `out/figs/log_df.txt` with every number drawn |
| `lib/vdt_*.m` | implicit variable-density flow and transport step (Newton on the bordered system), operators, march |
| `lib/bt_sweep.m`, `lib/bt_secant.m` | BINJAKU-T: exact space-time attribution of the difference between two trajectories |
| `out/run_log.txt`, `out/figs/log_df.txt` | logs of the run reported here (`.mat`, `.png` and `.pdf` are not tracked) |

## Run

From the repository root, in GNU Octave 8 or MATLAB:

    octave --no-gui --eval "run('experiments/defteri_go/df_experiment.m')"   % about 4 min
    xvfb-run -a octave --no-gui --eval "cd('experiments/defteri_go'); df_figs"

On a machine without a display, `xvfb-run` is needed for the figure patches to be drawn. The calibration is
cached in `out/df_calib.mat`; delete it to calibrate again.

## Data

The section is synthetic, with typical values for a confined coastal sand aquifer. The code contains no site
data, well locations or results for an individual asset.
