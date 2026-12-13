# RELIC-GO: relic or modern seawater?

Code and text of the article *Relic or modern seawater? Operator bounds and marker identities for the origin of
chloride in coastal aquifers* (9 December 2026, English), with the MATLAB code of its synthetic verification and of
its application to a field site. The paper comes as an article and its Supplementary Material, which the same code
writes: the basic statements are proved in the article, the others in the supplement, whose numbers carry an S.

**The question.** Chloride in a coastal well can be modern seawater, which belongs to the present circulation (the
wedge, seawater drawn in by pumping), or relic seawater from an earlier marine stage. The two call for opposite
decisions, and a chloride value cannot tell them apart.

**The innovation.** A theory of bounds and identities for the origin of chloride. It does not reconstruct one history:
it derives what every admissible history must satisfy, in the discrete variable-density transport model itself, so
that every statement can be checked to round-off.

1. *Exact labels* (Proposition 1). Two labels carried by the realised flow split the chloride of any sample into a
   relic part and a modern part; adjoint weights give both parts for every initial relic field.
2. *One operator-contrast identity* (Theorem 1) for the deviation of any marker from chloride, with four corollaries:
   conservative markers of marine signature are blind to the origin for every flow; a retarded cation shows a deficit
   where chloride has risen and an excess where it has fallen; the heavy chlorine isotope deviates only where
   chloride moves by molecular diffusion; a decaying marker is a clock.
3. *Survival cap* (Theorem 2). Along a given flow, the relic part that any relic of a given age can still supply to
   a sample is bounded, and so is the age of a relic that supplies a given part; the cap decays in the end at the
   rate of the slowest flushing mode.
4. *Forgetting* (Theorem S1). The ratio of what two samples receive from a relic lies in a sharp interval that
   shrinks with the age (projective metric of Hilbert, contraction theorem of Birkhoff), so the relic part of a
   later sample is bounded from both sides without knowledge of the relic field.
5. *Sharp identified sets* (Proposition S1). The values that the data admit for any linear quantity of the relic form
   an interval whose ends are attained by threshold fields (continuous knapsack).
6. *Diffusion-limited release* (Proposition 2). A relic in a layer of low permeability supplies at most the
   half-space flux, which turns an observed concentration into an upper limit on the flow of the layer that receives
   it, and gives the chlorine-isotope signature of the released chloride.

7. *Rise between two sections* (Corollary 3). The rise of the relic concentration along a layer, between two wells
   on one line of flow, limits the flow of that layer: the limit is the release of the faces by diffusion plus the
   salt that the water of the stretch held at the start of the count, and the second term cannot be dropped. The
   chloride that remains in the releasing layer becomes isotopically heavy by a relation that contains neither
   thickness, nor diffusion coefficient, nor time.
8. *Exchange as it is* (Theorem 3, Proposition S3). For sodium that exchanges by a non-linear isotherm the marched
   deviation equals a secant identity with positive weights. A deficit records chloride that rose and an excess
   chloride that fell, in any dimension and for any history of the flow, under two hypotheses on the isotherm; for
   the isotherm of Gaines and Thomas the second one is an explicit condition on the fresh end-member.
9. *Robust cap* (Theorem S2, Corollary S3). The survival cap for any sequence of flows from a family, by dynamic
   programming over the step matrices; its decay rate is an eigenvalue of a monotone operator and bounds the joint
   spectral radius of the family. The bound of a family is not that of its slowest member. A corollary bounds the
   salt left behind by a shore that moved.
10. *A certificate without a flow model* (Theorem 4). Salt that is more concentrated than everything that has
    surrounded it since a given time was there at that time (discrete maximum principle on a set of cells).
11. *Salt held against the flow* (Proposition 3). A comparison principle that contains Theorem 4: salt that enters
    a set through its border stays below a comparison vector times the largest value met on the border. For a
    stationary flow the smallest such vector is the return fraction, which one solve gives. In closed form it is
    the product of the return ratios of the slices, the smaller roots of one quadratic per cell, and for layered
    flow with upwind advection it is (1 + Δx/d_L)^(−j), which tends to exp(−x/d_L): salt is held against a flow
    over a few dispersion lengths only. A ledger of a cut shows that a profile which thins out more slowly marks a
    store that is being emptied, or a supply within it.
12. *Which measurements decide* (Theorem S3). For given candidate origins the shares that a panel of markers admits
    form a polytope; the precision that detects a share has a closed form; the smallest deciding panel is a
    set-covering problem.

Proposition S2 gives the order to which the statements for a frozen flow hold in the coupled model.

## Files

