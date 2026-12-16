"""Helpers shared by the parts of the PR-GO-OED article text: number formats and references.

References: res/refs_prgo.json holds Crossref records (fetch_refs_prgo.py); FIX corrects fields that Crossref
stores badly (markup in titles, missing pages, book publishers); OTHER holds the works without a Crossref DOI.
In-text citations and the list follow the author-year style of Elsevier journals."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = json.load(open(os.path.join(HERE, 'res', 'refs_prgo.json'), encoding='utf-8'))
MINUS = '−'


# ------------------------------------------------------------------------------------------------ numbers
def f(x, d=2):
    """Fixed decimals with a true minus sign."""
    return f'{x:.{d}f}'.replace('-', MINUS)


def g(x, d=3):
    """d significant digits, plain notation, true minus sign."""
    if x == 0:
        return '0'
    from math import floor, log10
    e = floor(log10(abs(x)))
    return f(x, max(d - 1 - e, 0))


def pc(x, d=1):
    """Fraction as a percentage."""
    return f(100 * x, d) + '%'


def sci(x, d=1):
    """Scientific notation as inline math, e.g. $3.8\\times 10^{-14}$; plain zero for zero."""
    if x == 0:
        return '0'
    from math import floor, log10
    e = floor(log10(abs(x)))
    m = x / 10 ** e
    if round(abs(m), d) >= 10:
        m /= 10
        e += 1
    if d == 0 and round(abs(m)) == 1:
        return f'${"-" if m < 0 else ""}10^{{{e}}}$'
    return f'${m:.{d}f}\\times 10^{{{e}}}$'


def sci_up(x):
    """Upper bound of |x| with one significant digit as inline math: 1.43e-12 gives $2\\times 10^{-12}$."""
    from math import ceil, floor, log10
    e = floor(log10(abs(x)))
    m = ceil(abs(x) / 10 ** e - 1e-9)
    if m >= 10:
        m, e = 1, e + 1
    return f'${m}\\times 10^{{{e}}}$'


def small(x, d=1, lim=1e-3):
    """Plain decimals for ordinary numbers, scientific notation below lim."""
    if x == 0:
        return '0'
    if abs(x) < lim:
        return sci(x, d)
    return g(x, 3)


def years(x):
    return f'{int(round(x))}'


def sig(x, n=2):
    """x rounded to n significant digits, written without exponent (340, 2600, 0.48)."""
    if x == 0:
        return '0'
    from math import floor, log10
    e = floor(log10(abs(x)))
    y = round(x, n - 1 - e)
    return f(y, max(n - 1 - e, 0))


def pow10(lg, d=0):
    """Power of ten as inline math from a base-10 logarithm, e.g. $10^{-88}$, or $10^{-2.4}$ with d = 1."""
    return f'$10^{{{lg:.{d}f}}}$' if d else f'$10^{{{int(round(lg))}}}$'


def rng(a, b, d=3, big=False):
    """Closed interval [a, b] with d decimals; with big, ends of 1000 or more in scientific notation."""
    def one(x):
        if big and abs(x) >= 1000:
            return sci(x, 0)
        if big and abs(x) >= 10:
            return f(x, 1)
        return f(x, d)
    return f'[{one(a)}, {one(b)}]'


def wlist(xs, conj='and'):
    xs = list(xs)
    if len(xs) <= 1:
        return ''.join(xs)
    return ', '.join(xs[:-1]) + f' {conj} ' + xs[-1]


# ------------------------------------------------------------------------------------------------ references
FIX = {
    'zeqiraj2026': dict(suffix='a'),
    'andrews2021': dict(title='A model of scientific communication'),
    'armstrong2018': dict(title='Optimal inference in a class of regression models'),
    'attia2025': dict(title='Robust A-optimal experimental design for sensor placement in Bayesian linear inverse '
                            'problems'),
    'bental2013': dict(title='Robust solutions of optimization problems affected by uncertain probabilities'),
    'berger1985': dict(title='Statistical Decision Theory and Bayesian Analysis, second ed', tail='Springer, New York'),
    'berger1994': dict(authors='Berger, J.O.', title='An overview of robust Bayesian analysis',
                       tail='Test 3 (1), 5\u2013124'),
    'boyd2004': dict(tail='Cambridge University Press, Cambridge'),
    'cenameri2016': dict(year=2016, title='Assessment of seawater intrusion in Fushe Kuqe aquifer, Albania',
                         tail='Bulletin of the Geological Society of Greece 50 (2), 665\u2013670'),
    'chaloner1984': dict(title='Optimal Bayesian experimental design for linear models'),
    'chaloner1995': dict(title='Bayesian experimental design: a review'),
    'chowdhary2026': dict(title='Robust optimal experimental design of infinite-dimensional Bayesian nonlinear '
                                'inverse problems'),
    'dasgupta1991': dict(title='Robust Bayesian experimental designs in normal linear models'),
    'dausman2010': dict(title='Quantifying data worth toward reducing predictive uncertainty'),
    'diggle2006': dict(title='Bayesian geostatistical design'),
    'donoho1994': dict(title='Statistical estimation and optimal recovery'),
    'eftimi2023': dict(title='Hydrogeological aspects of the municipal water supply of Albania: situation and '
                             'problems'),
    'eldar2004': dict(title='A competitive minimax approach to robust estimation of random parameters'),
    'elfving1952': dict(title='Optimum allocation in linear regression theory'),
    'enemark2019': dict(title='Hydrogeological conceptual model building and testing: a review'),
    'etzioni1993': dict(title="Optimal experimental design for another's analysis"),
    'freeze1990': dict(title='Hydrogeological decision analysis: 1. A framework'),
    'fuglstad2019': dict(title='Constructing priors that penalize the complexity of Gaussian random fields'),
    'gaffke1989': dict(title='Bayes, admissible, and minimax linear estimators in linear models with restricted '
                             'parameter space'),
    'goldstein2007': dict(tail='Wiley, Chichester'),
    'gong2021': dict(title="Judicious judgment meets unsettling updating: dilation, sure loss and Simpson's paradox"),
    'huan2024': dict(title='Optimal experimental design: formulations and computations'),
    'james1994': dict(title='When enough is enough: the worth of monitoring data in aquifer remediation design'),
    'joshi2009': dict(title='Sensor selection via convex optimization'),
    'kitanidis1986': dict(title='Parameter uncertainty in estimation of spatial functions: Bayesian analysis'),
    'kitanidis1995': dict(title='Quasi-linear geostatistical theory for inversing'),
    'linde2015': dict(title='Geological realism in hydrogeological and geophysical inverse modeling: a review'),
    'micchelli1977': dict(title='A survey of optimal recovery',
                          tail='In: Micchelli, C.A., Rivlin, T.J. (Eds.), Optimal Estimation in Approximation Theory. '
                               'Plenum Press, New York, pp. 1\u201354'),
    'nowak2010': dict(title='Bayesian geostatistical design: task-driven optimal site investigation when the '
                            'geostatistical model is uncertain'),
    'pham2016': dict(authors='Pham, H.V., Tsai, F.T.-C.'),
    'pukelsheim2006': dict(tail='SIAM, Philadelphia'),
    'rahimian2022': dict(title='Frameworks and results in distributionally robust optimization'),
    'rainforth2024': dict(title='Modern Bayesian experimental design'),
    'rojas2008': dict(title='Conceptual model uncertainty in groundwater modeling: combining generalized likelihood '
                            'uncertainty estimation and Bayesian model averaging'),
    'simpson2017': dict(title='Penalising model component complexity: a principled, practical approach to '
                              'constructing priors'),
    'sreekanth2014': dict(title='Design of an optimal compliance monitoring network and feedback information for '
                                'adaptive management of saltwater intrusion in coastal aquifers'),
    'sun2007b': dict(authors='Sun, N.-Z., Yeh, W.W.-G.'),
    'verdu1984': dict(authors='Verd\u00fa, S., Poor, H.V.', title='On minimax robustness: a general approach and '
                                                                 'applications'),
    'werner2013': dict(title='Seawater intrusion processes, investigation and management: recent advances and future '
                             'challenges'),
    'wu2023': dict(title='An offline-online decomposition method for efficient linear Bayesian goal-oriented optimal '
                         'experimental design: application to optimal sensor placement'),
    'zeqiraj2026': dict(suffix='a', title='Goal-oriented Bayesian experimental design for variable-density seawater '
                                          'intrusion: adjoint expected information gain for joint monitoring and '
                                          'managed-aquifer-recharge placement'),
}
OTHER = {
    'go2022': dict(short='Go and Isaac', year='2022',
                   text='Go, J., Isaac, T., 2022. Robust expected information gain for optimal Bayesian experimental '
                        'design using ambiguity sets. Proceedings of the 38th Conference on Uncertainty in Artificial '
                        'Intelligence, Proceedings of Machine Learning Research 180, 728\u2013737.',
                   url='https://proceedings.mlr.press/v180/go22a.html'),
    'code': dict(short='Zeqiraj', year='2026b',
                 text='Zeqiraj, D., 2026b. PR-GO-OED: goal-oriented monitoring design that is robust to the choice of '
                      'prior (MATLAB code for this paper) [software].',
                 url='https://github.com/dulianzeqiraj/swi-goal-oed/tree/main/experiments/prgo_oed'),
}
CITED = []


def _clean(t):
    t = re.sub(r'<[^>]+>', '', t or '')
    t = t.replace('&amp;', '&').replace('‐', '-').replace('‑', '-')
    return re.sub(r'\s+', ' ', t).strip().rstrip('.')


def _initials(given):
    parts = [p for p in re.split(r'[\s.]+', given.replace('-', ' -')) if p]
    out = ''
    for p in parts:
        out += ('-' + p[1] + '.') if p.startswith('-') and len(p) > 1 else (p[0] + '.')
    return out


def _family(a):
    fam = _clean(a['family'])
    if fam.isupper() and len(fam) > 2:
        fam = fam.title()
    if not a.get('given') and ' ' in fam:          # the whole name stored in one field
        fam = fam.split()[-1]
    return fam


def _authors(k):
    r = REFS[k]
    if 'authors' in FIX.get(k, {}):
        return FIX[k]['authors']
    out = []
    for a in r['authors']:
        fam = _family(a)
        ini = _initials(a.get('given', ''))
        out.append(f'{fam}, {ini}' if ini else fam)
    return ', '.join(out)


def _year(k):
    fx = FIX.get(k, {})
    return f"{fx.get('year', REFS[k]['year'])}{fx.get('suffix', '')}"


def _short(k):
    """Author part of an in-text citation."""
    if k in OTHER:
        return OTHER[k]['short']
    fx = FIX.get(k, {})
    if 'authors' in fx:
        fams = [x.split(',')[0].strip() for x in re.split(r'\.,\s+', fx['authors'].rstrip('.'))]
    else:
        fams = [_family(a) for a in REFS[k]['authors']]
    if len(fams) == 1:
        return fams[0]
    if len(fams) == 2:
        return f'{fams[0]} and {fams[1]}'
    return f'{fams[0]} et al.'


def _note(k):
    if k not in CITED:
        CITED.append(k)


def cite(*keys):
    """(Author, Year; Author and Author, Year; Author et al., Year)."""
    parts = []
    for k in keys:
        _note(k)
        y = OTHER[k]['year'] if k in OTHER else _year(k)
        parts.append(f'{_short(k)}, {y}')
    return '(' + '; '.join(parts) + ')'


def cite_t(k):
    """Author (Year), textual."""
    _note(k)
    y = OTHER[k]['year'] if k in OTHER else _year(k)
    return f'{_short(k)} ({y})'


def cite_in(*keys):
    """Author, Year; ... without the brackets (for use inside a bracket)."""
    return cite(*keys)[1:-1]


def ref_line(k):
    """(sort key, text, url) of one entry of the reference list."""
    if k in OTHER:
        o = OTHER[k]
        return o['text'].lower(), o['text'], o.get('url')
    r = REFS[k]
    fx = FIX.get(k, {})
    au, y = _authors(k), _year(k)
    title = fx.get('title', _clean(r['title']))
    if 'tail' in fx:
        tail = fx['tail']
    else:
        tail = _clean(r['journal']) or _clean(r.get('publisher') or '')
        if r.get('volume'):
            tail += f" {r['volume']}"
            if r.get('issue'):
                tail += f" ({str(r['issue']).replace('-', chr(0x2013))})"
        if r.get('page') and not re.fullmatch(r'\d{4}WR\d+', str(r['page'])):
            tail += f", {str(r['page']).replace('-', chr(0x2013))}"
    text = f'{au}, {y}. {title}. {tail}.'
    return text.lower(), text, 'https://doi.org/' + r['doi']


def all_refs(keys=None):
    """Entries of the reference list, sorted, for the given keys (default: every key cited so far)."""
    rows = sorted(ref_line(k) for k in (CITED if keys is None else keys))
    return [dict(text=t, url=u) for _, t, u in rows]


def cited_in(text):
    """Keys of the references whose in-text citation occurs in a text: the author part followed, within a few
    characters, by the year (forms 'Author, Year', 'Author (Year' and 'Author (Year, Year)')."""
    keys = []
    for k in CITED:
        short = _short(k)
        y = str(OTHER[k]['year'] if k in OTHER else _year(k))
        for m in re.finditer(re.escape(short), text):
            tail = text[m.end():m.end() + 24]
            if re.match(r'(?:,| \(|\s\()\s?(?:\d{4}[a-z]?, )*' + re.escape(y) + r'(?![0-9a-z])', tail):
                keys.append(k)
                break
    return keys
