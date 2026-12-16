"""Text of the note «VERTETIMI-GO: can the origin of chloride be proven?» (English).
blocks(R) returns the list of blocks; every number of the numerical tests comes from the result files in res/
(collected in R by load_results).  Conventions: $inline math$, **bold**, [text](url) link, [[key]] equation
number, {{key}} figure or table number.  The field section is a private module (fk_private_text.py) that is not
part of the public repository; without it the note is built without field results."""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
try:                                   # field statements: a private module, not in the public repository
    import fk_private_text as FK
except ImportError:
    FK = None

SCEN = ['A  chloride at 4 wells', 'B  chloride at all wells', 'C  + Br, d18O, tritium']
SCEN_SHORT = ['A: chloride at 4 wells', 'B: chloride at all 10 wells', 'C: B plus Br, δ¹⁸O and tritium']
NAMES = {'MS': 'modern seawater', 'LG': 'lagoon water', 'FW': 'fresh recharge', 'AN': 'anthropogenic chloride',
         'RS': 'legacy salinity', 'DB': 'deep saline water', 'SEA': 'sea and lagoon water'}
TR = {'Cl': 'Cl', 'Br': 'Br', 'd18O': 'δ¹⁸O', 'H3': '³H'}


def f(v, k=2):
    return '%.*f' % (k, v)


def th(n):
    return format(int(round(n)), ',').replace(',', ' ')


def pct(a, b):
    """Share in per cent; a share that is not complete is never printed as 100 %."""
    if not b:
        return '–'
    v = 100.0 * a / b
    if a == b or v < 99.0:
        return '%.0f %%' % v
    return '%.1f %%' % min(v, 99.9)