| file | what it does |
|---|---|
| `rg_setup.m`, `rg_par.m` | paths and the parameters shared by the experiments. The transport library is that of LEDGER-GO (`../defteri_go/lib`), the synthetic section that of LEDGER-GO and LEGACY-GO (`../trashegimia_go`), the grid that of the chloride study (`../../chloride_fk/matlab`) |
| `lib/rg_base.m`, `rg_frozen.m`, `rg_history.m`, `rg_pumped.m`, `rg_age_nl.m` | synthetic section, the step operator along a realised flow, coupled histories with exact labels and adjoint weights |
| `lib/rg_marker.m`, `rg_moldiff.m` | a non-conservative marker along a history and the identity of Theorem 1; the molecular-diffusion part of the operator |
| `lib/rg_principal.m`, `rg_aged.m` | slowest flushing mode (right and left vectors); survival weights by powers of the step operator |
| `lib/rg_hilbert.m`, `rg_birkhoff.m` | projective distance of Hilbert, projective diameter and contraction coefficient of Birkhoff |
| `lib/rg_knap.m` | sharp bound of a linear target over bounded fields that reproduce one datum |
| `lib/rg_slab.m` | series solution of the release of a layer with fresh faces, and the half-space flux |
| `lib/rg_gt.m`, `rg_exchange.m`, `rg_cap.m` | the isotherm of Gaines and Thomas for sodium against the lumped divalent cations; sodium along a realised history by Newton's method, the secant identity of Theorem 3 with its adjoint weights and the bound by the falls; a bound on the sodium deviation for every flow, from the chloride alone |
| `lib/rg_lp.m` | sharp bounds of the share of a group of origins over the polytope of Theorem S3 (two linear programmes) |
| `lib/rg_aqsection.m` | the synthetic section with a 16 m layer of very low permeability between two gravel layers |
| `lib/rg_cut.m` | slices of a section along the flow: the water that each cell passes seaward and landward, the return ratios of Proposition 3 and their running maxima, the return fraction of the cells landward of a cut, and the transfers of the ledger |
| `rg_exp_truth.m` | structure of the operators (Lemma 1), labels, three histories with the same chloride, the markers along them, relic strengths 0.02 to 1 in the coupled model → `out/rg_truth.mat` |
| `rg_exp_survival.m` | slowest mode, survival cap against the age, forgetting, the later sample, checks with the coupled model → `out/rg_survival.mat` |
| `rg_exp_family.m` | the inflow is not known: a family of 14 inflows and the identified set of the relic share → `out/rg_family.mat` |
| `rg_exp_aquitard.m` | a relic in a layer of very low permeability: one-dimensional check and the section with a 16 m layer → `out/rg_aquitard.mat` |
| `rg_exp_exchange.m` | Theorem 3 and Proposition S3: hypotheses of the isotherm, the secant identity along four histories, the sign rule on monotone histories (frozen and coupled), the budget, the long flushing, and a fresh water for which the second hypothesis fails → `out/rg_exchange.mat` |
| `rg_exp_chord.m` | the linear model of the sodium with the retardation factor of each zone from the chord of the Gaines-Thomas isotherm over the mixing range, along the four histories of `rg_exp_exchange.m` → `res_fk/syn_chord.json` |
| `rg_exp_capsyn.m` | two bounds on the sodium deviation along the four histories of `rg_exp_exchange.m`: a bound for every flow from the chloride alone (`lib/rg_cap.m`), checked in every cell after every step, and the bound by the falls of the equilibrium loading weighted by the adjoint → `res_fk/syn_cap.json` |
| `rg_exp_robust.m` | Theorems S2 and 4 and Corollary S3: envelopes of a family of five natural flows, their eigenvalues, the bounds of the joint spectral radius, random and periodic sequences, a shore that moves, and the certificate on sets of cells → `out/rg_robust.mat` |
| `rg_exp_decide.m` | Corollary 3 on the section with a layer, with the store of the stretch empty and full at the emplacement; the residual isotope signature of Proposition 2(d); and Theorem S3: random polytopes, the closed form of the precision, the smallest deciding panel → `out/rg_decide.mat` |
| `rg_exp_tail.m` | Proposition 3 on the natural flow of the section: return ratios and return fraction, the product of the running maxima as comparison vector, the closed form of layered flow, the ledger of the cuts along 1000 years of a draining relic, the certificates against those of Theorem 4, and a family of five flows with random sequences → `out/rg_tail.mat` |
| `rg_fk_export.py`, `lib/rg_fk_section.m`, `rg_exp_fk.m` | field site: the three sections of the chloride study (`../../chloride_fk/results`) as inputs of the MATLAB code; structure, survival caps, the later sample, coupled flushing, pumping → `out/rg_fk_<member>.mat` |
| `rg_collect.m` | every number of the article → `res/relic_go.json` (synthetic test) and `res_fk/relic_go_fk.json` (field site) |
| `rg_figs.m` | the ten figures of the synthetic test: 190 mm wide, Arial 10 pt (axis titles 11 pt, panel labels 12 pt), vector PDF with embedded fonts and PNG at 300 dpi in `figs/`, PNG at 600 dpi in `figs/hires/`; every number drawn is printed to `figs/log_figs.txt` |
| `text_relic.py`, `text_relic_a.py`, `text_relic_b.py`, `text_relic_b2.py`, `text_relic_c.py`, `text_relic_c2.py`, `relic_common.py` | the text of the theory and of the synthetic test (front matter and setting; the statements and their proofs, in two parts; the verification, in two parts) and the helpers for numbers and references. The modules keep an earlier numbering of sections and statements; a block `('dest', 'S')` sends text to the supplement, and the builder renumbers sections and statements in both documents |
| `fetch_refs_relic.py` | Crossref records of the references → `res/refs_relic.json` |
| `build_relic_doc.py` | the two Word files, article and Supplementary Material (`--supp FILE`, default `OUT_supplementary.docx`): every formula as native Word mathematics, single line spacing, one empty line above and below a display formula; `--line-numbers` and `--spacing X` for journals that ask for them (uses `../garancia_go/build_gar_doc.py`, `../word_tools` and `../ml_paradigms/word/omml.py`; needs python-docx, lxml and pandoc) |
| `res/log_*.txt` | logs of the eight synthetic runs behind `res/relic_go.json` |
| `res/text_values.json` | two limits of the synthetic test that the text quotes (the Birkhoff coefficient of the longest block and the limit of the layer at the last age), written by `rg_text_values.m` of [dulianzeqiraj/relic-go](https://github.com/dulianzeqiraj/relic-go) |

## Run

GNU Octave 8 or MATLAB, from this folder (times on one core of a 4-core machine):

```
octave --no-gui --eval "addpath(pwd); rg_exp_truth"                # 11 min
octave --no-gui --eval "addpath(pwd); rg_exp_survival"             # 5 min
octave --no-gui --eval "addpath(pwd); rg_exp_family(1, 3)"         # parts 1, 2 and 3 side by side, 4 min each
octave --no-gui --eval "addpath(pwd); rg_exp_family('collect')"
octave --no-gui --eval "addpath(pwd); rg_exp_aquitard"             # 5 min
octave --no-gui --eval "addpath(pwd); rg_exp_exchange"             # 6 min
octave --no-gui --eval "addpath(pwd); rg_exp_chord"                # 1 min, after rg_exp_exchange
octave --no-gui --eval "addpath(pwd); rg_exp_capsyn"               # 2 min, after rg_exp_truth
octave --no-gui --eval "addpath(pwd); rg_exp_robust"               # 14 min
octave --no-gui --eval "addpath(pwd); rg_exp_decide"               # 4 min
octave --no-gui --eval "addpath(pwd); rg_exp_tail"                 # 20 s
python3 rg_fk_export.py                                            # field site, inputs of the three sections
octave --no-gui --eval "addpath(pwd); rg_exp_fk('p50')"            # also 'p05' and 'p95'; 8 to 18 min each
octave --no-gui --eval "addpath(pwd); rg_collect"
xvfb-run -a octave --no-gui --eval "addpath(pwd); rg_figs(1:10)"   # the figures of the synthetic test
python3 build_relic_doc.py OUT.docx
```

A PDF for reading is made from a second build, in which long inline formulas are cut at their relation signs because
the converter turns formulas into pictures:

```
python3 build_relic_doc.py OUT_reading.docx --reading
python3 ../word_tools/omml_render.py OUT_reading.docx OUT_render.docx --pdf DIR --display-pt 12
```

## The synthetic test

A vertical section of 5 km by 80 m (1000 cells) with a slow zone, a well field that pumps from 1965 and a sample in
mid-2001. The truth is a relic of 30% seawater left in the slow zone 300 years before 1965, at an inflow of
0.86 m²/d.

- Structure (Lemma 1): no positive off-diagonal entry, row and column sums equal to the boundary flows to 3 × 10⁻¹³.
- Labels: the sample of 0.0540 of seawater (1074 mg/L) is 0.0238 relic and 0.0303 modern; the labels add up to the
  chloride to 4 × 10⁻¹⁴. Two other histories, seawater only and relic only, give the same chloride.
- Markers: the identity of Theorem 1 reproduces the marched deviation to round-off. The conservative marker is blind
  in all three histories; the retarded marker deviates by −0.914, +0.293 and +1.835 of the chloride. In the truth
  the excess is the sum of +0.980 from the flushing before 1965 and −0.687 from the pumping period: a sample whose
  chloride is 56% modern seawater has an excess.
- Survival: the slowest mode has an e-folding time of 92 y. A relic that supplies the relic part of the truth is at
  most 620 y old (475 y in the slow zone); its true age is 300 y.
- Forgetting: the sharp interval of the ratio of the later to the earlier sample shrinks from [0.065, 9 × 10⁴] at age
  zero to [0.46, 0.95] at 300 y and [0.493, 0.515] at 1000 y; 2000 random relics never leave it.
- Identified set: with the inflow unknown (14 inflows), the relic share is at most about 0.97 for a relic at least
  300 y old (between 0.91 and 0.98, the shares of the last inflow that admits the age and of the next one), about
  0.65 (0.49 to 0.66) for 500 y and below 0.18 for 1000 y. The lower end is zero throughout.
- Relic strength: the frozen-flow weights give the relic part within −0.4% to +9.4% for relics of 2% to 100% of
  seawater. The difference of a run with the relic and a run without it underestimates the relic part by 20% to 29%
  at every strength: its ratio to the relic part settles near 0.72 as the relic weakens, and not at one.
- Layer of low permeability: the release stays below the half-space flux; the cap of the water that leaves the
  gravel follows the plug-flow closed form within 0.5% to 4.5% from 100 y on and exceeds its half-space form by up
  to 8%, because dispersion smooths the plug-flow peak; the mass-balance bound holds in every year.
- Non-linear exchange (Theorem 3): the secant identity reproduces the marched sodium deviation to a relative
  2 × 10⁻¹³ along four histories; every adjoint weight is positive. The constant retardation factor overstates the
  deviation by factors of 2.6 and 9.2 and gives the wrong sign for the truth, where +0.192 from the ageing steps and
  −0.207 from the pumping steps sum to −0.016. On monotone histories the sign holds in every cell, with the frozen
  and with the coupled flow. For a soft sodium-rich fresh water the condition of Proposition S3 fails and sodium is
  in excess in 178 of the 1000 cells although chloride rises everywhere.
- Flows that change (Theorem S2): for five inflows between 0.8 and 1.5 m²/d the envelopes have the yearly factors
  0.996662 and 0.997200 (e-folding times of 299 and 357 y, about three times that of the slowest flow); the joint
  spectral radius lies between 0.991421 and 0.996662. The family bounds the age of the relic of the truth by a
  longer time than any single flow does. For a shore that moved at 2.5 m/y the bound of Corollary S3 is 0.049, and
  relics emplaced behind the moving shore reached at most 67% of their bound.
- Certificate (Theorem 4): the inequality held on 178 sets around the wells, where no certificate can be issued
  because the wedge passes the border; in the clay layer it certifies 0.950 of the 0.993 of seawater at the centre
  100 y after the emplacement.
- Rise between two sections (Corollary 3): the relic gained between two sections 1000 m apart reaches at most 95%
  of the bound when the relic lies in the layer only and 99% when the whole section was filled with it. The flow
  limit with the stored term is never below the true flow (smallest ratio 2.2). The release term alone falls to
  0.09 of the true flow in the second run and stays below it for 58 years: a stretch that drains its own salt
  shows a rise between two sections without any release. The residual isotope signature agrees with the
  one-dimensional solution to 5 × 10⁻⁴ per mil from two time constants on, and with the published profile of the
  Tournemire argillite for ratios of the diffusion coefficients between 1.0016 and 1.0022.
- Salt held against the flow (Proposition 3): landward of the circulation of the wedge (720 cells) the return
  ratios lie between 0.030 and 0.161, with the median 1/(1 + Δx/d_L) = 0.0909 for columns of 100 m and a
  dispersion length of 10 m. The two forms of the return fraction agree to 5 × 10⁻¹⁵, and it falls from 0.091
  beside the cut to 10⁻³⁸ at the inland boundary. The product of the running maxima satisfies the comparison
  inequality in every row; in the layered part the return fraction equals the closed form to within 0.7%. Along
  1000 years of a draining relic no label exceeded its bound, the ledger of the cuts closed to 2 × 10⁻¹³, and the
  seaward transfer of the modern label fell from slice to slice by the factor of the proposition, while that of
  the relic exceeded it up to eleven times. Theorem 4 certifies nothing for the wells, because the border carried
  up to 0.30 of seawater; with the return fraction, 0.055 of the 0.070 that the wells hold after 50 years is
  certified as salt that was landward of the cut (true part 0.070). For a family of five flows the bound held in
  20 random sequences of 500 yearly steps.
- Decisions (Theorem S3): in 2000 random cases the polytope was never empty and contained the true shares; the
  closed form of the precision agreed with the linear programme to 5 × 10⁻¹⁶; the greedy rule found a smallest
  deciding panel in 276 of 282 tables.

## Field site

The article applies the theory to the Fushë-Kuqe aquifer (Albania): section A–A′ with three members of the
posterior of the chloride study, the thin gravel layer of a profile of 1999, and wells read from maps. The code of
the first runs on the three sections is here (`rg_fk_export.py`, `lib/rg_fk_section.m`, `rg_exp_fk.m`). The scripts
of the later runs (families of flows and the moving shore, pumping with exchange, the thin layer, the evaluation of
the sections and of the ensemble at mapped wells), the results (`res_fk/`), the field figures and the text of the field sections
(`text_relic_field.py`: Sections 5 to 7 and the sentences on the site in the front matter) are in the repository
[dulianzeqiraj/relic-go](https://github.com/dulianzeqiraj/relic-go), which holds the complete code, the data and
the results of both RELIC-GO papers, with a script that runs every computation in order. The owners of the
workbook `data/Fushe_Kuqe_All_Data.xlsx` (the Albanian Geological Survey and A. Beqiraj) gave permission to
redistribute it with these papers. Without the field part, `build_relic_doc.py` here writes the theory and the
synthetic test (Sections 1 to 4 of the article and their part of the supplement), and `rg_figs.m` the ten figures
of the synthetic test.

## Limits

- The statements hold for the discrete model with the properties (A1) to (A4) of the article, which upwind
  two-point schemes have. They say nothing about the discretisation error.
- Theorems 2 and S1 and Proposition S1 hold for a flow that does not depend on the relic. They give the leading term
  for weak relics (Proposition S2); a dense relic in the mobile part changes the flow, and the coupled model has to
  be run.
- Theorem S2 covers flows that change within a family of step matrices in a fixed geometry; a changing sea level
  or a moving shore alters the geometry and enters only through Corollary S3. The corollary counts salt that the
  sea emplaced where it stood, not the wedge that reached inland of a past shore. The envelopes are conservative,
  and the bound depends on the range that is granted to the family.
- Theorem 3 covers one exchanging pair with the transport of chloride and a water whose composition follows the
  mixing; the sign rule needs the two hypotheses (E1) and (E2), and (E2) fails for a soft sodium-rich fresh water.
- Theorem 4 needs the record of chloride on a closed border of the set; Theorem S3 takes the signature intervals of
  the origins as given.
- Proposition 3 needs the flow on the set for every step of the record. Its closed forms hold for slices that are
  linked to their neighbours only, and the layered form for upwind advection. On a grid the return fraction is
  larger than in the continuum, because the columns add numerical dispersion: bounds computed on a grid are on the
  safe side.
- The closed form of the age bound in Theorem 2(d) holds when the relic can be at least one step old; the caps are
  computed directly, because the asymptote is approached late.
- The plug-flow form of Proposition 2(c) is a statement about a model and not a bound for a dispersive layer; the
  mass-balance form holds for any mixing.
- Proposition S2 assumes that the operators of the realised history depend Lipschitz continuously on the strength of
  the relic. This is not proved; the two orders are tested numerically.
- Corollary 2, the sign rule for a retarded cation, is the linear case of Theorem 3. Mechanical dispersion is
  taken as non-fractionating for the chlorine isotopes.
- The novelty statement rests on a search of indexed abstracts.

## Verification of the references

Every reference with a DOI was checked on Crossref (`res/refs_relic.json`). Journal articles could not be read in
full while the article was written. The statements that rest on abstracts, records or search summaries are to be
checked against the full texts before submission: the sentences of Kumanova et al. (2014) on the age and the origin
of the brackish water; the ratios of the diffusion coefficients of the chlorine isotopes of Desaulniers et al.
(1986), Eggenkamp et al. (1994), Groen et al. (2000) and Eggenkamp and Coleman (2009); the reproducibility of the
chlorine-isotope measurement of Godon et al. (2004); the profile of Le Gal La Salle et al. (2013); the diffusion
coefficients of Barone et al. (1990) and Kuang et al. (2015); the dates and rates of the shoreline history of Uncu
(2011), Mathers et al. (1999) and Balla (2015); the radiocarbon ages of Jacks et al. (2013); and the readings of
Eftimi et al. (2023) and Raço et al. (2022).
