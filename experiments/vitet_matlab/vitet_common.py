"""Helpers shared by the parts of the VITET-GO article text: number formats and references.

References: res/refs_vitet.json holds Crossref records (fetch_refs_vitet.py); FIX corrects fields that Crossref
stores badly (markup in titles, missing pages, book publishers); OTHER holds the works without a Crossref DOI.
In-text citations and the list follow the author-year style of Elsevier journals."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = json.load(open(os.path.join(HERE, 'res', 'refs_vitet.json'), encoding='utf-8'))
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


def thou(x):
    """A whole number; from 10 000 on, groups of three digits separated by a no-break space (SI style)."""
    s = f'{x:.0f}'.replace('-', MINUS)
    if abs(x) < 9999.5:
        return s
    return f'{x:,.0f}'.replace(',', '\u00a0').replace('-', MINUS)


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
    'konda2003': dict(title='On actor-critic algorithms'),
    'werbos1990': dict(title='Backpropagation through time: what it does and how to do it'),
    'dabney2018': dict(tail='Proceedings of the AAAI Conference on Artificial Intelligence 32 (1), 2892\u20132901'),
    'mei2018': dict(tail='Proceedings of the National Academy of Sciences 115 (33), E7665\u2013E7671'),
    'borkar2023': dict(tail='Texts and Readings in Mathematics 48, second edition. Hindustan Book Agency and '
                            'Springer, Singapore'),
    'vandervaart1998': dict(authors='van der Vaart, A.W.', tail='Cambridge University Press, Cambridge'),
    'lecam2000': dict(authors='Le Cam, L., Yang, G.L.', tail='Springer Series in Statistics, second edition. '
                                                            'Springer, New York'),
    'levin2017': dict(tail='Second edition. American Mathematical Society, Providence'),
    'karimi2016': dict(tail='Machine Learning and Knowledge Discovery in Databases (ECML PKDD 2016), Lecture Notes '
                            'in Computer Science 9851. Springer, Cham, pp. 795\u2013811'),
    'zhang2025': dict(tail='Journal of the ACM 72 (3), 3733592'),
    'smith1968': dict(title='Matrix equation XA + BX = C'),
    'isserlis1918': dict(authors='Isserlis, L.', title='On a formula for the product-moment coefficient of any order of a '
                                                     'normal frequency distribution in any number of variables'),
    'plackett1954': dict(authors='Plackett, R.L.', title='A reduction formula for normal multivariate integrals'),
    'magnus1978': dict(title='The moments of products of quadratic forms in normal variables'),
    'azar2013': dict(authors='Gheshlaghi Azar, M., Munos, R., Kappen, H.J.'),
    'youla1976': dict(title='Modern Wiener\u2013Hopf design of optimal controllers \u2013 Part II: the multivariable '
                            'case'),
    'kalman1960': dict(title='A new approach to linear filtering and prediction problems'),
    'chapman2005': dict(tail='Water Resources Research 41 (12), W12411'),
    'haggerty1995': dict(title='Multiple-rate mass transfer for modeling diffusion and surface reactions in media '
                               'with pore-scale heterogeneity'),
    'boyan2002': dict(title='Technical update: least-squares temporal difference learning'),
    'lin2006': dict(title='Convergence analysis of structure-preserving doubling algorithms for Riccati-type matrix '
                          'equations'),
}
OTHER = {
    'code': dict(short='Zeqiraj', year='2026',
                 text='Zeqiraj, D., 2026. VITET-GO: exact limits on learning to control seawater intrusion from '
                      'operating records (MATLAB code for this paper) [software].',
                 url='https://github.com/dulianzeqiraj/vitet-go'),
}
CITED = []


KEEP = {'Markov', 'Gaussian', 'Riccati', 'Bahadur', 'Wiener', 'Hopf', 'Lyapunov', 'Albania', 'LQG', 'LQR', 'ARMA',
        'PAC', 'MDP', 'Q-Learning', 'Q-learning', 'Monte', 'Carlo', 'Bellman', 'AAAI', 'IEEE', 'XA', 'BX', 'C',
        'Markovian', 'Polyak-Łojasiewicz'}


def sentence_case(t):
    """Title Case of some Crossref records to the sentence case of the reference list (proper names kept)."""
    words = t.split(' ')
    out = []
    for i, w in enumerate(words):
        core = w.strip('():,;')
        first = i == 0 or out[-1].endswith(':') or out[-1].endswith('?')
        if core in KEEP:
            out.append(w.replace('Q-Learning', 'Q-learning'))
        elif first:
            out.append(w[:1].upper() + w[1:] if w else w)
        elif core[:1].isupper() and core[1:].islower():
            out.append(w.replace(core, core.lower()))
        elif '-' in core and all(p[:1].isupper() and p[1:].islower() for p in core.split('-') if p):
            out.append(w.replace(core, core.lower()))
        else:
            out.append(w)
    return ' '.join(out)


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
    title = fx.get('title', sentence_case(_clean(r['title'])))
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
    for k in CITED:
        short = _short(k)
        y = str(OTHER[k]['year'] if k in OTHER else _year(k))
        for m in re.finditer(re.escape(short), text):
            tail = text[m.end():m.end() + 24]
            if re.match(r'(?:,| \(|\s\()\s?(?:\d{4}[a-z]?, )*' + re.escape(y) + r'(?![0-9a-z])', tail):
                keys.append(k)
                break
    return keys


# two works of Li et al. of 2024: suffixes in the order of the reference list
FIX.setdefault('li2024q', {})['suffix'] = 'a'
FIX.setdefault('li2024model', {})['suffix'] = 'b'
