"""Helpers shared by the parts of the RELIC-GO article text: number formats and references.

References: res/refs_relic.json holds Crossref records (fetch_refs_relic.py); FIX corrects fields that Crossref
stores badly (markup in titles, missing pages, book publishers); OTHER holds the works without a Crossref DOI.
In-text citations and the list follow the author-year style of Elsevier journals."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = json.load(open(os.path.join(HERE, 'res', 'refs_relic.json'), encoding='utf-8'))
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
    'vanduijn1992': dict(authors='van Duijn, C.J., Knabner, P.'),
    'appelo1994': dict(title='Cation and proton exchange, pH variations, and carbonate reactions in a freshening aquifer'),
    'kuang2015': dict(title='Numerical studies of vertical Cl−, δ2H and δ18O profiles in the '
                            'aquifer–aquitard system in the Pearl River Delta, China'),
    'jones1999': dict(tail='In: Bear, J., Cheng, A.H.-D., Sorek, S., Ouazar, D., Herrera, I. (Eds.), Seawater Intrusion in '
                           'Coastal Aquifers: Concepts, Methods and Practices. Springer, Dordrecht, pp. 51–71'),
    'vengosh2014': dict(title='Salinization and saline environments',
                        tail='In: Holland, H.D., Turekian, K.K. (Eds.), Treatise on Geochemistry, second ed., vol. 11. '
                             'Elsevier, Oxford, pp. 325–378'),
    'manski2003': dict(authors='Manski, C.F.', tail='Springer, New York'),
    'horowitz1995': dict(tail='Econometrica 63 (2), 281–302'),
    'marchuk1995': dict(tail='Springer, Dordrecht'),
    'berman1994': dict(tail='SIAM, Philadelphia'),
    'varga2000': dict(title='Matrix Iterative Analysis, second ed', tail='Springer, Berlin'),
    'seneta2006': dict(year=2006, title='Non-negative Matrices and Markov Chains, revised printing', tail='Springer, New York'),
    'lemmens2012': dict(tail='Cambridge University Press, Cambridge'),
    'protter1984': dict(tail='Springer, New York'),
    'hopf1963': dict(title='An inequality for positive linear integral operators',
                     tail='Journal of Mathematics and Mechanics 12 (5), 683–692'),
    'neyman1933': dict(title='On the problem of the most efficient tests of statistical hypotheses',
                       tail='Philosophical Transactions of the Royal Society of London, Series A 231, 289–337'),
    'eymard2000': dict(tail='In: Ciarlet, P.G., Lions, J.L. (Eds.), Handbook of Numerical Analysis, vol. 7. '
                            'North-Holland, Amsterdam, pp. 713–1018'),
    'cenameri2016': dict(year=2016, title='Assessment of seawater intrusion in Fushe Kuqe aquifer, Albania',
                         tail='Bulletin of the Geological Society of Greece 50 (2), 665–670'),
    'cenameri2018': dict(authors='Cenameri, S., Beqiraj, A.',
                         tail='Journal of Environmental Science and Engineering B 7 (9)'),
    'parkhurst2013': dict(tail='U.S. Geological Survey Techniques and Methods 6-A43, 497 pp'),
    'morris1967': dict(authors='Morris, D.A., Johnson, A.I.',
                       title='Summary of hydrologic and physical properties of rock and soil materials, as analyzed by '
                             'the hydrologic laboratory of the U.S. Geological Survey, 1948–60',
                       tail='U.S. Geological Survey Water-Supply Paper 1839-D, 42 pp'),
    'bethke2002': dict(tail='Geology 30 (2), 107–110'),
    'bolin1973': dict(authors='Bolin, B., Rodhe, H.'),
    'birkhoff1957': dict(title='Extensions of Jentzsch’s theorem'),
    'brouwer1911': dict(title='Über Abbildung von Mannigfaltigkeiten'),
    'collatz1942': dict(title='Einschließungssatz für die charakteristischen Zahlen von Matrizen'),
    'legal2013': dict(authors='Le Gal La Salle, C., Matray, J.-M., Bensenouci, F., Michelot, J.-L., Dauzères, A., '
                              'Wittebroodt, C., Frape, S., Shouakar-Stashe, O., Rebeix, R., Lancelot, J.',
                      title='Modeling Cl− concentration and δ37Cl profiles in porewater across a 250 m-thick indurated '
                            'argillite at the Tournemire URL (France)'),
    'rota1960': dict(authors='Rota, G.-C., Strang, W.G.'),
    'karp1972': dict(title='Reducibility among combinatorial problems',
                     tail='In: Miller, R.E., Thatcher, J.W. (Eds.), Complexity of Computer Computations. Plenum Press, '
                          'New York, pp. 85–103'),
    'jungers2009': dict(title='The Joint Spectral Radius: Theory and Applications',
                        tail='Lecture Notes in Control and Information Sciences 385. Springer, Berlin'),
    'ortega2000': dict(tail='Classics in Applied Mathematics 30. SIAM, Philadelphia'),
    'pope1978': dict(title='Cation exchange in chemical flooding: Part 1—Basic theory without dispersion',
                     tail='Society of Petroleum Engineers Journal 18 (6), 418–434'),
    'chvatal1979': dict(authors='Chvátal, V.', title='A greedy heuristic for the set-covering problem'),
    'blondel2009': dict(title='Polynomial-time computation of the joint spectral radius for some sets of nonnegative '
                              'matrices'),
    'nesterov2013': dict(title='Optimizing the spectral radius'),
    'gaines1953': dict(title='Adsorption studies on clay minerals. II. A formulation of the thermodynamics of '
                             'exchange adsorption'),    'beekman1991': dict(authors='Beekman, H.E., Appelo, C.A.J.'),
    'appelo1987': dict(title='Geochemical calculations and observations on salt water intrusions, I. A combined '
                             'geochemical/mixing cell model'),
    'charbeneau1988': dict(title='Multicomponent exchange and subsurface solute transport: Characteristics, coherence, '
                                 'and the Riemann problem'),
}
OTHER = {
    'carslaw1959': dict(short='Carslaw and Jaeger', year='1959',
                        text='Carslaw, H.S., Jaeger, J.C., 1959. Conduction of Heat in Solids, second ed. Clarendon '
                             'Press, Oxford.'),
    'garey1979': dict(short='Garey and Johnson', year='1979',
                      text='Garey, M.R., Johnson, D.S., 1979. Computers and Intractability: A Guide to the Theory of '
                           'NP-Completeness. W.H. Freeman, San Francisco.'),
    'crank1975': dict(short='Crank', year='1975',
                      text='Crank, J., 1975. The Mathematics of Diffusion, second ed. Clarendon Press, Oxford.'),
    'stuyfzand2008': dict(short='Stuyfzand', year='2008',
                          text='Stuyfzand, P.J., 2008. Base exchange indices as indicators of salinization or freshening '
                               'of (coastal) aquifers. In: Proceedings of the 20th Salt Water Intrusion Meeting, Naples, '
                               'Florida, USA, 23–27 June 2008, pp. 262–265.'),
    'jacks2013': dict(short='Jacks et al.', year='2013',
                      text='Jacks, G., Kumanova, X., Marku, S., 2013. Isotopic assessment of the recharge of a coastal '
                           'aquifer in N. Albania. Geophysical Research Abstracts 15, EGU2013-4586.'),
    'mathers1999': dict(short='Mathers et al.', year='1999',
                        text='Mathers, S., Brew, D.S., Arthurton, R.S., 1999. Rapid Holocene evolution and neotectonics '
                             'of the Albanian Adriatic coastline. Journal of Coastal Research 15 (2), 345–354.'),
    'uncu2011': dict(short='Uncu', year='2011',
                     text='Uncu, L., 2011. Holozäner Landschaftswandel im Umland von Lezha: Ein Beitrag zur '
                          'Paläogeographie der Küsten Albaniens und zur Geoarchäologie des antiken Lissos. '
                          'Doctoral dissertation, Philipps-Universität Marburg.',
                     url='https://doi.org/10.17192/z2011.0100'),
    'balla2015': dict(short='Balla', year='2015',
                      text='Balla, A., 2015. Evolucioni morfotektonik dhe morfologjik i zonës bregdetare '
                           'Shëngjin–Vlorë [Morphotectonic and morphological evolution of the coastal zone '
                           'Shëngjin–Vlorë]. Doctoral dissertation, University of Tirana (in Albanian).'),
    'code': dict(short='Zeqiraj', year='2026b',
                 text='Zeqiraj, D., 2026b. RELIC-GO, Paper I: marker identities and a sodium sign rule for the origin '
                      'of chloride in coastal aquifers. MATLAB code and data, folder Paper_I of the repository '
                      'relic-go [software].',
                 url='https://github.com/dulianzeqiraj/relic-go/tree/main/Paper_I'),
    'paper1': dict(short='Zeqiraj', year='submitted', not_after='and ',
                   text='Zeqiraj, D., submitted. Is it modern seawater? Marker identities and a sodium sign rule for '
                        'chloride in coastal aquifers, with application to the Fushë-Kuqe aquifer, Albania. Advances '
                        'in Water Resources.'),
    'paper2': dict(short='Beqiraj and Zeqiraj', year='submitted',
                   text='Beqiraj, A., Zeqiraj, D., submitted. How long can relic seawater feed a coastal well? Survival '
                        'caps, clay release and border certificates, with application to the Fushë-Kuqe aquifer, '
                        'Albania. Journal of Hydrology.'),
}
# the code of Paper II: the same repository, its own folder and its own entry in the list of Paper II
CODE_II = dict(text='Zeqiraj, D., 2026b. RELIC-GO, Paper II: survival caps, clay release and border certificates for '
                    'relic seawater in coastal aquifers. MATLAB code and data, folder Paper_II of the repository '
                    'relic-go [software].',
               url='https://github.com/dulianzeqiraj/relic-go/tree/main/Paper_II')
OTHER['chloride'] = dict(short='Zeqiraj', year='in preparation',
                         text='Zeqiraj, D., in preparation. From sparse hydrochemistry to decision-relevant information: '
                              'probabilistic chloride mapping and goal-oriented monitoring design for seawater intrusion '
                              'in the Fushë-Kuqe coastal aquifer, Albania. Manuscript.')
FIX['zeqiraj2026'] = dict(suffix='a')
FIX['appelo2005'] = dict(year=2005, title='Geochemistry, Groundwater and Pollution, second ed', tail='A.A. Balkema, Leiden')
FIX['edmunds2001'] = dict(tail='In: Edmunds, W.M., Milne, C.J. (Eds.), Palaeowaters in Coastal Europe: Evolution of '
                               'Groundwater since the Late Pleistocene. Geological Society, London, Special Publications '
                               '189, pp. 1–16')
CITED = []
COMPANION = ('paper1', 'paper2')               # the companion papers, cited by name in the text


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
        if r.get('page'):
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
    for k in CITED + [c for c in COMPANION if c not in CITED]:
        short = _short(k)
        y = str(OTHER[k]['year'] if k in OTHER else _year(k))
        for m in re.finditer(re.escape(short), text):
            if k in OTHER and 'not_after' in OTHER[k] and text[:m.start()].endswith(OTHER[k]['not_after']):
                continue
            tail = text[m.end():m.end() + 24]
            if re.match(r'(?:,| \(|\s\()\s?(?:\d{4}[a-z]?, )*' + re.escape(y) + r'(?![0-9a-z])', tail):
                keys.append(k)
                break
    return keys
