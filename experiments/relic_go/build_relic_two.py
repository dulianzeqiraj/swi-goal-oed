"""Builds the two RELIC-GO articles as Word files with native Word mathematics (OMML).

usage: python build_relic_two.py OUT_DIR [--report]

Article I (markers: is the chloride modern seawater?) and Article II (survival and certificates: can it be a relic?)
are assembled by text_relic_two.py from the blocks of text_relic.py. Each article numbers its own sections,
statements, equations, figures and tables. A reference to an item that lies in the other article is written with
that article's number and the words 'of Paper I' or 'of Paper II'. --report lists every such reference.

The page layout, the tables and the equations are those of build_relic_doc.py."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_relic_doc as bd  # noqa: E402
import relic_common as rc  # noqa: E402
from relic_common import cited_in  # noqa: E402
import text_relic_two  # noqa: E402
try:                                      # revised text of Paper I, with values of the field site (not in the repository)
    import text_relic_two_rev as REV  # noqa: E402
except ImportError:
    REV = None

MARK = ''                                   # follows a number that belongs to the other article
OTHER = ('Paper II', 'Paper I')                 # how each article names the other one
KEYS_RE = re.compile(r'\s*<<\w+>>')
MISSING = []                                      # sections cited but in neither article
bd.HEADING_COLOR = '2F5496'                       # blue headings, set by direct formatting (no collapse arrow)


def renumber(BL):
    """Numbers the headings in order; a heading may carry several labels <<key>>. Returns the blocks and the map
    from old section numbers and labels to new numbers."""
    out, smap, n1, n2 = [], {}, 0, 0
    for b in BL:
        if b[0] not in ('h', 'h2'):
            out.append(b)
            continue
        keys = re.findall(r'<<\w+>>', b[1])
        m = bd.HEAD_RE.match(KEYS_RE.sub('', b[1]))
        if not m:
            assert not keys, b[1]
            out.append(b)
            continue
        if b[0] == 'h':
            n1, n2 = n1 + 1, 0
            new = f'{n1}'
        else:
            assert n1 > 0, b[1]
            n2 += 1
            new = f'{n1}.{n2}'
        old = m.group(1)
        if not old.startswith('#'):
            assert old not in smap, 'section number used twice: ' + old
            smap[old] = new
        for k in keys:
            assert k not in smap, 'label used twice: ' + k
            smap[k] = new
        out.append((b[0], f'{new}. {m.group(2)}'))
    return out, smap


def relabel(text, own, other):
    """Sections and statements: old numbers to the numbers of this article, or of the other one with MARK."""
    sec_o, st_o = own
    sec_x, st_x = other

    def num(n):
        k = n.group(0)
        if k in sec_o:
            return sec_o[k]
        if k in sec_x:
            return sec_x[k] + MARK
        MISSING.append(k)
        return '??' + k

    def sec(m):
        return m.group(1) + ' ' + re.sub(r'\d+(?:\.\d+)?', num, m.group(2))

    def stmt(m):
        word = m.group(1)
        kind = 'Corollary' if word.startswith('Corollar') else word.rstrip('s')

        def one(n):
            key = (kind, int(n.group(0)))
            if key in st_o:
                return st_o[key]
            return st_x[key] + MARK
        return word + ' ' + re.sub(r'\d+', one, m.group(2))

    def key(m):
        k = m.group(0)
        if k not in sec_o and k not in sec_x:
            MISSING.append(k)
            return '??' + k[2:-2]
        return sec_o[k] if k in sec_o else sec_x[k] + MARK

    text = bd.STMT_RE.sub(stmt, bd.SEC_RE.sub(sec, text))
    return re.sub(r'<<\w+>>', key, text)


def cross_numbers(text, nums_o, nums_x):
    """Equations [[key]] and figures or tables {{key}} of the other article are written out with MARK."""
    def eq(m):
        k = m.group(1)
        return m.group(0) if k in nums_o else f'({nums_x[k]}){MARK}'

    def ft(m):
        k = m.group(1)
        return m.group(0) if '#' + k in nums_o else nums_x['#' + k] + MARK
    return re.sub(r'\{\{(\w+)\}\}', ft, re.sub(r'\[\[(\w+)\]\]', eq, text))


def finish(text, a):
    """A panel letter goes before the words, and 'Tables 8 and 9' of the other article takes them once. The
    other article is named Paper I or Paper II, as the introduction announces."""
    text = re.sub(MARK + r'([a-z]\b|\([a-z]\))', r'\1' + MARK, text)
    word = r'(?:(?:Theorem|Proposition|Corollary|Lemma|Section|Table|Fig\.)s? )?'
    text = re.sub(r'(\d+)' + MARK + r'( and | to |, )(?=' + word + r'\d+(?:\.\d+)?[a-z]?' + MARK + ')', r'\1\2',
                  text)
    other = OTHER[a]
    text = text.replace(MARK, ' of ' + other).replace('(companion paper)', f'({other})')
    return text.replace('the companion paper', other).replace('The companion paper', other)


def prepare(arts):
    """Numbered headings, statement maps and float numbers of both articles, then the rewritten texts."""
    maps, nums = [], []
    for BL in arts:
        BL2, smap = renumber(BL)
        maps.append((smap, bd.statement_map(BL2, [])))
        nums.append(bd.number_blocks(BL2)[0])
    out, report = [], []
    for a, BL in enumerate(arts):
        o = 1 - a
        BL2, _ = renumber(BL)

        def fn(t, a=a, o=o):
            t = relabel(t, maps[a], maps[o])
            t = cross_numbers(t, nums[a], nums[o])
            for m in re.finditer(MARK, t):
                report.append((a, t[max(0, m.start() - 70):m.start()] + '[*]' + t[m.end():m.end() + 30]))
            return finish(t, a)
        out.append([bd.map_text(b, fn) for b in BL2])
    return out, nums, maps, report


def lone_year(BL, keys):
    """Zeqiraj (2026a) and Zeqiraj (2026b) carry their letters only in a paper that cites both. A paper that cites
    one of them gets the year without the letter, in the text and in the list. Returns the blocks and a function
    that restores the shared entries of the list."""
    a, b = 'zeqiraj2026' in keys, 'code' in keys
    if a == b:
        return BL, lambda: None
    year = '2026b' if b else '2026a'
    pat = re.compile(r'(Zeqiraj,? \(?)' + year + r'\b')
    BL = [(x[0],) + tuple(pat.sub(r'\g<1>2026', y) if isinstance(y, str) else y for y in x[1:]) for x in BL]
    saved = dict(rc.OTHER['code']), dict(rc.FIX['zeqiraj2026'])
    if b:
        rc.OTHER['code'].update(year='2026', text=rc.OTHER['code']['text'].replace('2026b', '2026', 1))
    else:
        rc.FIX['zeqiraj2026'].pop('suffix')

    def restore():
        rc.OTHER['code'], rc.FIX['zeqiraj2026'] = saved
    return BL, restore


def main(outdir, report_only=False):
    arts, info = text_relic_two.articles()
    if REV:
        arts = REV.before(arts)
    docs, nums, maps, report = prepare(arts)
    if REV:
        docs = REV.after(docs)
    if report_only:
        for a, r in report:
            print('I ' if a == 0 else 'II', '|', r.replace('\n', ' '))
        print(len(report), 'references to the companion paper')
        print('missing:', MISSING)
    os.makedirs(outdir, exist_ok=True)
    for a, BL in enumerate(docs):
        BL = bd.place_floats(BL, info['later'][a])
        numbers, n_eq, n_fig, n_tab = bd.number_blocks(BL)
        used = [b[1] for b in BL if b[0] == 'img']
        figs = {k: os.path.join(HERE, 'figs', bd.FIGS[k]) for k in used}
        text = bd.all_text(BL)
        assert 'Supplementary' not in text, 'a reference to the old supplement is left'
        for t in (text,):
            assert not re.search(r'\b(?:Section|Theorem|Proposition|Corollary|Lemma)s? #', t)
        keys = cited_in(text)
        code = dict(rc.OTHER['code'])
        if a == 1:                                             # Paper II cites its own folder of the repository
            rc.OTHER['code'].update(rc.CODE_II)
        BL, restore = lone_year(BL, keys)
        assert cited_in(bd.all_text(BL)) == keys
        props = dict(author=re.sub(r'\^\{[^}]*\}', '', next(b[1] for b in BL if b[0] == 'authors')),
                     title=next(b[1] for b in BL if b[0] == 'title'),
                     keywords=next(b[1] for b in BL if b[0] == 'kw').split(':', 1)[1].strip())
        out = os.path.join(outdir, info['files'][a])
        nf = bd.write_doc(BL, numbers, figs, out, keys, props)
        abstract = next(b[1] for i, b in enumerate(BL) if b[0] == 'p' and BL[i - 1][1] == 'Abstract')
        restore()
        rc.OTHER['code'] = code
        print('saved', out, '|', n_eq, 'numbered equations,', nf, 'formulas |', n_fig, 'figures |', n_tab,
              'tables |', len(keys), 'references | abstract of', len(abstract.split()), 'words')


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    main(args[0] if args else os.path.join(HERE, 'out_two'), '--report' in sys.argv)
