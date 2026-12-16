"""Helpers shared by the parts of the PROBIT-GO article text: number formats and references.

References: res/refs_probit.json holds Crossref records (fetch_refs_probit.py); FIX corrects fields that Crossref
stores badly (markup in titles, missing pages, book publishers); OTHER holds the works without a Crossref DOI.
In-text citations and the list follow the author-year style of Elsevier journals."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = json.load(open(os.path.join(HERE, 'res', 'refs_probit.json'), encoding='utf-8'))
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
    'kalman1960': dict(title='A new approach to linear filtering and prediction problems'),
    'tobin1958': dict(tail='Econometrica 26 (1), 24\u201336'),
    'keane1994': dict(tail='Econometrica 62 (1), 95\u2013116'),
    'rothenberg1971': dict(tail='Econometrica 39 (3), 577\u2013591'),
    'genz2009': dict(tail='Lecture Notes in Statistics 195. Springer, Berlin'),
    'saumard2014': dict(tail='Statistics Surveys 8, 45\u2013114'),
    'paster2007': dict(authors='Paster, A., Dagan, G.'),
    'arellano2006': dict(authors='Arellano-Valle, R.B., Azzalini, A.'),
    'schoniger2012': dict(authors='Schöniger, A., Nowak, W., Hendricks Franssen, H.-J.'),
    'zhou2011': dict(authors='Zhou, H., Gómez-Hernández, J.J., Hendricks Franssen, H.-J., Li, L.'),
    'shumway2002': dict(tail='Environmental Science and Technology 36 (15), 3345\u20133353'),
    'sampford1953': dict(title="Some inequalities on Mill's ratio and related functions"),
    'eftimi2023': dict(title='Hydrogeological aspects of the municipal water supply of Albania: situation and '
                             'problems'),
    'hajivassiliou1996': dict(title='Simulation of multivariate normal rectangle probabilities and their derivatives: '
                                    'theoretical and computational results'),
    'zeqiraj2026': dict(suffix='a'),
}
OTHER = {
    'code': dict(short='Zeqiraj', year='2026b',
                 text='Zeqiraj, D., 2026b. PROBIT-GO: exact assimilation of censored, classed and screen-averaged '
                      'chloride samples of the mixing zone of coastal aquifers (MATLAB code for this paper) '
                      '[software].',
                 url='https://github.com/dulianzeqiraj/probit-go'),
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