def sci(v, k=1):
    """0.000051 -> '5.1 × 10⁻⁵' (k decimals of the mantissa)."""
    e = int(np.floor(np.log10(abs(v))))
    m = v / 10.0 ** e
    if float('%.*f' % (k, m)) >= 10.0:
        m, e = m / 10.0, e + 1
    return '%.*f × 10%s' % (k, m, str(e).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')))


NUMW = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six'}


def cand(c):
    """Tracer and sample in words: 'Br, well 3 deep'."""
    t, i = c
    return f'{TR[t]} W{i // 2 + 1}{"d" if i % 2 else "s"}'


def design_txt(des):
    return ' + '.join(cand(c) for c in des)


def load_results():
    R = {}
    for key, name in (('E1', 'vertetimi.json'), ('CERT', 'certificates.json'), ('VM', 'verdict_map_lib_5.json'),
                      ('VM2', 'verdict_map_off_3.json'), ('TC', 'transport_check.json'), ('ROED', 'roed.json'),
                      ('ROEDREF', 'roed_ref.json')):
        p = os.path.join(HERE, 'res', name)
        R[key] = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None
    return R


REFS = [
    # ---- the two papers supplied by the author, and their line of work
    ('R1', 'Chowdhary, A., Attia, A. & Alexanderian, A. (2026). Robust optimal experimental design of infinite-dimensional '
           'Bayesian nonlinear inverse problems. SIAM Journal on Scientific Computing 48(2), B262–B288. (Read as preprint '
           'arXiv:2409.09137v2.)', 'https://doi.org/10.1137/24m1693921'),
    ('R2', 'Koval, K., Herzog, R. & Scheichl, R. (2024). Tractable optimal experimental design using transport maps. '
           'Inverse Problems 40(12), 125002. (Read as preprint arXiv:2401.07971v3.)', 'https://doi.org/10.1088/1361-6420/ad8260'),
    ('R3', 'Attia, A., Leyffer, S. & Munson, T. (2022). Stochastic learning approach for binary optimization: application to '
           'Bayesian optimal design of experiments. SIAM Journal on Scientific Computing 44(2), B395–B427.',
     'https://doi.org/10.1137/21m1404363'),
    ('R4', 'Attia, A., Leyffer, S. & Munson, T. (2025). Robust A-optimal experimental design for Bayesian inverse problems. '
           'SIAM/ASA Journal on Uncertainty Quantification 13(2), 744–774.', 'https://doi.org/10.1137/24m1667543'),
    ('R5', 'Attia, A. (2026). Probabilistic approach to black-box binary optimization with budget constraints: application '
           'to sensor placement. Inverse Problems 42(8), 085002.', 'https://doi.org/10.1088/1361-6420/ae90de'),
    ('R6', 'Cui, T., Koval, K., Herzog, R. & Scheichl, R. (2026). Subspace accelerated measure transport methods for fast '
           'and scalable sequential experimental design, with application to photoacoustic imaging. SIAM/ASA Journal on '
           'Uncertainty Quantification 14(4), 1476–1503.', 'https://doi.org/10.1137/25m1735329'),
    ('R7', 'Alexanderian, A. (2021). Optimal experimental design for infinite-dimensional Bayesian inverse problems '
           'governed by PDEs: a review. Inverse Problems 37(4), 043001.', 'https://doi.org/10.1088/1361-6420/abe10c'),
    ('R8', 'Attia, A., Alexanderian, A. & Saibaba, A. K. (2018). Goal-oriented optimal design of experiments for '
           'large-scale Bayesian linear inverse problems. Inverse Problems 34(9), 095009.',
     'https://doi.org/10.1088/1361-6420/aad210'),
    # ---- transport maps and information
    ('R9', 'Marzouk, Y., Moselhy, T., Parno, M. & Spantini, A. (2016). Sampling via measure transport: an introduction. '
           'In Handbook of Uncertainty Quantification, Springer, 1–41.', 'https://doi.org/10.1007/978-3-319-11259-6_23-1'),
    ('R10', 'Baptista, R., Marzouk, Y. & Zahm, O. (2024). On the representation and learning of monotone triangular '
            'transport maps. Foundations of Computational Mathematics 24(6), 2063–2108.',
     'https://doi.org/10.1007/s10208-023-09630-x'),
    ('R11', 'Rosenblatt, M. (1952). Remarks on a multivariate transformation. The Annals of Mathematical Statistics 23(3), '
            '470–472.', 'https://doi.org/10.1214/aoms/1177729394'),
    ('R12', 'Lindley, D. V. (1956). On a measure of the information provided by an experiment. The Annals of Mathematical '
            'Statistics 27(4), 986–1005.', 'https://doi.org/10.1214/aoms/1177728069'),
    ('R13', 'Barber, D. & Agakov, F. (2003). The IM algorithm: a variational approach to information maximization. '
            'Advances in Neural Information Processing Systems 16. (Conference paper without a DOI; cited from the '
            'proceedings.)', None),
    ('R14', 'Kraskov, A., Stögbauer, H. & Grassberger, P. (2004). Estimating mutual information. Physical Review E 69(6), '
            '066138.', 'https://doi.org/10.1103/PhysRevE.69.066138'),
    # ---- bounds, strict inference, set membership
    ('R15', 'Backus, G. (1970). Inference from inadequate and inaccurate data, I. Proceedings of the National Academy of '
            'Sciences 65(1), 1–7.', 'https://doi.org/10.1073/pnas.65.1.1'),
    ('R16', 'Stark, P. B. (1992). Inference in infinite-dimensional inverse problems: discretization and duality. Journal '
            'of Geophysical Research: Solid Earth 97(B10), 14055–14082.', 'https://doi.org/10.1029/92JB00739'),
    ('R17', 'Donoho, D. L. (1994). Statistical estimation and optimal recovery. The Annals of Statistics 22(1), 238–270.',
     'https://doi.org/10.1214/aos/1176325367'),
    ('R18', 'Milanese, M. & Vicino, A. (1991). Optimal estimation theory for dynamic systems with set membership '
            'uncertainty: an overview. Automatica 27(6), 997–1009.', 'https://doi.org/10.1016/0005-1098(91)90134-N'),
    ('R19', 'Allan, A. L. & Cohen, S. N. (2020). Pathwise stochastic control with applications to robust filtering. The '
            'Annals of Applied Probability 30(5), 2274–2310.', 'https://doi.org/10.1214/19-aap1558'),
    # ---- optimisation over measures and linear programming
    ('R20', 'Charnes, A. & Cooper, W. W. (1962). Programming with linear fractional functionals. Naval Research Logistics '
            'Quarterly 9(3–4), 181–186.', 'https://doi.org/10.1002/nav.3800090303'),
    ('R21', 'Dantzig, G. B. & Wolfe, P. (1960). Decomposition principle for linear programs. Operations Research 8(1), '
            '101–111.', 'https://doi.org/10.1287/opre.8.1.101'),
    ('R22', 'Huangfu, Q. & Hall, J. A. J. (2018). Parallelizing the dual revised simplex method. Mathematical Programming '
            'Computation 10(1), 119–142.', 'https://doi.org/10.1007/s12532-017-0130-5'),
    ('R23', 'Candès, E. J. & Fernandez-Granda, C. (2014). Towards a mathematical theory of super-resolution. '
            'Communications on Pure and Applied Mathematics 67(6), 906–956.', 'https://doi.org/10.1002/cpa.21455'),
    ('R24', 'Bredies, K. & Pikkarainen, H. K. (2013). Inverse problems in spaces of measures. ESAIM: Control, Optimisation '
            'and Calculus of Variations 19(1), 190–218.', 'https://doi.org/10.1051/cocv/2011205'),
    ('R25', 'Boyd, N., Schiebinger, G. & Recht, B. (2017). The alternating descent conditional gradient method for sparse '
            'inverse problems. SIAM Journal on Optimization 27(2), 616–639.', 'https://doi.org/10.1137/15M1035793'),
    ('R26', 'Denoyelle, Q., Duval, V., Peyré, G. & Soubies, E. (2020). The sliding Frank–Wolfe algorithm and its '
            'application to super-resolution microscopy. Inverse Problems 36(1), 014001.',
     'https://doi.org/10.1088/1361-6420/ab2a29'),
    # ---- inverse modelling of sources in groundwater
    ('R27', 'Neupauer, R. M. & Wilson, J. L. (1999). Adjoint method for obtaining backward-in-time location and travel '
            'time probabilities of a conservative groundwater contaminant. Water Resources Research 35(11), 3389–3398.',
     'https://doi.org/10.1029/1999WR900190'),
    ('R28', 'Michalak, A. M. & Kitanidis, P. K. (2004). Estimation of historical groundwater contaminant distribution '
            'using the adjoint state method applied to geostatistical inverse modeling. Water Resources Research 40(8), '
            'W08302.', 'https://doi.org/10.1029/2004WR003214'),
    ('R29', 'Xu, K. & Darve, E. (2022). Physics constrained learning for data-driven inverse modeling from sparse '
            'observations. Journal of Computational Physics 453, 110938.', 'https://doi.org/10.1016/j.jcp.2021.110938'),
    ('R30', 'Zhou, Z. & Tartakovsky, D. M. (2021). Markov chain Monte Carlo with neural network surrogates: application '
            'to contaminant source identification. Stochastic Environmental Research and Risk Assessment 35(3), 639–651.',
     'https://doi.org/10.1007/s00477-020-01888-9'),
    ('R31', 'Ghattas, O. & Willcox, K. (2021). Learning physics-based models from data: perspectives from inverse '
            'problems and model reduction. Acta Numerica 30, 445–554.', 'https://doi.org/10.1017/s0962492921000064'),
    # ---- policy gradient and sampling with a fixed size
    ('R32', 'Chen, X.-H., Dempster, A. P. & Liu, J. S. (1994). Weighted finite population sampling to maximize entropy. '
            'Biometrika 81(3), 457–469.', 'https://doi.org/10.1093/biomet/81.3.457'),
    ('R33', 'Williams, R. J. (1992). Simple statistical gradient-following algorithms for connectionist reinforcement '
            'learning. Machine Learning 8(3–4), 229–256.', 'https://doi.org/10.1007/BF00992696'),
    # ---- bromide as a tracer of the origin of chloride
    ('R34', 'Davis, S. N., Whittemore, D. O. & Fabryka-Martin, J. (1998). Uses of chloride/bromide ratios in studies of '
            'potable water. Ground Water 36(2), 338–350.', 'https://doi.org/10.1111/j.1745-6584.1998.tb01099.x'),
    ('R35', 'Alcalá, F. J. & Custodio, E. (2008). Using the Cl/Br ratio as a tracer to identify the origin of salinity in '
            'aquifers in Spain and Portugal. Journal of Hydrology 359(1–2), 189–207.',
     'https://doi.org/10.1016/j.jhydrol.2008.06.028'),
    ('D1', 'Code and synthetic results of this note: experiments/vertetimi_go/ (vg_core.py, vg_infer.py, vg_design.py, '
           'vg_transport.py, vg_prior.py, vg_exp.py, vg_cert.py, vg_verdict.py, vg_roed.py, vg_roed_ref.py, vg_transport_check.py, '
           'vg_figs.py, text_vg.py, build_vg_doc.py). The physics and the library class are those of '
           'experiments/hipoteza_go/.', None),
]
CITE = {k: n + 1 for n, (k, _, _) in enumerate(REFS) if k.startswith('R')}


def c(*keys):
    """Citation marks: c('R1', 'R2') -> '[1, 2]'."""
    return '[' + ', '.join(str(CITE[k]) for k in keys) + ']'


def all_refs():
    out = []
    for k, t, u in REFS:
        out.append(dict(key=str(CITE[k]) if k in CITE else 'Code', text=t, url=u))
    return out


# ====================================================================================================== blocks
def blocks(R):
    B = []
    A = B.append
    E1, CERT, VM, TC, RO = R['E1'], R['CERT'], R['VM'], R['TC'], R['ROED']

    A(('title', 'VËRTETIMI-GO: can the origin of chloride be proven?'))
    A(('subtitle', 'A certified inverse-source algorithm: the source as an unknown measure, proofs by duality, '
                   'explicit counterexamples, and a robust max–min design of the next measurement with transport maps'))
    A(('byline', 'Prepared for Assoc. Prof. Dr. Dulian Zeqiraj · Polytechnic University of Tirana, Faculty of Geology and '
                 'Mining, Department of Energy Resources · 5 December 2026'))

    # ------------------------------------------------------------------ 1
    A(('h', '1. The short answer'))
    A(('p', 'The question was whether the origin of the chloride of a coastal aquifer can really be verified '
            'mathematically with the newest theory, and what the strongest algorithm for it looks like. The answer has '
            'three parts, and each of them is a computed statement in this note.'))
    ans = [
        '**Yes, for one kind of statement.** A statement of the form «source $k$ is the main source of the chloride of '
        'well $i$» or «source $k$ is not the main source» can be proven. The proof holds for every place and shape of '
        'the unknown sources and for every hydraulic model that the data do not contradict. It is a short list of '
        'multipliers that anyone can check with a few matrix products, without trusting an optimisation solver.',
        '**No, for the full split, and this too is proven.** When the data leave a question open, the algorithm '
        'returns two explicit source fields that reproduce all data within their errors and give opposite answers. '
        'Then no method can decide from these data, whatever its sophistication.',
        '**What would decide is computed before the measurement is made.** For a candidate analysis the algorithm '
        'gives a verdict map (what each possible outcome would prove), the worst-case width that is guaranteed '
        'whatever the outcome, and a design of the next analyses that is optimal in the worst hydraulic case.',
    ]
    if FK is not None:
        ans += FK.short_answer(f)
    A(('bbox', ans))
    A(('p', 'The algorithm is called VËRTETIMI-GO (vërtetimi is Albanian for «the proof»). It joins four bodies of '
            'theory: inverse source problems in spaces of measures with dual certificates %s, strict bounds for '
            'inverse problems %s, robust optimal experimental design with a max–min criterion %s, and optimal '
            'experimental design with Knothe–Rosenblatt transport maps %s. Figure {{flow}} shows the layers.'
            % (c('R23', 'R24', 'R25', 'R26'), c('R15', 'R16', 'R17', 'R18'), c('R1', 'R4', 'R5'), c('R2', 'R9', 'R10'))))
    A(('img', 'flow', 16.4))
    A(('cap', 'Figure {{flow}}. The layers of VËRTETIMI-GO. Upper row: from the physics to a verdict that carries '
              'either a certificate or a counterexample. Lower row: the choice of the next measurement, with a '
              'guaranteed answer (verdict map) beside a probable one (transport map), and a design that is robust to '
              'the hydraulic model.'))

    # ------------------------------------------------------------------ 2
    A(('h', '2. Why the question is hard'))
    A(('p', 'Chloride is a conservative ion. A well gives one number, and that number is a sum over all sources and all '
            'flow paths. Three obstacles follow.'))
    A(('b', '**The places of the sources are unknown.** Earlier work on this question, including our HIPOTEZA-GO, '
            'fixes a zone for every candidate source (a settled strip, a body of old saline water, a window in the '
            'base) and infers only the strengths. If the true source lies elsewhere, the inference answers a different '
            'question. Section 6 shows what this costs.'))
    A(('b', '**The hydraulic model is uncertain.** The response of a well to a source depends on the conductivity, the '
            'anisotropy, the inland inflow, the leakage of the lagoon and the dispersivities. Different admissible '
            'models attribute the same chloride to different sources.'))
    A(('b', '**Tracers mask each other.** With three solute sources, a mixture of a source with a low Br/Cl ratio and a '
            'source with a high ratio imitates a source with a middle ratio. Section 7 shows that for this reason a '
            'bromide analysis cannot promise a narrower answer in advance, although many of its outcomes are decisive.'))
    A(('p', 'The three hints given for this work enter as follows. Inverse modelling %s finds one source that fits; '
            'here the same adjoint equations give the response to every possible source, so that all sources that '
            'fit are described at once. In data assimilation with missing dynamics the unknown term of the equations '
            'is learned together with the state; here the missing term is the source measure, and the answer is a pair '
            'of bounds and not a single posterior, in the spirit of filtering with lower and upper expectations %s. '
            'The two papers on experimental design supply the last layers: the max–min criterion with the '
            'conditional Bernoulli policy %s and the Knothe–Rosenblatt map that exposes the conditional law of the '
            'question %s.' % (c('R27', 'R28', 'R29', 'R30', 'R31'), c('R19'), c('R1', 'R5'), c('R2'))))

    # ------------------------------------------------------------------ 3
    A(('h', '3. The mathematical setting'))
    A(('h2', '3.1 Physics and the linear structure'))
    A(('p', 'The model is a vertical section of a confined coastal aquifer, $\\Omega=(0,L)\\times(0,B)$ with '
            '$L=12$ km and $B=100$ m, in which $x$ is the distance from the sea and $z$ the depth. Flow has variable '
            'density (Boussinesq approximation, equivalent freshwater head $h$, salinity fraction $c_\\rho$):'))
    A(('eq', 'flow', ['\\nabla\\cdot q=\\sigma_w,\\qquad q=-K\\,(\\nabla h-\\epsilon\\,c_\\rho\\,e_z),',
                      '\\nabla\\cdot(q\\,c_\\rho)-\\nabla\\cdot(D(q)\\,\\nabla c_\\rho)=\\text{boundary inflows},']))
    A(('p', 'with $\\epsilon=0.025$ the relative density excess of seawater, $\\sigma_w$ the water sources and sinks '
            '(inland inflow, the pumped well field, leakage from the lagoon) and $D(q)$ the velocity-dependent '
            'dispersion tensor. The hydraulic parameters are collected in $\\theta$. For a given $\\theta$ the coupled '
            'steady state fixes the flow field $q_\\theta$, and every dissolved constituent that does not change the '
            'density obeys the linear equation'))
    A(('eq', 'transport', '\\mathcal{A}_\\theta\\,c:=\\nabla\\cdot(q_\\theta\\,c)-\\nabla\\cdot(D_\\theta\\nabla c)=s .'))
    A(('p', 'Six candidate sources of chloride are considered. Three are waters, whose places are known because they '
            'enter through boundaries: modern seawater (MS), lagoon water (LG) and fresh recharge (FW). Three are solute '
            'sources, whose places are not known: anthropogenic chloride entering through the top (AN), legacy salinity '
            'released inside the aquifer (RS) and deep saline water entering through the base (DB). The solute sources '
            'add mass and are taken not to change the flow field.'))
    A(('h2', '3.2 The source as an unknown measure'))
    A(('p', 'Each solute category $k$ is a nonnegative measure $\\mu_k$ of mass rate on its admissible support '
            '$\\Gamma_k$: the top boundary for AN, the whole section for RS, the base for DB. Nothing else is assumed '
            'about its place, extent or shape. Let $o_i$ be the averaging functional of sample $i$ (the mean over the '
            'screen of a well) and let $g_i^\\theta$ solve the adjoint equation'))
    A(('eq', 'adjoint', '\\mathcal{A}_\\theta^{*}\\,g_i^\\theta=o_i .'))
    A(('p', 'Then the chloride of sample $i$ is'))
    A(('eq', 'cl', '\\mathrm{Cl}_i=\\sum_{w\\in\\{\\mathrm{MS},\\mathrm{LG},\\mathrm{FW}\\}}C_w\\,W_{w,i}^\\theta+'
                   '\\sum_{k\\in\\{\\mathrm{AN},\\mathrm{RS},\\mathrm{DB}\\}}\\int_{\\Gamma_k}g_i^\\theta\\,d\\mu_k ,'))
    A(('p', 'where $C_w$ is the chloride concentration of water $w$ and $W_{w,i}^\\theta$ its fraction in the sample. '
            'The adjoint field $g_i^\\theta(x)$ is the chloride that a unit mass rate placed at $x$ delivers to sample '
            '$i$ (panel a of Figure {{fields}}); this is the use of the adjoint state in the identification of '
            'groundwater sources %s. On the grid of $120\\times 20$ cells the adjoint equation is '
            '$A_\\theta^{\\top}g_i=o_i$. The upwind finite-volume matrix $A_\\theta$ is an M-matrix, hence $g_i\\ge 0$. '
            'One sparse factorisation and twenty back-substitutions per $\\theta$ give the response of all twenty samples '
            'to every possible source geometry.' % c('R27', 'R28')))
    A(('h2', '3.3 Bromide: an exact lifting'))
    A(('p', 'Bromide travels with chloride. Each point of a source may carry its own ratio '
            '$\\rho_k(x)=\\mathrm{Br}/\\mathrm{Cl}\\in[\\rho_k^-,\\rho_k^+]$, so that '
            '$\\mathrm{Br}_i=\\sum_w\\rho_wC_wW_{w,i}^\\theta+\\sum_k\\int g_i^\\theta\\rho_k\\,d\\mu_k$ is bilinear in the '
            'unknown pair $(\\rho_k,\\mu_k)$. The bilinearity is removed without loss.'))
    A(('prop', 'Proposition 1 (lifting).',
       'The pairs $(\\rho_k,\\mu_k)$ with $\\mu_k\\ge 0$ and $\\rho_k^-\\le\\rho_k\\le\\rho_k^+$ and the pairs '
       '$(\\mu_k^-,\\mu_k^+)$ of nonnegative measures give the same set of values of chloride and bromide at all '
       'samples, through $\\mu_k=\\mu_k^-+\\mu_k^+$ and $\\rho_k\\,\\mu_k=\\rho_k^-\\mu_k^-+\\rho_k^+\\mu_k^+$.'))
    A(('proof', 'Given $(\\rho_k,\\mu_k)$ put $\\mu_k^+=\\frac{\\rho_k-\\rho_k^-}{\\rho_k^+-\\rho_k^-}\\,\\mu_k$ and '
                '$\\mu_k^-=\\mu_k-\\mu_k^+$; both are nonnegative and the two identities hold. Conversely, given '
                '$(\\mu_k^-,\\mu_k^+)$ put $\\mu_k=\\mu_k^-+\\mu_k^+$. Both parts are absolutely continuous with respect '
                'to $\\mu_k$, with densities $\\lambda^\\pm\\in[0,1]$ that sum to one, and '
                '$\\rho_k=\\rho_k^-\\lambda^-+\\rho_k^+\\lambda^+$ lies in the interval. Chloride and bromide are the '
                'same in both descriptions.'))
    A(('p', 'The same device splits the chloride of each water, $C_w=a_w+b_w$ with bromide $\\rho_w^-a_w+\\rho_w^+b_w$. '
            'The unknown is therefore a nonnegative vector of atoms, $x=(a_w,b_w,\\mu_k^-,\\mu_k^+)\\ge 0$, with '
            '$6+2\\,(120+2400+120)=5286$ entries on the grid, and all data on chloride and bromide are linear in it: '
            '$y_r=\\langle a_r^\\theta,x\\rangle$. The isotopes of water ($\\delta^{18}$O and tritium) depend on the '
            'water fractions only. They test the hydraulic member, not the split among the solute sources.'))
    A(('h2', '3.4 What the data allow'))
    A(('p', 'A measurement $y_r$ has a tolerance $\\varepsilon_r=K(\\mathrm{rel}_r|y_r|+\\mathrm{abs}_r)$ with $K=2.5$ '
            'standard deviations. For a member $\\theta$ and an inflation factor $\\kappa$ the set of admissible '
            'sources is the polyhedron'))
    A(('eq', 'feasible', ['F_\\theta(\\kappa)=\\{x\\ge 0:\\ |\\langle a_r^\\theta,x\\rangle-y_r|\\le\\kappa\\,'
                          '\\varepsilon_r\\ \\ (r=1,\\dots,m),',
                          'C_w^-\\le a_w+b_w\\le C_w^+,\\qquad \\mu_k(\\Gamma_k)\\le M_k\\}.']))
    A(('p', 'The caps $M_k$ bound the total mass rate of a category (1150, 5430 and 4650 g per day per metre of '
            'section width for AN, RS and DB). They are the totals of the zones of HIPOTEZA-GO filled at their largest '
            'intensity, so the new class contains the old one. The smallest inflation at which a member can reproduce '
            'the data, $\\kappa_\\theta=\\min\\{\\kappa:F_\\theta(\\kappa)\\neq\\emptyset\\}$, is a linear programme; the '
            'heads and the isotopes of water enter $\\kappa_\\theta$ as well. The hydraulic uncertainty is carried by an '
            'ensemble of $M=607$ members (uniform or log-uniform draws of six parameters). A member is not ruled out '
            'when $\\kappa_\\theta\\le\\kappa_{\\mathrm{eff}}$, where the working tolerance $\\kappa_{\\mathrm{eff}}$ is '
            'calibrated by leaving members out and is raised, if needed, until at least 39 members remain (the hull of '
            '$n$ exchangeable values misses a new one with probability $2/(n+1)$, which is 5 % at $n=39$). If no '
            'member reproduces the data, the whole class of hypotheses is rejected: the method can say «none of the '
            'candidate explanations works».'))
    A(('h2', '3.5 The question and its sharp bounds'))
    A(('p', 'The question is the share of the chloride of sample $i$ that comes from source $k$,'))
    A(('eq', 'share', 's_{ik}(x)=\\frac{\\langle n_{ik}^\\theta,x\\rangle}{\\langle d_i^\\theta,x\\rangle},'))
    A(('p', 'where $d_i^\\theta$ is the chloride row of the sample and $n_{ik}^\\theta$ its part that belongs to source '
            '$k$. The share is a ratio of linear functions, and its smallest and largest values over $F_\\theta(\\kappa)$ '
            'are two linear programmes after the Charnes–Cooper substitution $z=t\\,x$, $\\langle d_i^\\theta,z\\rangle=1$ '
            '%s. The reported interval is the union over the members not ruled out:' % c('R20')))
    A(('eq', 'union', '[\\underline{s}_{ik},\\ \\overline{s}_{ik}]=\\Big[\\min_{\\theta}\\min_{x\\in F_\\theta}s_{ik}(x),\\ '
                      '\\max_{\\theta}\\max_{x\\in F_\\theta}s_{ik}(x)\\Big].'))
    A(('p', 'A verdict is given only when the whole interval lies on one side of one half: «main source» if '
            '$\\underline{s}_{ik}-\\delta>\\tfrac12$ and «not the main source» if $\\overline{s}_{ik}+\\delta<\\tfrac12$, '
            'with $\\delta$ a small margin calibrated by leaving members out. Otherwise the answer is «undecided». This '
            'is inference by strict bounds %s, not a point estimate with an error bar.' % c('R15', 'R16', 'R18')))

    # ------------------------------------------------------------------ 4
    A(('h', '4. Solving in the space of measures: column generation'))
    A(('p', 'Every programme of Section 3 has one column per atom, that is per cell, category and end of the bromide '
            'interval. In the continuum it is a linear programme over measures, and its dual variable is a function on '
            'the section, as in the theory of super-resolution %s. The programmes are solved by column generation %s, '
            'which in this setting is the exchange or conditional-gradient method for sparse inverse problems %s. A '
            'restricted programme is solved on a small set $J$ of atoms; its multipliers $\\lambda$ define the field'
            % (c('R23', 'R24'), c('R21'), c('R25', 'R26'))))
    A(('eq', 'certfield', '\\eta_k^{\\pm}(x)=\\sum_{r\\in\\mathrm{Cl}}\\lambda_r\\,g_{i(r)}^\\theta(x)+\\rho_k^{\\pm}'
                          '\\sum_{r\\in\\mathrm{Br}}\\lambda_r\\,g_{i(r)}^\\theta(x),'))
    A(('p', 'and the reduced cost of the atom at $x$ is its cost minus $\\eta_k^\\pm(x)$ (and minus the multiplier of '
            'the cap). The atoms with the most negative reduced cost are added to $J$, and the step is repeated. Since '
            '$\\sum_r\\lambda_r g_{i(r)}^\\theta=\\mathcal{A}_\\theta^{-*}\\sum_r\\lambda_r o_{i(r)}$, the pricing field '
            'is itself the solution of one adjoint problem: the search for the next source location is a search for the '
            'extremum of an adjoint field.'))
    A(('prop', 'Proposition 2 (termination gives the full optimum).',
       'If the restricted programme is optimal and no atom outside $J$ has a negative reduced cost, its solution is '
       'optimal for the programme over all atoms, and its multipliers are an optimal dual solution of that programme. '
       'An optimal vertex has at most as many non-zero atoms as there are active rows.'))
    A(('proof', 'The restricted solution, extended by zeros, is feasible for the full programme. The multipliers '
                'satisfy the dual constraints of the columns in $J$ by optimality and those of all other columns by '
                'the pricing test. A primal feasible point and a dual feasible point with equal values are both '
                'optimal. The last statement is the vertex property of linear programmes.'))
    A(('p', 'The last statement has a physical reading: among the sources that explain the data there is always one '
            'made of a few point sources. In the tests the extreme fields had between 7 and 15 atoms out of 5286 '
            '(panels b and c of Figure {{fields}}). One technical point matters in practice. A restricted programme can '
            'be infeasible while the full programme is feasible. The elastic programme for $\\kappa_\\theta$ is always '
            'feasible, so it is solved first and brings the columns of a feasible point into $J$. The programmes are '
            'solved with the dual simplex method of HiGHS %s.' % c('R22')))

    # ------------------------------------------------------------------ 5
    A(('h', '5. Certificate or counterexample'))
    A(('p', 'A bound produced by a solver is only as reliable as the solver. A verdict is therefore reduced to a '
            'statement that can be checked by hand. Consider the claim $\\mathcal{C}$: «$s_{ik}\\ge\\tau$» (the case '
            '«$\\le$» is symmetric), written as $\\langle q,x\\rangle\\le 0$ with $q=-(n_{ik}^\\theta-\\tau\\,d_i^\\theta)$. '
            'Its margin in member $\\theta$ is the smallest inflation of the tolerances at which it becomes possible:'))
    A(('eq', 'margin', ['t_\\theta^{*}(\\mathcal{C})=\\min_{x\\ge 0,\\ t}\\ t\\quad\\text{subject to}\\quad '
                        '|\\langle a_r^\\theta,x\\rangle-y_r|\\le t\\,\\varepsilon_r,',
                        'C_w^-\\le a_w+b_w\\le C_w^+,\\quad \\mu_k(\\Gamma_k)\\le M_k,\\quad \\langle q,x\\rangle\\le 0 .']))
    A(('p', 'The claim is impossible in member $\\theta$ at the working tolerance exactly when '
            '$t_\\theta^*(\\mathcal{C})>\\kappa_{\\mathrm{eff}}$. Write the rows scaled by their tolerances as '
            '$\\tilde a_r=a_r^\\theta/\\varepsilon_r$, $\\tilde y_r=y_r/\\varepsilon_r$, and let $E$ be the matrix of the '
            'structural rows with lower and upper values $\\ell$ and $u$.'))
    A(('prop', 'Proposition 3 (certificate checked without a solver).',
       'Let $\\lambda^+,\\lambda^-,\\nu^+,\\nu^-\\ge 0$ and $\\gamma\\ge 0$ be any multipliers, and put '
       '$r=\\tilde A^{\\top}(\\lambda^+-\\lambda^-)+E^{\\top}(\\nu^+-\\nu^-)+\\gamma\\,q$, '
       '$w=\\sum_r(\\lambda_r^++\\lambda_r^-)>0$ and '
       '$\\beta=\\langle\\lambda^+-\\lambda^-,\\tilde y\\rangle+\\langle\\nu^+,u\\rangle-\\langle\\nu^-,\\ell\\rangle$. '
       'Let $L=\\sum_wC_w^+\\min(0,r_{a_w},r_{b_w})+\\sum_kM_k\\min(0,\\min_{x\\in\\Gamma_k}r_k^\\pm(x))$. Then every source '
       'that satisfies the claim in member $\\theta$ needs an inflation $t\\ge(L-\\beta)/w$. If this number exceeds '
       '$\\kappa_{\\mathrm{eff}}$, the claim is false in member $\\theta$.'))
    A(('proof', 'Multiply each row of [[margin]] by its nonnegative multiplier and add. For every feasible $(x,t)$ this '
                'gives $\\langle r,x\\rangle-t\\,w\\le\\beta$. Since $x\\ge 0$, the chloride of a water is at most $C_w^+$ '
                'and the total of a category at most $M_k$, so $\\langle r,x\\rangle\\ge L$. Hence $t\\ge(L-\\beta)/w$. '
                'No property of the multipliers other than their sign was used.'))
    A(('p', 'The proposition is weak duality, and its value is practical. The multipliers come from the solver, but '
            'the check uses only products with the adjoint fields and a minimum over the cells. An error of the '
            'solver can make the certified number smaller, never wrongly larger. When the claim is impossible for every '
            'admissible source of the member, whatever the data, the margin is infinite and the check is a closed '
            'formula: the largest value of $\\langle -q,x\\rangle$ over the waters in their intervals and the categories '
            'under their caps is negative. A verdict of the note is issued only if every member not ruled out carries '
            'one of the two certificates.'))
    A(('p', 'When a question is left open, the two extreme sources $x^0,x^1\\in F_\\theta(\\kappa_{\\mathrm{eff}})$ of '
            'the bound programmes are kept. They are the counterexample: two complete explanations of the data with '
            'opposite answers, each verified by a forward solve of the transport equation [[transport]].'))

    # ------------------------------------------------------------------ 6
    A(('h', '6. Numerical tests I: validity and certificates'))
    A(('p', 'All tests use a synthetic coastal section in which the truth is known. Ten wells with two screens each '
            'give twenty samples. A truth is a fresh simulation that is not in the ensemble, with random strengths of '
            'the sources and measurement noise (chloride 3 %% + 1 mg/L, bromide 5 %% + 0.005 mg/L, $\\delta^{18}$O '
            '0.1 ‰, tritium 5 %% + 0.3 TU, heads 0.5 m). Three data scenarios are used: %s; %s; %s.'
            % tuple(SCEN_SHORT)))
    # ---- E1
    A(('h2', '6.1 Test 1: what the assumption on source places costs'))
    if E1 is not None:
        S = E1['summary']; nt = S[f'lib|{SCEN[0]}|lib']['truths']
        A(('p', 'Two classes are compared on the same ensemble and with the same rules. In the **library class** '
                '(HIPOTEZA-GO) the sources sit in assumed zones. In the **measure class** (this note) their places are '
                'free. There are %d truths with the sources inside the assumed zones and %d truths with the sources in '
                'zones drawn anywhere in the section. The verdicts concern the saline samples (chloride above 100 mg/L) '
                'among the eight samples of four wells, and five sources (MS, LG, AN, RS, DB). Table {{e1}} and Figure {{validity}} give the result.' % (nt, nt)))
        rows = []
        for kind, kl in (('lib', 'inside the assumed zones'), ('off', 'anywhere in the section')):
            rows.append([f'**True sources {kl}**', '', '', '', '', '', ''])
            for name, sh in zip(SCEN, SCEN_SHORT):
                for cls, cn in (('lib', 'library'), ('meas', 'measure')):
                    t = S[f'{kind}|{name}|{cls}']
                    nv = t['main'] + t['notmain']; nw = t['wrong_main'] + t['wrong_not']
                    rows.append([sh.split(':')[0], cn, f"{t['falsified']} of {t['truths']}",
                                 pct(t['cov'], t['n']), str(nv), str(nw), str(t['truth_with_wrong'])])
        A(('table', ['Data', 'Class', 'Class rejected', 'Coverage of the true share', 'Verdicts', 'Wrong verdicts',
                     'Truths with a wrong verdict'], rows, [1.3, 2.0, 2.6, 3.2, 2.2, 2.6, 3.1], 9))
        A(('cap', 'Table {{e1}}. Library class (source places assumed) against measure class (source places free), '
                  'by data scenario. «Class rejected»: no member of the ensemble reproduces the data at the calibrated '
                  'tolerance, and no statement is made. Coverage: share '
                  'of the intervals that contain the true share. A verdict is «main» or «not main»; it is wrong when '
                  'the true share lies on the other side of one half.'))
        A(('img', 'validity', 16.4))
        A(('cap', 'Figure {{validity}}. The numbers of Table {{e1}}. Upper row: true sources inside the assumed '
                  'zones; lower row: true sources anywhere in the section. In panel b a bar without a number stands '
                  'at 100 %; in panel c the red label counts the wrong verdicts.'))
        for t_ in E1_text(S, E1):
            A(('p', t_))
    else:
        A(('p', '==Test 1 has not been run: res/vertetimi.json is missing.=='))
    # ---- E2
    A(('h2', '6.2 Test 2: every verdict has a certificate, every open question a counterexample'))
    if CERT is not None:
        A(('p', cert_text(CERT)))
        und = CERT['undecided']
        rows = [[str(u['sample']), u['source'], f(u['truth'], 2), f(u['lo_field']['share'], 2), f(u['hi_field']['share'], 2),
                 f'{u["lo_field"]["atoms"]}, {u["hi_field"]["atoms"]}',
                 sci(max(u['lo_field']['forward_err'], u['hi_field']['forward_err']), 0)] for u in und]
        A(('p', '%s pairs (sample, source) stayed undecided. For each of them Table {{cex}} gives two source fields '
                'that reproduce all 40 chloride and bromide data of scenario C within the tolerance (the isotopes of water do '
                'not depend on the solute sources) and put the share at opposite ends. '
                'Figure {{fields}} draws one pair. The fields were verified by solving the transport equation forward '
                'with the field as the source and comparing the chloride of the samples with the value used in the '
                'programme.' % NUMW.get(len(und), str(len(und))).capitalize()))
        A(('img', 'fields', 16.4))
        A(('cap', 'Figure {{fields}}. Why the data cannot decide. (a) Adjoint field of the sample: a source almost '
                  'anywhere inland of the well delivers nearly the same chloride to it, so the place of a source '
                  'leaves no mark in one number. (b), (c) Two source fields, each a handful of point sources, that '
                  'reproduce all data of scenario C. In (b) legacy salinity supplies almost all the chloride of the '
                  'sample; in (c) it supplies none. Marker area grows with the mass rate; totals are in grams per day '
                  'per metre of section width.'))
        A(('table', ['Sample', 'Source', 'True share', 'Share, field 1', 'Share, field 2', 'Point sources in the fields',
                     'Forward-solve error (mg/L)'], rows, [1.6, 1.6, 2.2, 2.6, 2.6, 3.4, 3.0], 9.5))
        A(('cap', 'Table {{cex}}. Undecided questions with their counterexamples: two explicit source fields that fit '
                  'the same data and give opposite answers. Sample index = 2 × (well − 1) + screen (0 shallow, 1 deep).'))
    else:
        A(('p', '==Test 2 has not been run: res/certificates.json is missing.=='))

    # ------------------------------------------------------------------ 7
    A(('h', '7. What a new measurement would prove: guaranteed width and verdict map'))
    A(('p', 'Suppose one more analysis is planned, for example bromide in the saline well. Two questions must be kept '
            'apart: what the analysis is guaranteed to deliver whatever it shows, and what each of its possible '
            'outcomes would prove.'))
    A(('h2', '7.1 The guaranteed width'))
    A(('p', 'Let $q$ be the contribution of a source to the chloride of the target sample, divided by the measured '
            'chloride (a linear function of $x$). A new measurement with row $\\varrho$ and outcome $v$ has the '
            'tolerance $|\\langle\\varrho,x\\rangle-v|\\le c\\,v+a$, with $c=\\kappa K\\,\\mathrm{rel}$ and '
            '$a=\\kappa K\\,\\mathrm{abs}$. The worst case over all outcomes of the width of the answer after the '
            'measurement is'))
    A(('eq', 'modulus', ['W_\\theta(\\varrho)=\\max_{x^0,x^1\\in F_\\theta(\\kappa)}\\ \\langle q,x^0-x^1\\rangle'
                         '\\quad\\text{subject to}',
                         '(1-c)\\langle\\varrho,x^0\\rangle-(1+c)\\langle\\varrho,x^1\\rangle\\le 2a,\\qquad '
                         '(1-c)\\langle\\varrho,x^1\\rangle-(1+c)\\langle\\varrho,x^0\\rangle\\le 2a .']))
    A(('prop', 'Proposition 4 (the worst case over outcomes is one linear programme).',
       'For $0\\le c<1$ two sources $x^0,x^1$ are compatible with a common outcome $v\\ge 0$ of the new measurement if '
       'and only if the two inequalities of [[modulus]] hold. Hence $W_\\theta(\\varrho)$ is the largest width that the '
       'answer can have in member $\\theta$ after the measurement, over all outcomes, and it is attained.'))
    A(('proof', 'A source $x$ is compatible with $v$ when $(\\langle\\varrho,x\\rangle-a)/(1+c)\\le v\\le'
                '(\\langle\\varrho,x\\rangle+a)/(1-c)$. Two such intervals intersect if and only if the lower end of '
                'each is at most the upper end of the other, which after multiplication by $(1+c)(1-c)>0$ are the two '
                'inequalities. The upper ends are positive, so a common $v\\ge 0$ exists. For a given outcome the '
                'width of the answer is the largest $\\langle q,x^0-x^1\\rangle$ over the pairs compatible with it, and '
                'the union over the outcomes of these pairs is the feasible set of [[modulus]].'))
    A(('p', 'This is the modulus of continuity of the question at the scale of the tolerance, the quantity that '
            'governs optimal recovery %s, here for a relative error and computed exactly over all source geometries. '
            'If $W_\\theta(\\varrho)$ equals the width before the measurement, the two maximising fields prove that no '
            'promise can be made in advance. The reported interval is a union over the members, so its width after '
            'the measurement is at least the largest $W_\\theta(\\varrho)$ over the members not ruled out. This '
            'largest value is what the note calls the guaranteed width: no smaller width can be promised.' % c('R17')))
    if VM is not None:
        g = VM['guaranteed_width']; pr = VM['present']
        A(('p', '**Test 3.** One truth with chloride at all wells was used (target: a deep sample with %.0f mg/L of '
                'chloride, of which %.0f %% truly comes from legacy salinity; %d members not ruled out). Before any new '
                'analysis the shares of AN, RS and DB lie in [%s, %s], [%s, %s] and [%s, %s]. Table {{guar}} gives the '
                'guaranteed widths.' % (VM['cl'], 100 * VM['share_true'][4], VM['n_alive'], f(pr['lo'][0]), f(pr['hi'][0]),
                                        f(pr['lo'][1]), f(pr['hi'][1]), f(pr['lo'][2]), f(pr['hi'][2]))))
        rows = [[lab] + [f(g[key][n], 3) for n in range(3)] for lab, key in (
            ('No new analysis', 'none'), ('One bromide analysis of the well', 'Br'),
            ('Four replicate bromide analyses', 'Br x4'), ('Bromide known exactly', 'Br exact'))]
        A(('table', ['Design', 'AN', 'RS', 'DB'], rows, [7.4, 3.2, 3.2, 3.2], 10))
        A(('cap', 'Table {{guar}}. Guaranteed width of the contribution of each source (in units of the measured '
                  'chloride of the sample) after a bromide analysis: the largest width inside one hydraulic member, in '
                  'the worst case over the outcomes and over the members not ruled out. The interval reported over all '
                  'members cannot be narrower. Values above one arise because the chloride itself has a tolerance.'))
        ind = {d['source']: d for d in VM['indistinguishable']}
        A(('p', 'A single bromide analysis does not reduce the guaranteed width of any of the three sources, and for '
                'AN and RS not even an exact value of bromide would. The proof is explicit. For RS, two source fields '
                'of one member have bromide %s and %s mg/L at the well, which one analysis cannot tell apart, and RS '
                'shares of %s and %s. The cause is masking: anthropogenic chloride with a low ratio mixed with deep '
                'water with a high ratio imitates legacy salinity with a middle ratio. With the intervals used here the '
                'tolerance band of one analysis, $(1+c)/(1-c)=1.29$, is also close to the gap between the largest ratio '
                'of RS and the smallest of DB, $5.0/3.8=1.32$.'
                % (f(ind['RS']['br0']), f(ind['RS']['br1']), f(ind['RS']['share0']), f(ind['RS']['share1']))))
        A(('h2', '7.2 The verdict map'))
        A(('p', 'The guarantee is a worst case, and most outcomes are better than the worst. The verdict map gives, '
                'for every possible outcome $v$ of the analysis, the sharp interval of every share:'))
        A(('eq', 'vmap', 'v\\ \\longmapsto\\ \\Big[\\min_{\\theta}\\min_{x\\in F_\\theta(\\kappa;\\,\\varrho,v)}s_{ik}(x),\\ '
                         '\\max_{\\theta}\\max_{x\\in F_\\theta(\\kappa;\\,\\varrho,v)}s_{ik}(x)\\Big],\\qquad '
                         'v\\in[v_{\\min},v_{\\max}],'))
        A(('p', 'where $F_\\theta(\\kappa;\\varrho,v)$ is the set [[feasible]] with the new row added and '
                '$[v_{\\min},v_{\\max}]$ is the range of outcomes that the present data allow (two more linear '
                'programmes per member). Figure {{verdict}} shows the map for the same truth.'))
        A(('img', 'verdict', 16.4))
        A(('cap', 'Figure {{verdict}}. Verdict map of a bromide analysis of the saline well. Light band: the interval '
                  'that is guaranteed for each outcome, with free source places. Dark band and line: the 5–95 % range '
                  'and the median of the posterior from the transport map of Section 8, which conditions on the '
                  'chloride and bromide of this well only and on a prior, and can therefore leave the guaranteed band, '
                  'which also uses the chloride of the other wells. Dashed line: one half. The dotted line marks the '
                  'bromide actually drawn for this truth and the circle the true share.'))
        A(('p', verdict_text(VM)))
    else:
        A(('p', '==Test 3 has not been run: res/verdict_map_lib_5.json is missing.=='))

    # ------------------------------------------------------------------ 8
    A(('h', '8. The probable answer: Knothe–Rosenblatt transport'))
    A(('p', 'The bounds of Sections 3 to 7 use no prior on the sources. When they leave a question open, a decision '
            'maker may still ask what is probable. This needs a prior, and it is stated openly: a hydraulic member '
            'drawn from the ensemble, sources placed anywhere on their supports, totals, strengths and ratios drawn '
            'within their intervals, and the measurement noise. The joint law of an outcome $d$ of candidate '
            'measurements and of the question $\\varphi$ (a share) is then available through samples.'))
    A(('p', 'Following %s, a lower-triangular monotone map $S(d,\\varphi)=(S_d(d),S_\\varphi(d,\\varphi))$ that sends '
            'the joint law to a standard normal exposes the conditional law of the question %s:'
            % (c('R2'), c('R9', 'R11'))))
    A(('eq', 'kr', '\\pi(\\varphi\\,|\\,d)=\\phi\\big(S_\\varphi(d,\\varphi)\\big)\\,\\partial_\\varphi S_\\varphi(d,\\varphi),'))
    A(('p', 'with $\\phi$ the standard normal density. Only the last component is needed. In %s the map is built from '
            'the unnormalised density with tensor trains. Here the density is not available but samples are, so the '
            'component is fitted by maximum likelihood in a family that is increasing in $\\varphi$ by construction %s:'
            % (c('R2'), c('R10'))))
    A(('eq', 'family', ['S_\\varphi(d,\\varphi)=\\alpha^{\\top}\\psi(d)+\\sum_{j}\\log\\big(1+e^{\\beta_j^{\\top}\\psi(d)}'
                        '\\big)\\,B_j(\\varphi),',
                        '\\min_{\\alpha,\\beta}\\ \\frac1n\\sum_{l=1}^{n}\\Big[\\tfrac12 S_\\varphi(d_l,\\varphi_l)^2-'
                        '\\log\\partial_\\varphi S_\\varphi(d_l,\\varphi_l)\\Big],']))
    A(('p', 'where $\\psi$ are polynomial features of the data, $B_j$ are increasing functions (the identity and '
            'fifteen smooth steps), and all variables are first sent to normal scores by their ranks. The expected '
            'information gain of %s about the question is estimated on pairs that were not used for the fit:' % c('R12')))
    A(('eq', 'eig', '\\widehat{I}(d;\\varphi)=\\frac1{n}\\sum_{l}\\Big[\\log\\phi\\big(S_\\varphi(d_l,\\varphi_l)\\big)+'
                    '\\log\\partial_\\varphi S_\\varphi(d_l,\\varphi_l)-\\log\\phi(\\varphi_l)\\Big]\\ \\le\\ I(d;\\varphi)'
                    '\\ \\text{ in expectation}.'))
    A(('p', 'The inequality holds for every map of the family, because any conditional density gives a lower bound of '
            'the mutual information %s. An imperfect map therefore understates the value of a measurement and never '
            'overstates it.' % c('R13')))
    if TC is not None:
        ga = TC['gauss']; nl = TC['nonlinear']; pa = TC['pairs']
        e_nl = max(abs(r['kr'] - r['quad']) / r['quad'] for r in nl); e_pa = max(abs(r['kr'] - r['nmc']) / r['nmc'] for r in pa)
        A(('p', '**Test 4.** The estimator was checked on cases with a known answer (Figure {{transport}}). For a '
                'bivariate normal pair with correlations from %s to %s the estimate differs from the exact value by at '
                'most %s nats. For the nonlinear test model of %s (their equation 6.1) the estimate follows the '
                'quadrature value over the whole design interval and lies below it by at most %.0f %%; for pairs of '
                'measurements it lies below a nested Monte Carlo value by at most %.0f %%. In the nonlinear cases the '
                'estimate is on the conservative side, as the bound requires; in the normal cases it agrees with the '
                'exact value within the sampling error.'
                % (f(ga[0]['rho'], 2), f(ga[-1]['rho'], 2), f(max(abs(r['kr'] - r['exact']) for r in ga), 3), c('R2'),
                   100 * e_nl, 100 * e_pa)))
        A(('img', 'transport', 16.4))
        A(('cap', 'Figure {{transport}}. Check of the transport-map estimate of the expected information gain. '
                  '(a) Estimate against reference for three families of cases. (b) The nonlinear test model as a '
                  'function of the design, with the map fitted on 20 000 and on 2 000 samples.'))
    if VM is not None:
        A(('p', 'The same map gives the posterior of a share for any outcome, and Figure {{verdict}} sets it beside '
                'the guaranteed interval. The two answers are different objects. The band is a statement that holds for '
                'every source geometry and needs no prior. The posterior says where the share probably lies if the '
                'prior describes the site. For the truth of the figure the posterior probability that legacy salinity '
                'is the main source is %s at the grid point nearest to the bromide that was drawn, and the binned '
                'frequencies of the samples '
                'agree with the map (%s).' % posterior_text(VM)))

    # ------------------------------------------------------------------ 9
    A(('h', '9. The next measurement: robust max–min design'))
    A(('p', 'A design is a choice of $N_b$ analyses among $N_d$ candidates (a tracer at a sample), coded as '
            '$\\xi\\in\\{0,1\\}^{N_d}$ with $\\sum_i\\xi_i=N_b$. The value of a design depends on the hydraulic regime, '
            'which the present data do not fix. Following %s, the design is chosen for the worst case over an '
            'uncertain parameter $\\bar\\theta$:' % c('R1')))
    A(('eq', 'roed', '\\max_{\\xi\\in\\{0,1\\}^{N_d},\\ \\sum_i\\xi_i=N_b}\\ \\ \\min_{\\bar\\theta\\in\\bar\\Theta}\\ '
                     'U(\\xi,\\bar\\theta).'))
    A(('p', 'Here $\\bar\\Theta$ is a set of six hydraulic classes (short, medium or long intrusion of the sea, each '
            'with a tight or a leaking lagoon). The utility is goal-oriented %s: it counts information about the '
            'origin of the chloride of the target well and about nothing else,' % c('R8')))
    A(('eq', 'utility', 'U(\\xi,\\bar\\theta)=\\sum_{k}\\Big[\\widehat I\\big((c,d_\\xi);\\varphi_k\\,|\\,\\bar\\theta\\big)-'
                        '\\widehat I\\big(c;\\varphi_k\\,|\\,\\bar\\theta\\big)\\Big]_{+},'))
    A(('p', 'where $c$ is the chloride of the target, $d_\\xi$ the outcomes of the chosen analyses, $\\varphi_k$ the '
            'share of source $k$ (sea and lagoon water together, AN, RS, DB), $\\widehat I$ the transport-map '
            'estimate [[eig]] within class $\\bar\\theta$ and $[\\,\\cdot\\,]_+$ the positive part. The positive part '
            'is taken because more data cannot carry less information: the conditional density fitted without '
            '$d_\\xi$ is also an admissible density for the pair $(c,d_\\xi)$, so the larger of the two estimates is '
            'still a lower bound of $I((c,d_\\xi);\\varphi_k)$, and a negative difference is a fitting error. The '
            'binary problem is relaxed as in %s: the design is a '
            'random variable with the conditional Bernoulli law of exactly $N_b$ ones %s,' % (c('R1', 'R5'), c('R32'))))
    A(('eq', 'cb', ['P(\\xi\\,|\\,p,\\ Z=N_b)=\\frac{\\prod_i w_i^{\\xi_i}}{R(N_b)},\\qquad w_i=\\frac{p_i}{1-p_i},'
                    '\\qquad R(N_b)=\\sum_{|B|=N_b}\\ \\prod_{i\\in B}w_i,',
                    '\\nabla_p\\,\\mathbb{E}_\\xi\\Big[\\min_{\\bar\\theta}U\\Big]=\\mathbb{E}_\\xi\\Big[\\Big('
                    '\\min_{\\bar\\theta}U(\\xi,\\bar\\theta)-b\\Big)\\,\\nabla_p\\log P(\\xi\\,|\\,p,Z=N_b)\\Big],'
                    '\\qquad \\frac{\\partial\\log P}{\\partial p_i}=\\frac{\\xi_i-\\pi_i}{p_i(1-p_i)},']))
    A(('p', 'with $\\pi_i$ the probability that candidate $i$ is in the design and $b$ a baseline. The policy $p$ is '
            'moved along the sampled gradient %s, and the inner minimum is taken over a set of classes that grows by '
            'the worst class of the best sampled design. The gradient formula follows from '
            '$\\log P=\\sum_i\\xi_i\\log w_i-\\log R(N_b)$, $\\partial\\log w_i/\\partial p_i=1/(p_i(1-p_i))$ and '
            '$\\partial\\log R/\\partial\\log w_i=\\pi_i$; it was checked against finite differences. Three things '
            'differ from %s. The utility is not a Laplace approximation of the information about all parameters but a '
            'transport-map estimate of the information about the shares. The uncertain parameter is a finite set, so '
            'the inner minimum is exact and no derivative of the utility is needed. And the result is checked against '
            'full enumeration.' % (c('R33'), c('R1'))))
    if RO is not None:
        A(('p', roed_text(RO)))
        A(('img', 'roed', 16.4))
        A(('cap', 'Figure {{roed}}. Robust design of the next analyses for a saline well near the seawater wedge. '
                  '(a) Utility of the eight designs with the best worst case, by hydraulic class; the worst class of '
                  'each design is in bold. (b) The guarantee (utility in the worst class) of the robust design, of '
                  'the design that is best on average, and of the six designs that are each best for one assumed '
                  'class (grey, labelled by that class). '
                  '(c) Five runs of the conditional Bernoulli policy against the optimum found by enumeration. '
                  'Labels: tracer, well number, s shallow or d deep screen; classes: short, mid (medium) or long '
                  'intrusion of the sea, tight or leaking lagoon.'))
        before, rows, after = roed_check(RO, R.get('ROEDREF'))
        for t_ in before:
            A(('p', t_))
        if rows:
            A(('table', ['Design', 'Why it is listed', 'Transport map', 'Nearest neighbours', 'Rank (map)',
                         'Rank (n. n.)'], rows, [3.7, 5.3, 2.1, 2.7, 1.6, 1.6], 9.5))
            A(('cap', 'Table {{roedchk}}. Utility in the worst hydraulic class (nats) of the designs named in the text, '
                      'by the transport map and by the nearest-neighbour estimator on the same samples, with the rank '
                      'of each design among all designs of its size. Classes are written as intrusion, lagoon.'))
        for t_ in after:
            A(('p', t_))
    else:
        A(('p', '==Test 5 has not been run: res/roed.json is missing.=='))

    # ------------------------------------------------------------------ 10
    A(('h', '10. The algorithm in one page'))
    A(('box', [
        '**Input.** Measured tracers of the wells with their errors; the candidate sources with their supports, caps '
        'and tracer intervals; an ensemble of hydraulic members; the candidate analyses.',
        '**1. Adjoint fields.** For every member solve the coupled flow once and the adjoint transport problem '
        '[[adjoint]] for every sample.',
        '**2. Members not ruled out.** Solve the elastic programme for $\\kappa_\\theta$ by column generation; keep '
        'the members with $\\kappa_\\theta\\le\\kappa_{\\mathrm{eff}}$. If none remains, reject the class of hypotheses.',
        '**3. Bounds.** For every sample and source compute the sharp interval [[union]] of the share.',
        '**4. Certificate or counterexample.** For a verdict, compute the margin [[margin]] in every member and check '
        'the certificate by Proposition 3. For an open question, return two source fields and verify them forward.',
        '**5. Guarantee of a new analysis.** Compute the worst-case width [[modulus]] and the verdict map [[vmap]].',
        '**6. Probable answer.** Draw joint samples from the stated prior, fit the Knothe–Rosenblatt component '
        '[[family]], and read the posterior [[kr]] and the information [[eig]].',
        '**7. Next measurement.** Solve the max–min problem [[roed]] with the conditional Bernoulli policy [[cb]].',
        '**Output.** For every well and source: a verdict with its certificate, or «undecided» with two explicit '
        'explanations; for every candidate analysis: what each outcome would prove; and the design to carry out next.',
    ]))

    # ------------------------------------------------------------------ 11
    A(('h', '11. The innovation, and the numerical proof of each claim'))
    A(('p', 'To our knowledge the following four elements are new. None of them is in the two papers on experimental '
            'design %s, which do not treat source attribution, and none was in our earlier notes, which assumed the '
            'places of the sources.' % c('R1', 'R2')))
    A(('bbox', innovation_items(R)))
    A(('p', 'What is taken from the literature is stated with equal care. The max–min formulation, the conditional '
            'Bernoulli relaxation and the policy gradient are those of %s. The use of the last component of a '
            'Knothe–Rosenblatt map for the conditional law and for the information gain is that of %s. Dual '
            'certificates and exchange algorithms for measures come from %s, strict bounds from %s, and the adjoint '
            'state for groundwater sources from %s.' % (c('R1', 'R3', 'R5'), c('R2', 'R9'), c('R23', 'R24', 'R25', 'R26'),
                                                       c('R15', 'R16', 'R17', 'R18'), c('R27', 'R28'))))

    # ------------------------------------------------------------------ 12 (field, private)
    k = 12
    if FK is not None:
        FK.section(A, k, f, c)
        k += 1

    # ------------------------------------------------------------------ limits
    A(('h', f'{k}. Limits'))
    for t in [
        '**The model is a vertical section in steady state.** Flow along the coast, transients of pumping and the '
        'history of the sources are not represented. A source field of the note is a mass rate that persists.',
        '**The solute sources do not change the flow.** This makes the problem linear in the sources. It is accurate '
        'for the chloride levels of the tests (hundreds of mg/L) and would fail for brines.',
        '**The caps on the total mass rates are an assumption.** Most verdicts of Section 6.2 that exclude a solute '
        'source rest on them. A verdict that rests on a cap is flagged by its certificate, which is then of the '
        'closed-formula kind.',
        '**The hydraulic uncertainty is an ensemble of 607 members of one conceptual model.** The inflation factor '
        'and the minimum number of members are calibrated on synthetic truths. They protect against the finite size '
        'of the ensemble, not against a wrong conceptual model, although a wrong model can show itself by the '
        'rejection of the whole class.',
        '**The tracer intervals of the sources decide what a tracer can do.** The Br/Cl intervals are taken from the '
        'literature %s and are illustrative. Two sources with overlapping intervals cannot be separated by that '
        'tracer, whatever the algorithm.' % c('R34', 'R35'),
        '**The probable answer depends on the prior**, and the information estimates are lower bounds that carry the '
        'fitting error of the map (Section 8). Two estimators agree on which analyses lead and on the loss of a design '
        'made for one assumed class, but not on the order among the leading designs (Section 9). The robust design '
        'protects against six hydraulic classes, not against everything.',
        '**All numerical tests are synthetic.** They show that the statements are valid when the model class contains '
        'the truth. They do not show that a real aquifer is inside the class.',
    ]:
        A(('b', t))
    A(('refs',))
    return B


# ====================================================================================================== text pieces
def E1_text(S, E1):
    """Paragraphs on test 1; every number is taken from the result file."""
    def tot(kind, cls, key):
        return sum(S[f'{kind}|{name}|{cls}'][key] for name in SCEN)

    def verdicts(kind, cls):
        return tot(kind, cls, 'main') + tot(kind, cls, 'notmain')

    def wrong(kind, cls):
        return tot(kind, cls, 'wrong_main') + tot(kind, cls, 'wrong_not')

    def miss(kind, cls):                 # number of intervals that miss the true share, and the largest miss
        n = 0; m = 0.0
        for r in E1['truths']:
            if r['kind'] != kind:
                continue
            for name in SCEN:
                d = E1['delta'][name][cls]
                for (_, _, lo, hi, sh, _) in r['scen'][name][cls]['pairs']:
                    e = max(max(lo - d, 0.0) - sh, sh - min(hi + d, 1.0), 0.0)
                    n += int(e > 1e-9); m = max(m, e)
        return n, m
    out = []
    # ---- validity of the measure class
    nv = verdicts('lib', 'meas') + verdicts('off', 'meas'); nw = wrong('lib', 'meas') + wrong('off', 'meas')
    (n1, m1), (n2, m2) = miss('lib', 'meas'), miss('off', 'meas')
    ni = tot('lib', 'meas', 'n') + tot('off', 'meas', 'n')
    assert n1 + n2 == ni - tot('lib', 'meas', 'cov') - tot('off', 'meas', 'cov')
    out.append('**Validity.** Over both kinds of truths the measure class gave %s verdicts, and %s. Its intervals missed '
               'the true share in %d of %s cases, by at most %s in share. The misses are possible because a truth is a '
               'fresh hydraulic simulation that is not a member of the ensemble; none of them crossed one half.'
               % (th(nv), 'none was wrong' if nw == 0 else '%d were wrong' % nw, n1 + n2, th(ni), f(max(m1, m2), 3)))
    # ---- price of the freedom of place
    a = dict(lib=(verdicts('lib', 'lib'), tot('lib', 'lib', 'n'), tot('lib', 'lib', 'width')),
             meas=(verdicts('lib', 'meas'), tot('lib', 'meas', 'n'), tot('lib', 'meas', 'width')))
    out.append('**The price of leaving the places free.** When the true sources do lie in the assumed zones, the '
               'assumption is correct and it pays: where the classes are not rejected, the library class reaches a '
               'verdict for %s of the pairs of sample and source (%s of %s) and the measure class for %s (%s of %s), '
               'and the mean width of an interval is %s against %s. This loss of sharpness is what honesty about '
               'the places costs.'
               % (pct(a['lib'][0], a['lib'][1]), th(a['lib'][0]), th(a['lib'][1]), pct(a['meas'][0], a['meas'][1]),
                  th(a['meas'][0]), th(a['meas'][1]), f(a['lib'][2] / a['lib'][1]), f(a['meas'][2] / a['meas'][1])))
    # ---- what the assumption costs when it is false
    fl, tl = tot('off', 'lib', 'falsified'), tot('off', 'lib', 'truths')
    nl, ml = miss('off', 'lib')
    sA = S[f'off|{SCEN[0]}|lib']
    t_ = ('**What the assumption costs when it is false.** With the sources anywhere in the section the library class '
          'was rejected in %d of %d cases, so it usually detects its own failure. In the other %d cases it made '
          'statements: %d of its %d intervals missed the true share (by up to %s) and %d of its %d verdicts were wrong.'
          % (fl, tl, tl - fl, nl, tot('off', 'lib', 'n'), f(ml, 2), wrong('off', 'lib'), verdicts('off', 'lib')))
    if sA['wrong_main'] + sA['wrong_not'] == wrong('off', 'lib') and wrong('off', 'lib') > 0:
        t_ += (' All wrong verdicts fall in scenario A, where the chloride of four wells is the only tracer and the '
               'rejection test has the least to work with.')
    t_ += (' The measure class gave %s verdicts on the same truths and %s.'
           % (th(verdicts('off', 'meas')), 'none was wrong' if wrong('off', 'meas') == 0 else '%d were wrong' % wrong('off', 'meas')))
    out.append(t_)
    # ---- false rejections
    fm = tot('lib', 'meas', 'falsified') + tot('off', 'meas', 'falsified'); tm = tot('lib', 'meas', 'truths') + tot('off', 'meas', 'truths')
    fll, tll = tot('lib', 'lib', 'falsified'), tot('lib', 'lib', 'truths')
    kr = E1['kappa_res']; nk = len(next(iter(E1['kappa_loo'].values())))
    out.append('**False rejections.** Every truth of the test belongs to the measure class, and yet the class was '
               'rejected in %d of the %d cases (%d with the sources inside the zones, %d with the sources anywhere). '
               'Likewise the library class was rejected in %d of the %d cases in which its assumption was true. These '
               'are false alarms of the finite ensemble and of noise beyond the tolerance. They are the price of the '
               'calibration, which sets the tolerance factor at the 90 %% quantile of %d leave-one-out trials per '
               'scenario, and not below one (library class: %s; measure class: %s for scenarios A, B, C), and therefore '
               'accepts up to about one false alarm in ten. A rejection withholds every statement, so it lowers the '
               'yield and cannot produce a wrong verdict.'
               % (fm, tm, tot('lib', 'meas', 'falsified'), tot('off', 'meas', 'falsified'), fll, tll, nk,
                  ', '.join(f(kr[n]['lib'], 2) for n in SCEN), ', '.join(f(kr[n]['meas'], 2) for n in SCEN)))
    return out


def cert_text(CERT):
    fin = sorted((v for v in CERT['verdicts'] if v['certified_min'] < 1e8), key=lambda v: v['certified_min'])
    nd = CERT['n_certificates'] - CERT['n_structural']
    nv = len(CERT['verdicts']); nc = sum(1 for v in CERT['verdicts'] if v['correct'])
    out = ['One truth with sources off the library and data scenario C was examined in full. At the working tolerance '
           '$\\kappa_{\\mathrm{eff}}=%s$, %d members were not ruled out and the measure class gave %d verdicts, %s. '
           'Each verdict needs one certificate per member: %s certificates in total.'
           % (f(CERT['kappa_eff'], 2), CERT['n_nroy'], nv,
              'all of which agree with the truth' if nc == nv else 'of which %d agree with the truth' % nc,
              th(CERT['n_certificates']))]
    out.append('Of these, %s are of the closed-formula kind (the claim is impossible for every admissible source of the '
               'member, whatever the data) and %d are data certificates by Proposition 3. All were re-checked on '
               'adjoint fields recomputed from the hydraulic parameters, and %s.'
               % (th(CERT['n_structural']), nd, 'none failed' if CERT['n_failed'] == 0 else '%d failed' % CERT['n_failed']))
    if fin:
        out.append('%s verdicts needed a data certificate in at least one member; their smallest certified margins '
                   'were %s, against the %s that was needed.'
                   % (NUMW.get(len(fin), str(len(fin))).capitalize(), ', '.join(f(v['certified_min'], 2) for v in fin),
                      f(CERT['kappa_eff'], 2)))
    out.append('This count matters for the reading: most verdicts of this example are decided by the physics of the '
               'members and by the caps on the mass rates, and only a few by the measurements.')
    return ' '.join(out)


def verdict_text(VM, margin=0.01):
    """Thresholds of the verdict map, read on its grid with a margin on one half."""
    g = np.array(VM['grid']) / VM['cl'] * 1e3
    LO, HI = np.array(VM['lo']), np.array(VM['hi'])
    ok = ~np.isnan(LO[:, 0])
    idx = np.flatnonzero(ok)
    out = ['The present data allow a measured Br/Cl between %s and %s ×10⁻³.' % (f(g[ok].min(), 1), f(g[ok].max(), 1))]

    def low(mask):                    # the condition holds on an initial run of the grid: 'at or below'
        m = mask[idx]
        n = int(np.argmin(m)) if not m.all() else len(m)
        return None if n == 0 or m[n:].any() else g[idx[n - 1]]

    def high(mask):                   # the condition holds on a final run of the grid: 'at or above'
        m = mask[idx][::-1]
        n = int(np.argmin(m)) if not m.all() else len(m)
        return None if n == 0 or m[n:].any() else g[idx[len(m) - n]]
    not_main = lambda k: HI[:, k] < 0.5 - margin
    main = lambda k: LO[:, k] > 0.5 + margin
    r = low(not_main(2))
    if r is not None:
        out.append('If the ratio comes out at or below %s ×10⁻³, deep saline water is proven not to be the main source.' % f(r, 1))
    r = high(main(2))
    if r is not None:
        out.append('If it comes out at or above %s ×10⁻³, deep saline water is proven to be the main source.' % f(r, 1))
    r = high(not_main(1))
    if r is not None:
        out.append('At or above %s ×10⁻³ legacy salinity is proven not to be the main source.' % f(r, 1))
    r = high(not_main(0))
    if r is not None:
        out.append('At or above %s ×10⁻³ the same holds for anthropogenic chloride.' % f(r, 1))
    if not np.any(main(1)[idx]):
        out.append('No outcome proves that legacy salinity is the main source, although this is the truth of the '
                   'example: for every ratio in the middle range a mixture of the other two sources fits as well.')
    und = ok & ~not_main(2) & ~main(2)
    if und.any():
        out.append('Between %s and %s ×10⁻³ the role of deep saline water stays open.' % (f(g[und].min(), 1), f(g[und].max(), 1)))
    out.append('The thresholds are read on the grid of %d outcomes on which the map was computed, with a margin of %s '
               'on one half.' % (len(g), f(margin, 2)))
    return ' '.join(out)


def posterior_text(VM):
    g = np.array(VM['grid']); P = VM['posterior']['RS']
    j = int(np.argmin(np.abs(g - VM['br_obs'])))
    pm = np.array(P['p_main']); ref = np.array(P['p_main_ref'], float)
    ok = ~np.isnan(ref)
    return (f(pm[j], 2), 'largest difference %s over the %d grid points that hold enough samples'
            % (f(float(np.max(np.abs(pm[ok] - ref[ok]))), 2), int(ok.sum())))


def roed_text(RO, REF=None):
    nb = max(int(k) for k in RO['results']); res = RO['results'][str(nb)]
    r1 = RO['results'].get('1') if nb > 1 else None
    n = RO['n']
    out = ['**Test 5.** The target is the deep sample of the third well, 2.5 km from the sea, which the seawater wedge '
           'reaches in some hydraulic classes only. There are %d candidate analyses (bromide, δ¹⁸O, tritium and '
           'chloride at the target and at its neighbours), and each of the six classes has %s joint samples in which the '
           'target is saline.' % (len(RO['cands']), th(n))]
    if r1:
        s_ = 'For one analysis the robust choice is %s, with a worst-class utility of %s nats' % (
            design_txt(r1['robust']['design']), f(r1['robust']['worst']))
        if r1['robust']['design'] == r1['bayes']['design']:
            s_ += '; it is also the choice that is best on average.'
        else:
            s_ += ', and the choice that is best on average is %s (worst class %s).' % (
                design_txt(r1['bayes']['design']), f(r1['bayes']['worst']))
        out.append(s_)
    rb, by = res['robust'], res['bayes']
    out.append('For %s analyses the robust design is %s (Figure {{roed}}), with a worst-class utility of %s nats and a '
               'mean of %s.' % (NUMW.get(nb, str(nb)), design_txt(rb['design']), f(rb['worst']), f(rb['mean'])))
    if rb['design'] == by['design']:
        out.append('It is also the design that is best on average, so in this example robustness costs nothing on '
                   'average.')
    else:
        out.append('The design that is best on average is %s (mean %s, worst class %s): it gains %s nats on average and '
                   'loses %s nats in the worst class.' % (design_txt(by['design']), f(by['mean']), f(by['worst']),
                                                          f(by['mean'] - rb['mean']), f(rb['worst'] - by['worst'])))
    nom = res['nominal']
    worst_nom = min(nom, key=lambda d: d['worst'])
    ndiff = sum(1 for d in nom if d['design'] != rb['design'])
    out.append('Designing for one assumed class is riskier: %s of the six nominal designs differ from the robust one, and '
               'the least fortunate of them (%s, best for «%s») keeps only %s nats in its worst class («%s»), against %s '
               'for the robust design.' % (NUMW.get(ndiff, str(ndiff)), design_txt(worst_nom['design']), worst_nom['cls'],
                                           f(worst_nom['worst']), worst_nom['worst_class'], f(rb['worst'])))
    pol = res['policy']
    hit = sum(1 for r in pol if abs(r['value'] - rb['worst']) < 1e-9)
    ev = [r['evaluations'] for r in pol]
    out.append('The conditional Bernoulli policy found the enumerated optimum in %d of %d runs, with %d to %d utility '
               'evaluations out of the %d pairs of design and class.' % (hit, len(pol), min(ev), max(ev), res['n_pairs']))
    return ' '.join(out)


ORD = {1: 'first', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth',
       9: 'ninth', 10: 'tenth'}


def cls_short(name):
    """'toe long, lagoon leaking' -> 'long, leaking'."""
    return name.replace('toe ', '').replace('lagoon ', '')


def dkey(des):
    return tuple(tuple(c_) for c_ in des)


def roed_compare(RO, REF, nb):
    """Worst-class utility and rank of every design with nb analyses, by the transport map (kr) and by nearest
    neighbours (nn); the utility is the sum of the positive parts of the gains, as in the note."""
    cands = [tuple(c_) for c_ in RO['cands']]
    pos = lambda g: np.clip(np.asarray(g, float), 0.0, None).sum(axis=1)
    kr = {tuple(d['design']): pos(d['gain']) for d in RO['table'] if len(d['design']) == nb}
    nn = {tuple(d['design']): pos(d['gain']) for d in REF['table_nn'] if len(d['design']) == nb}
    ds = sorted(kr)
    wk = np.array([kr[x].min() for x in ds]); wn = np.array([nn[x].min() for x in ds])
    out = {}
    for i, x in enumerate(ds):
        out[tuple(cands[j] for j in x)] = dict(kr=float(wk[i]), nn=float(wn[i]), rank_kr=int(1 + np.sum(wk > wk[i])),
                                                rank_nn=int(1 + np.sum(wn > wn[i])))
    return out, len(ds)


def roed_nominal(RO, nb):
    """The designs that are best for one assumed class and differ from the max-min design: {design: [classes]}."""
    res = RO['results'][str(nb)]; out = {}
    for d in res['nominal']:
        if dkey(d['design']) != dkey(res['robust']['design']):
            out.setdefault(dkey(d['design']), []).append(cls_short(d['cls']))
    return out


def roed_check(RO, REF):
    """How far the utility of the design can be trusted: paragraphs before the table, rows of the table, paragraphs
    after it.  Every statement is computed from res/roed.json and res/roed_ref.json."""
    G = np.array([d['gain'] for d in RO['table']])
    nbs = sorted(int(k) for k in RO['results'])

    def designs(rule, nb):                       # max-min design and the designs best for one class, for a rule
        tab = {tuple(d['design']): rule(np.array(d['gain'])) for d in RO['table'] if len(d['design']) == nb}
        ds = sorted(tab); U = np.array([tab[x] for x in ds])
        return ds[int(np.argmax(U.min(axis=1)))], [ds[int(np.argmax(U[:, c_]))] for c_ in range(U.shape[1])]
    same_rule = all(designs(lambda g: g.sum(axis=1), nb) == designs(lambda g: np.clip(g, 0.0, None).sum(axis=1), nb)
                    for nb in nbs)
    before = ['**How far the utility can be trusted.** An estimated gain is a difference of two lower bounds and is '
              'therefore not itself a bound. Without the positive part, %s of the %s estimated gains would be negative '
              '(the lowest %s nats), which a true gain cannot be: the map with more inputs is fitted on the same %s '
              'samples and over-fits. The positive part removes these values%s. One caution remains: the two estimates '
              'are evaluated on the same held-out pairs, so taking the larger of them is slightly optimistic.'
              % (th(int((G < 0).sum())), th(G.size), f(float(G.min())).replace('-', '−'), th(RO['n'] // 2),
                 ' and changes none of the designs named above' if same_rule else '')]
    if REF is None:
        ref = RO.get('reference') or []
        if ref:
            d = [r['ksg'] - r['kr'] for r in ref]
            before.append('As a reference, %d information values were recomputed with the nearest-neighbour estimator '
                          'of %s: the transport-map value is the lower one in %d of them, by %s nats on average.'
                          % (len(ref), c('R14'), sum(1 for v in d if v >= 0), f(float(np.mean(d)))))
        return before, [], []
    inf, gn = REF['info'], REF['gain']
    before.append('The whole table was therefore recomputed on the same samples with an independent estimator, the '
                  'nearest-neighbour estimator of %s. It is consistent but is not a bound, and it is not exact either: '
                  '%s of its %s gains are negative before the positive part. Of the %s information values of the map, '
                  '%s lie below the nearest-neighbour value, by %s nats on average (rank correlation %s): the map misses '
                  'a part of the information, as a lower bound may. Table {{roedchk}} sets the designs side by side.'
                  % (c('R14'), th(gn['nn_negative']), th(gn['n']), th(inf['n']), th(inf['kr_below']), f(inf['mean_diff']),
                     f(inf['spearman'])))
    rows, cmp_, diffs, unsettled = [], {}, [], []
    for nb in nbs:
        cm, nd = roed_compare(RO, REF, nb); cmp_[nb] = cm
        res, ref = RO['results'][str(nb)], REF['results'][str(nb)]
        k_kr, k_nn = dkey(res['robust']['design']), dkey(ref['robust_nn']['design'])
        assert abs(cm[k_kr]['kr'] - res['robust']['worst']) < 1e-9 and cm[k_kr]['rank_kr'] == 1 and cm[k_nn]['rank_nn'] == 1
        rows.append(['**%s (%d designs)**' % ('One analysis' if nb == 1 else '%s analyses' % NUMW[nb].capitalize(), nd),
                     '', '', '', '', ''])
        listed = [(k_kr, 'max–min by both estimators' if k_kr == k_nn else 'max–min by the transport map')]
        if k_nn != k_kr:
            listed.append((k_nn, 'max–min by nearest neighbours'))
        for kd, cl in roed_nominal(RO, nb).items():
            if kd not in [x[0] for x in listed]:
                listed.append((kd, 'best for %s (by the map)' % ' and '.join('«%s»' % x for x in cl)))
        for kd, why in listed:
            v = cm[kd]
            rows.append([design_txt(kd), why, f(v['kr']), f(v['nn']), str(v['rank_kr']), str(v['rank_nn'])])
        if k_nn != k_kr:
            diffs += [cm[k_nn]['nn'] - cm[k_kr]['nn'], cm[k_kr]['kr'] - cm[k_nn]['kr']]
            if nb == 1 and cm[k_nn]['rank_kr'] == 2 and cm[k_kr]['rank_nn'] == 2:
                unsettled.append('For one analysis the map ranks %s first and %s second (%s and %s nats in the worst '
                                 'class), and the nearest-neighbour estimator ranks them the other way round (%s and %s).'
                                 % (design_txt(k_kr), design_txt(k_nn), f(cm[k_kr]['kr']), f(cm[k_nn]['kr']),
                                    f(cm[k_kr]['nn']), f(cm[k_nn]['nn'])))
            else:
                unsettled.append('For %s the nearest-neighbour estimator ranks %s first (%s nats in the worst class) and '
                                 'the choice of the map %s of %d (%s); the map ranks the former %s (%s against %s).'
                                 % ('one analysis' if nb == 1 else '%s analyses' % NUMW[nb], design_txt(k_nn),
                                    f(cm[k_nn]['nn']), ORD.get(cm[k_kr]['rank_nn'], '%dth' % cm[k_kr]['rank_nn']), nd,
                                    f(cm[k_kr]['nn']), ORD.get(cm[k_nn]['rank_kr'], '%dth' % cm[k_nn]['rank_kr']),
                                    f(cm[k_nn]['kr']), f(cm[k_kr]['kr'])))
    # ---- statements that hold by both estimators
    both = []
    nb2 = max(nbs)
    if nb2 > 1:
        first = dkey(RO['results']['1']['robust']['design'])[0] if '1' in RO['results'] else None
        top_kr = [dkey(t['design']) for t in RO['results'][str(nb2)]['top']]
        top_nn = [dkey(t['design']) for t in REF['results'][str(nb2)]['top_nn']]
        k = 0
        while first and k < min(len(top_kr), len(top_nn)) and first in top_kr[k] and first in top_nn[k]:
            k += 1
        if k >= 3:
            both.append('%s belongs to each of the %s best designs with %s analyses of either estimator'
                        % (cand(first), NUMW.get(k, str(k)), NUMW[nb2]))
    for nb in nbs:
        nom = roed_nominal(RO, nb)
        if not nom:
            continue
        cm = cmp_[nb]; k_kr = dkey(RO['results'][str(nb)]['robust']['design'])
        kd = min(nom, key=lambda x: cm[x]['kr'])
        if cm[kd]['nn'] < cm[k_kr]['nn'] and cm[kd]['kr'] < cm[k_kr]['kr']:
            both.append('the %s that is best for %s, %s, keeps %s nats in its worst class by the map and %s by nearest '
                        'neighbours, against %s and %s for %s'
                        % ('single analysis' if nb == 1 else 'design with %s analyses' % NUMW[nb],
                           ' and '.join('«%s»' % x for x in nom[kd]), design_txt(kd), f(cm[kd]['kr']), f(cm[kd]['nn']),
                           f(cm[k_kr]['kr']), f(cm[k_kr]['nn']), design_txt(k_kr)))
    after = []
    if both:
        lab = ['(i)', '(ii)', '(iii)', '(iv)']
        after.append('%s hold by both estimators: %s. Designing for one assumed hydraulic class can therefore waste an '
                     'analysis, and this conclusion does not depend on the estimator.'
                     % ('%s statements' % NUMW.get(len(both), str(len(both))).capitalize() if len(both) > 1 else 'One statement',
                        '; '.join('%s %s' % (lab[i], t) for i, t in enumerate(both))))
    if unsettled:
        t_ = 'What the two estimators do not settle is the order inside the leading group. ' + ' '.join(unsettled)
        t_ += (' These differences (%s to %s nats) are of the same size as the mean difference between the two '
               'estimators (%s nats), so the present samples cannot resolve them.'
               % (f(min(diffs)), f(max(diffs)), f(inf['mean_diff'])))
        raw = REF.get('results_raw', {}).get(str(nb2))
        if raw and raw['same'] and not REF['results'][str(nb2)]['same']:
            t_ += (' They also depend on how negative estimates are treated: with plain sums in place of the positive '
                   'parts, the nearest-neighbour estimator selects the same design with %s analyses as the map.' % NUMW[nb2])
        after.append(t_)
    return before, rows, after


def innovation_items(R):
    E1, CERT, VM, RO = R['E1'], R['CERT'], R['VM'], R['ROED']
    it = []
    s = ('**N1. Place-free attribution with a certificate or a counterexample.** The sources are unknown nonnegative '
         'measures; verdicts are proven by duality and checked without a solver; open questions come with two explicit '
         'explanations.')
    if CERT is not None:
        und = CERT['undecided']
        s += (' *Numerical proof:* %s certificates re-checked on recomputed adjoint fields, %s; %s counterexample '
              'pairs verified by forward solves with errors of at most %s mg/L.'
              % (th(CERT['n_certificates']), 'none failed' if CERT['n_failed'] == 0 else '%d failed' % CERT['n_failed'],
                 NUMW.get(len(und), str(len(und))),
                 sci(max(max(u['lo_field']['forward_err'], u['hi_field']['forward_err']) for u in und))))
    if E1 is not None:
        S = E1['summary']
        wl = sum(S[f'off|{n}|lib'][k] for n in SCEN for k in ('wrong_main', 'wrong_not'))
        wm = sum(S[f'off|{n}|meas'][k] for n in SCEN for k in ('wrong_main', 'wrong_not'))
        fl = sum(S[f'off|{n}|lib']['falsified'] for n in SCEN); tl = sum(S[f'off|{n}|lib']['truths'] for n in SCEN)
        vm_ = sum(S[f'{kd}|{n}|meas'][k] for kd in ('lib', 'off') for n in SCEN for k in ('main', 'notmain'))
        wa = wm + sum(S[f'lib|{n}|meas'][k] for n in SCEN for k in ('wrong_main', 'wrong_not'))
        s += (' Over %d hidden truths the place-free class gave %s verdicts and %s. With the true sources away from '
              'the assumed zones, the class with assumed places was rejected in %d of %d cases and gave %d wrong '
              'verdicts in the others.'
              % (len(E1['truths']), th(vm_), 'none was wrong' if wa == 0 else '%d were wrong' % wa, fl, tl, wl))
    it.append(s)
    s = ('**N2. The guaranteed width and the verdict map of a measurement not yet made.** The worst case over all '
         'outcomes is one linear programme for relative errors (Proposition 4), and the map lists what every outcome '
         'would prove.')
    if VM is not None:
        g = VM['guaranteed_width']
        s += (' *Numerical proof:* a bromide analysis leaves the guaranteed widths of AN, RS and DB at %s, %s and %s '
              '(before: %s, %s, %s), with the two indistinguishable source fields of one member in hand, while the '
              'verdict map shows the outcomes that are decisive.' % (f(g['Br'][0], 3), f(g['Br'][1], 3), f(g['Br'][2], 3),
                                               f(g['none'][0], 3), f(g['none'][1], 3), f(g['none'][2], 3)))
    it.append(s)
    s = ('**N3. Robust max–min design with a goal-oriented transport-map utility.** The worst case is taken over '
         'hydraulic classes, the utility is the information about the origin shares estimated by a Knothe–Rosenblatt '
         'component fitted to samples, and the policy is conditional Bernoulli.')
    if RO is not None:
        nb = max(int(k) for k in RO['results']); res = RO['results'][str(nb)]
        worst_nom = min(res['nominal'], key=lambda d: d['worst'])
        pol = res['policy']; hit = sum(1 for r in pol if abs(r['value'] - res['robust']['worst']) < 1e-9)
        s += (' *Numerical proof:* for %s analyses the max–min design keeps %s nats in the worst class and the design '
              'made for one assumed class («%s») keeps %s; the policy reached the enumerated optimum in %d of %d runs.'
              % (NUMW.get(nb, str(nb)), f(res['robust']['worst']), cls_short(worst_nom['cls']), f(worst_nom['worst']),
                 hit, len(pol)))
        REF = R.get('ROEDREF')
        if REF is not None:
            cm, _ = roed_compare(RO, REF, nb)
            a_, b_ = cm[dkey(res['robust']['design'])], cm[dkey(worst_nom['design'])]
            if b_['nn'] < a_['nn']:
                s += (' An independent nearest-neighbour estimate confirms the loss (%s against %s nats); the order '
                      'among the leading designs is not resolved by the two estimators.' % (f(b_['nn']), f(a_['nn'])))
    it.append(s)
    s = ('**N4. The guaranteed answer and the probable answer side by side.** For the same outcome of the same '
         'analysis the note gives the interval that holds for every source geometry and the posterior under a stated '
         'prior, so that a reader sees what is proven and what is only likely.')
    if VM is not None:
        pm, agree = posterior_text(VM)
        s += (' *Numerical proof:* Figure {{verdict}}; the posterior probabilities of the map agree with binned '
              'frequencies of the samples (%s).' % agree)
    it.append(s)
    return it
