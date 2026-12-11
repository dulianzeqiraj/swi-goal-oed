"""Builds the PROBIT-GO article as a Word file: every formula is native Word mathematics (OMML), pages are
numbered, the line spacing is single, references follow the author-year style.

usage: python build_probit_doc.py [OUT.docx] [--supp SUPP.docx] [--reading] [--line-numbers] [--spacing X]

The article and its Supplementary Material are built together. A block ('dest', 'S') sends the blocks that follow
to the supplement and ('dest', 'M') back to the article. Each document numbers its sections, equations, figures
and tables on its own, the supplement with the prefix S, and references between the two are resolved. Statements
that move to the supplement are renamed (Proposition S1, ...) and those of the article renumbered in order; the
text is rewritten to match. A new heading ('#. Title' or '#.#. Title') may end with a label <<key>>, and the text
cites that section as Section <<key>>. Without --supp the supplement is written next to OUT as
OUT_supplementary.docx.

--line-numbers numbers the lines continuously and --spacing sets the line spacing of the text (for instance
1.5 or 2), for journals that ask for them.

--reading writes a variant that is meant only for making a PDF with ../word_tools/omml_render.py, where formulas
become pictures and cannot break across lines: long inline formulas are cut at their top-level relation signs.
The Word file for submission is built without the flag and keeps every formula whole.

Text: text_probit.py (parts text_probit_a.py to text_probit_e.py and the field module); numbers: res/probit_go.json
(pb_collect.m) and res_fk/probit_fk.json (pb_exp_fk.m); references: res/refs_probit.json (Crossref records,
fetch_refs_probit.py); figures: figs/pb_fig*.png (pb_figs.m). Without the field module and the field results,
which are not in the repository, the field section is left out.
Needs python-docx, lxml and pandoc (through tools/omml.py)."""
import json
import os
import re
import sys
import tempfile

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, 'tools'))
import build_sota  # noqa: E402
from build_sota import run, para, link  # noqa: E402
import omml  # noqa: E402
from word_helpers import Eqs, numref, mrich, no_borders, fixed_widths  # noqa: E402
from text_probit import blocks, all_refs  # noqa: E402
from probit_common import cited_in, CITED  # noqa: E402

build_sota.FONT = 'Times New Roman'
FIGS = dict(fexact='pb_fig1_exact.png', fscreen='pb_fig2_screen.png', fwindow='pb_fig3_window.png',
            fworth='pb_fig4_worth.png', fdrop='pb_fig5_drop.png', fevid='pb_fig6_evidence.png',
            ffilter='pb_fig7_filter.png', fcompare='pb_fig8_compare.png', fkpost='pb_fig9_fk_post.png',
            fkdesign='pb_fig10_fk_design.png', fexample='pb_fig11_example.png')
TAB_RE = re.compile(r'Table \{\{(\w+)\}\}')
LABEL_RE = re.compile(r'((?:Fig\.|Table) S?\d+\.) ')
MARKUP_RE = re.compile(r'\$[^$]*\$|\*\*|==|\[\[\w+\]\]|\{\{\w+\}\}')
REL_RE = re.compile(r'\\(?:le|ge|to|approx|subseteq|in|ne|lesssim|ll|gg)(?![A-Za-z])')
CMD_RE = re.compile(r'\\([A-Za-z]+|.)')
READING = False                                # set by --reading
LINE_NUMBERS = False                           # set by --line-numbers
LINE_SPACING = 1.0                             # set by --spacing
EQ_PT = 12                                     # size of the numbered equations and of their numbers
EQ_GAP = (12, 18)                              # space above and below a display equation (pt): one empty line
EQ_LINE_GAP = 12                               # space between the lines of an equation set on two lines (pt)
FIG_WIDTH = 16.5                               # a figure of full width spans the text (cm): type of 10 pt prints at 8.7 pt
# Floats of the article placed n paragraphs after the text that cites them, so that no page is left half empty
# (page breaks checked in the PDF).
LATER = {}
LATER_S = {}         # the same for the supplement
HEAD_RE = re.compile(r'^(\d+(?:\.\d+)?|#(?:\.#)?)\. (.*)$', re.S)
SEC_RE = re.compile(r'\b(Sections?) (\d+(?:\.\d+)?(?:(?:, | and | to | or |\u2013)\d+(?:\.\d+)?)*)(?![\d.]*\d)')
STMT_RE = re.compile(r'\b(Theorems?|Propositions?|Corollar(?:y|ies)|Lemmas?) '
                     r'(\d+(?:\([a-z]\))*(?:(?:, | and | to | or |\u2013)\d+(?:\([a-z]\))*)*)')
KEY_RE = re.compile(r'<<\w+>>')                    # label of a new heading, cited in the text as Section <<key>>
LABEL_STMT_RE = re.compile(r'^(Lemma|Theorem|Proposition|Corollary) (\d+)\b')


# ------------------------------------------------------------------------------------------------ inline formulas
def display_eq(doc, E, tex, number):
    """Numbered display equation: formula centred, number at the right margin, both at EQ_PT points."""
    t = doc.add_table(rows=1, cols=2)
    no_borders(t); fixed_widths(t, [15.4, 1.6])
    c0, c1 = t.rows[0].cells
    for c in (c0, c1):
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    lines = tex if isinstance(tex, (list, tuple)) else [tex]
    for k, line in enumerate(lines):
        p = c0.paragraphs[0] if k == 0 else c0.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(EQ_GAP[0] if k == 0 else 0)
        p.paragraph_format.space_after = Pt(EQ_GAP[1] if k == len(lines) - 1 else EQ_LINE_GAP)
        run(p, E.add(line, True, size=int(2 * EQ_PT)), size=EQ_PT)
    q = c1.paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    if number is not None:
        run(q, f'({number})', size=EQ_PT)
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))


def visible_len(tex):
    """Rough number of printed symbols of a TeX string."""
    t = re.sub(r'\\(?:mathbf|boldsymbol|mathrm|mathcal|text|bar|overline|tilde|left|right|prime|top)(?![A-Za-z])', '', tex)
    t = re.sub(r'\\[,;:! ]|\\q?quad(?![A-Za-z])', ' ', t)
    t = CMD_RE.sub('x', t)
    return len(re.sub(r'[{}^_\s]', '', t))


def _cuts(tex, signs):
    """Positions in a TeX string where it may be cut: after a top-level relation sign (signs 'rel') or before a
    top-level plus or minus that is a binary operator (signs 'op')."""
    cuts, depth, i, prev = [], 0, 0, ''
    while i < len(tex):
        ch = tex[i]
        if ch == '\\':
            m = CMD_RE.match(tex, i)
            name = m.group(1)
            if name in ('left', '{'):
                depth += 1
            elif name in ('right', '}'):
                depth = max(depth - 1, 0)
            elif depth == 0 and signs == 'rel' and REL_RE.fullmatch(m.group(0)):
                cuts.append(m.end())
            prev = 'rel' if REL_RE.fullmatch(m.group(0)) or name in ('left', 'cdot', 'times') else 'sym'
            i = m.end()
            continue
        if ch in '{([':
            depth += 1
        elif ch in '})]':
            depth = max(depth - 1, 0)
        elif depth == 0 and ch in '=<>' and signs == 'rel':
            cuts.append(i + 1)
        elif depth == 0 and ch in '+-' and signs == 'op' and prev == 'sym':
            cuts.append(i)
        if not ch.isspace():
            prev = 'rel' if ch in '=<>+-([{^_,' else 'sym'
        i += 1
    return cuts


def _cut(tex, cuts):
    parts, last = [], 0
    for c in cuts:
        if tex[last:c].strip() and tex[c:].strip():
            parts.append(tex[last:c]); last = c
    return parts + [tex[last:]]


def split_inline(tex, limit=18, piece=14):
    """Cuts a long inline formula after its top-level relation signs, and parts that are still long before their
    top-level plus and minus signs; every part becomes a formula of its own."""
    if visible_len(tex) <= limit:
        return [tex]
    parts = []
    for q in _cut(tex, _cuts(tex, 'rel')):
        parts += _cut(q, _cuts(q, 'op')) if visible_len(q) > limit else [q]
    merged = [parts[0]]
    for q in parts[1:]:                                     # short neighbours stay together
        if visible_len(merged[-1] + q) <= piece or visible_len(q) <= 2:
            merged[-1] += q
        else:
            merged.append(q)
    return merged


def prep(text):
    """Punctuation that touches an inline formula is set inside the formula, so that no line can begin with it;
    in the reading variant long inline formulas are cut at their relation signs."""
    seg = text.split('$')
    if len(seg) % 2 == 0:
        sys.exit('unbalanced $ in: ' + text[:80])
    for i in range(1, len(seg), 2):
        parts = split_inline(seg[i]) if READING else [seg[i]]
        after = seg[i + 1]
        k = len(after) - len(after.lstrip(',.;)'))
        if k:
            parts[-1] += after[:k]; seg[i + 1] = after[k:]
        if seg[i - 1].endswith('('):
            parts[0] = '(' + parts[0]; seg[i - 1] = seg[i - 1][:-1]
        seg[i] = '$ $'.join(parts)
    return '$'.join(seg)


def mtext(p, text, E, size, numbers=None, bold=False, italic=False):
    mrich(p, prep(text), E, size=size, numbers=numbers, bold=bold, italic=italic)


# ------------------------------------------------------------------------------------------------ page furniture
def number_blocks(BL, prefix='', numbers=None):
    """Numbers of the equations (key), figures and tables ('#' + key), in the order of appearance; the
    supplement numbers with the prefix S into the same dictionary, so that references cross between the two."""
    numbers = {} if numbers is None else numbers
    n_eq, n_fig, n_tab = 0, 0, 0
    for b in BL:
        if b[0] == 'eq':
            n_eq += 1
            assert b[1] not in numbers, f'equation key {b[1]} used twice'
            numbers[b[1]] = f'{prefix}{n_eq}'
        elif b[0] == 'img':
            n_fig += 1
            assert '#' + b[1] not in numbers, f'figure key {b[1]} clashes'
            numbers['#' + b[1]] = f'{prefix}{n_fig}'
        elif b[0] == 'cap' and TAB_RE.match(b[1]):
            n_tab += 1
            key = TAB_RE.match(b[1]).group(1)
            assert '#' + key not in numbers, f'table key {key} clashes'
            numbers['#' + key] = f'{prefix}{n_tab}'
    return numbers, n_eq, n_fig, n_tab


# ------------------------------------------------------------------------------------------------ two documents
def split_blocks(BL):
    """Blocks of the article and of the supplement, as directed by the ('dest', 'M' or 'S') blocks."""
    M, S, cur = [], [], 'M'
    for b in BL:
        if b[0] == 'dest':
            assert b[1] in ('M', 'S'), b
            cur = b[1]
        else:
            (M if cur == 'M' else S).append(b)
    return M, S


def renumber_headings(BL, prefix):
    """Numbers the headings of one document in order ('#. Title' and '#.#. Title' are new headings) and returns
    the map from the numbers that the headings carried before to the new ones."""
    out, smap, n1, n2 = [], {}, 0, 0
    for b in BL:
        m = HEAD_RE.match(b[1]) if b[0] in ('h', 'h2') else None
        key = None
        if m and KEY_RE.search(m.group(2)):                    # a label that the text cites as <<key>>
            key = KEY_RE.search(m.group(2)).group(0)
            m = HEAD_RE.match(b[1].replace(' ' + key, ''))
        if m:
            if b[0] == 'h':
                n1, n2 = n1 + 1, 0
                new = f'{prefix}{n1}'
            else:
                assert n1 > 0, 'subsection before the first section: ' + b[1]
                n2 += 1
                new = f'{prefix}{n1}.{n2}'
            if not m.group(1).startswith('#'):
                assert m.group(1) not in smap, 'section number used twice: ' + m.group(1)
                smap[m.group(1)] = new
            else:                                              # the text may cite a numbered heading by its number;
                smap.setdefault(new, new)                     # the field section follows Section 8 and moves none
            if key:
                assert key not in smap, 'label used twice: ' + key
                smap[key] = new
            b = (b[0], f'{new}. {m.group(2)}')
        out.append(b)
    return out, smap


def statement_map(M, S):
    """(kind, old number) -> new label: statements of the article in order, those of the supplement S1, S2, ..."""
    smap = {}
    for BL, prefix in ((M, ''), (S, 'S')):
        count = {}
        for b in BL:
            m = LABEL_STMT_RE.match(b[1]) if b[0] == 'stmt' and b[1] else None
            if m:
                kind, old = m.group(1), int(m.group(2))
                count[kind] = count.get(kind, 0) + 1
                assert (kind, old) not in smap, f'{kind} {old} stated twice'
                smap[(kind, old)] = f'{prefix}{count[kind]}'
    return smap


def map_text(b, fn):
    """Applies a rewriting of the text to every text field of a block."""
    k = b[0]
    if k in ('p', 'b', 'proof', 'cap', 'kw'):
        return (k, fn(b[1])) + tuple(b[2:])
    if k in ('h', 'h2'):                                        # a heading may name a statement
        return (k, fn(b[1]))
    if k == 'stmt':
        return (k, fn(b[1]), fn(b[2]))
    if k == 'table':
        return (k, [fn(x) for x in b[1]], [[fn(x) for x in r_] for r_ in b[2]]) + tuple(b[3:])
    return b


UNRESOLVED = set()                                    # section numbers cited but not found


def relabel(text, secmap, stmap):
    """Rewrites the references to sections and to statements of a text with the maps of the two documents."""
    def num(n):
        if n.group(0) not in secmap:                          # a section of a module that is absent (the field)
            UNRESOLVED.add(n.group(0))
        return secmap.get(n.group(0), n.group(0))

    def sec(m):
        return m.group(1) + ' ' + re.sub(r'\d+(?:\.\d+)?', num, m.group(2))

    def stmt(m):
        word = m.group(1)
        kind = 'Corollary' if word.startswith('Corollar') else word.rstrip('s')
        return word + ' ' + re.sub(r'\d+', lambda n: stmap[(kind, int(n.group(0)))], m.group(2))
    text = SEC_RE.sub(sec, text)                              # literal numbers first, then the labels <<key>>
    text = KEY_RE.sub(lambda m: secmap[m.group(0)], text)
    return STMT_RE.sub(stmt, text)


def place_floats(BL, later):
    """Moves a figure (picture and caption) or a table (caption and table) of one document past the next n
    paragraphs, so that a float that does not fit at the foot of a page leaves no half-empty page before it."""
    out = list(BL)
    for key, n in later.items():
        i = next((j for j, b in enumerate(out) if b[0] == 'cap' and '{{' + key + '}}' in b[1]), None)
        if i is None:
            continue
        s = i - 1 if out[i - 1][0] == 'img' else i           # a figure: picture, caption; a table: caption, table
        group, out = out[s:s + 2], out[:s] + out[s + 2:]
        j, seen = s, 0
        while seen < n and j < len(out) and out[j][0] not in ('refs', 'img', 'cap'):   # floats keep their order
            seen += out[j][0] in ('p', 'b')
            j += 1
        while j < len(out) and out[j][0] == 'eq':                 # an equation stays with the text it closes
            j += 1
        out = out[:j] + group + out[j:]
    return out


def two_documents(BL):
    """The blocks of the article and of the supplement, with numbered headings and rewritten references."""
    M, S = split_blocks(BL)
    M, secM = renumber_headings(M, '')
    S, secS = renumber_headings(S, 'S')
    secmap = {**secM, **secS}
    stmap = statement_map(M, S)
    fn = lambda t: relabel(t, secmap, stmap)                  # noqa: E731
    return [map_text(b, fn) for b in M], [map_text(b, fn) for b in S], secmap, stmap


def all_text(BL):
    parts = []
    for b in BL:
        if b[0] in ('p', 'b', 'proof', 'cap', 'kw'):
            parts.append(b[1])
        elif b[0] == 'stmt':
            parts += [b[1], b[2]]
        elif b[0] == 'table':
            parts += list(b[1]) + [x for r_ in b[2] for x in r_]
    return '\n'.join(parts)


def line_numbers(sec):
    ln = OxmlElement('w:lnNumType')
    ln.set(qn('w:countBy'), '1'); ln.set(qn('w:restart'), 'continuous'); ln.set(qn('w:distance'), '284')
    sec._sectPr.append(ln)


def no_line_number(p):
    """The lines of this paragraph are not counted (figures, spacers)."""
    if not LINE_NUMBERS:
        return
    pPr = p._p.get_or_add_pPr()
    pPr.insert_element_before(OxmlElement('w:suppressLineNumbers'), *(
        'w:pBdr', 'w:shd', 'w:tabs', 'w:suppressAutoHyphens', 'w:kinsoku', 'w:wordWrap', 'w:overflowPunct',
        'w:topLinePunct', 'w:autoSpaceDE', 'w:autoSpaceDN', 'w:bidi', 'w:adjustRightInd', 'w:snapToGrid', 'w:spacing',
        'w:ind', 'w:contextualSpacing', 'w:mirrorIndents', 'w:suppressOverlap', 'w:jc', 'w:textDirection',
        'w:textAlignment', 'w:textboxTightWrap', 'w:outlineLvl', 'w:divId', 'w:cnfStyle', 'w:rPr', 'w:sectPr',
        'w:pPrChange'))


def page_number_footer(sec):
    p = sec.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    for tag, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
        if tag:
            fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), tag); r._r.append(fc)
        else:
            it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; r._r.append(it)
    r.font.size = Pt(9); r.font.name = 'Times New Roman'


def heading(doc, text, size, before):
    p = para(doc, 6, before=before)
    run(p, text, bold=True, size=size)
    p.paragraph_format.keep_with_next = True
    return p


def spacer(doc, pt=6):
    """A low empty paragraph: keeps two tables apart and adds space below a table."""
    p = para(doc, 0)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    p.paragraph_format.line_spacing = Pt(pt)
    no_line_number(p)
    return p


def _edge(parent, side, sz):
    e = OxmlElement(f'w:{side}')
    if sz:
        e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(sz)); e.set(qn('w:space'), '0'); e.set(qn('w:color'), '000000')
    else:
        e.set(qn('w:val'), 'nil')
    parent.append(e)


def journal_table(doc, header, rows, widths, size, E, numbers, groups=None):
    """Three-rule table: a rule above the header, one below it and one at the foot; mathematics in every cell.
    groups, a list of (label, number of columns), adds a row above the header that names groups of columns,
    each underlined by a short rule."""
    assert all(len(r_) == len(header) for r_ in rows), 'ragged table'
    assert sum(widths) <= 16.61, f'table wider than the text: {sum(widths)}'
    ng = 1 if groups else 0
    t = doc.add_table(rows=ng + 1 + len(rows), cols=len(header))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    fixed_widths(t, widths)
    b = OxmlElement('w:tblBorders')
    for side, sz in (('top', 8), ('left', 0), ('bottom', 8), ('right', 0), ('insideH', 0), ('insideV', 0)):
        _edge(b, side, sz)
    t._tbl.tblPr.append(b)
    plain_len = [max(len(MARKUP_RE.sub('x', r_[j])) for r_ in rows) for j in range(len(header))]
    for i, r_ in enumerate([header] + rows):
        for j, text in enumerate(r_):
            c = t.rows[i + ng].cells[j]
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER if i == 0 else WD_ALIGN_VERTICAL.TOP
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(2)
            lead = len(text) - len(text.lstrip(' '))
            if lead:
                p.paragraph_format.left_indent = Cm(0.35)
            centre = j > 0 and plain_len[j] <= 26
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if centre else WD_ALIGN_PARAGRAPH.LEFT
            mtext(p, text.strip(), E, size, numbers=numbers, bold=(i == 0))
            if i < len(rows) and len(rows) <= 17:                 # a table that fits on a page is not divided
                p.paragraph_format.keep_with_next = True
            if i == 0:
                tcb = OxmlElement('w:tcBorders'); _edge(tcb, 'bottom', 4); c._tc.get_or_add_tcPr().append(tcb)
    if groups:
        assert sum(n for _, n in groups) == len(header), 'groups do not cover the header'
        j0 = 0
        for label, span in groups:
            c = t.rows[0].cells[j0]
            if span > 1:
                c = c.merge(t.rows[0].cells[j0 + span - 1])
            for extra in c.paragraphs[1:]:
                extra._element.getparent().remove(extra._element)
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(1)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            if label:
                mtext(p, label, E, size, numbers=numbers, bold=True)
                tcb = OxmlElement('w:tcBorders'); _edge(tcb, 'bottom', 4); c._tc.get_or_add_tcPr().append(tcb)
            j0 += span
        t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
    t.rows[ng]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
    for r_ in t.rows:
        r_._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    return t


def render_refs(doc, keys=None):
    heading(doc, 'References', 13, 14)
    for r_ in all_refs(keys):
        p = para(doc, 3)
        p.paragraph_format.left_indent = Cm(0.8); p.paragraph_format.first_line_indent = Cm(-0.8)
        p.paragraph_format.line_spacing = min(1.15, LINE_SPACING)
        run(p, r_['text'], size=10)
        if r_.get('url'):
            run(p, ' ', size=10)
            link(p, r_['url'], r_['url'], size=10)


def yellow_runs(p, text, size, italic=False):
    for part in re.split(r'(==[^=]+==)', text):
        if part.startswith('=='):
            rr = run(p, part.strip('='), size=size, italic=italic); rr.font.highlight_color = 7
        elif part:
            run(p, part, size=size, italic=italic)


# ------------------------------------------------------------------------------------------------ document
def short(text, limit=400):
    """True for a paragraph of a few lines, which is kept on the page of the equation that follows it."""
    return len(re.sub(r'\$[^$]*\$', 'xxxx', text)) < limit


def write_doc(BL, numbers, figs, out, refs, props):
    """Writes one document (the article or its supplement) with OMML mathematics; returns the number of formulas."""
    E = Eqs()
    work = tempfile.mkdtemp()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.2); sec.top_margin = sec.bottom_margin = Cm(2.0)
    if LINE_NUMBERS:
        line_numbers(sec)
    page_number_footer(sec)
    st = doc.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    st.paragraph_format.line_spacing = LINE_SPACING
    for bi, b in enumerate(BL):
        kind = b[0]
        nxt = BL[bi + 1][0] if bi + 1 < len(BL) else None
        if kind == 'refs':
            render_refs(doc, refs)
        elif kind == 'title':
            p = para(doc, 10); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run(p, b[1], bold=True, size=16)
        elif kind == 'subtitle':
            p = para(doc, 8); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run(p, b[1], size=13)
        elif kind == 'authors':
            p = para(doc, 4); yellow_runs(p, b[1], 12)
        elif kind == 'affil':
            p = para(doc, 3); run(p, b[1], size=11, italic=True)
        elif kind == 'h':
            heading(doc, b[1], 13, 14)
        elif kind == 'h2':
            heading(doc, b[1], 12, 8)
        elif kind == 'p':
            p = para(doc, 6); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            mtext(p, b[1], E, 12, numbers=numbers)
            if nxt == 'eq' and short(b[1]):                       # a long paragraph may end on the page before
                p.paragraph_format.keep_with_next = True
        elif kind == 'kw':
            p = para(doc, 6); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            head, _, rest = b[1].partition(':')
            run(p, head + ':', bold=True, size=12); mtext(p, rest, E, 12, numbers=numbers)
        elif kind == 'b':
            p = para(doc, 3, 0.6); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.first_line_indent = Cm(-0.4)
            p.paragraph_format.tab_stops.add_tab_stop(Cm(0.6))
            run(p, '•\t', size=12); mtext(p, b[1], E, 12, numbers=numbers)
        elif kind == 'stmt':
            p = para(doc, 4, before=4 if b[1] else 0); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            if b[1]:
                run(p, b[1] + ' ', bold=True, size=12)
            mtext(p, b[2], E, 12, numbers=numbers, italic=True)
            if nxt == 'eq':
                p.paragraph_format.keep_with_next = True
        elif kind == 'proof':
            p = para(doc, 6); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            run(p, 'Proof. ', italic=True, size=12); mtext(p, b[1], E, 12, numbers=numbers)
            run(p, '  □', size=12)
        elif kind == 'eq':
            display_eq(doc, E, b[2], numbers[b[1]])
        elif kind == 'table':
            journal_table(doc, b[1], b[2], b[3], b[4], E, numbers, b[5] if len(b) > 5 else None)
            spacer(doc)
        elif kind == 'img':
            p = para(doc, 2, before=6); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True; p.paragraph_format.line_spacing = 1.0
            no_line_number(p)
            p.add_run().add_picture(figs[b[1]], width=Cm(FIG_WIDTH if b[2] >= 15 else b[2]))
        elif kind == 'cap':
            is_table = bool(TAB_RE.match(b[1]))
            p = para(doc, 4 if is_table else 10, before=6 if is_table else 0)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.line_spacing = min(1.15, LINE_SPACING)
            p.paragraph_format.keep_together = True               # a caption is not divided between two pages
            if is_table:
                p.paragraph_format.keep_with_next = True
            text = numref(b[1], numbers)
            m = LABEL_RE.match(text)
            if not m:
                sys.exit('caption without a label: ' + text[:60])
            run(p, m.group(1) + ' ', bold=True, size=10.5); mtext(p, text[m.end():], E, 10.5)
        else:
            sys.exit(f'unknown block kind: {kind}')
    cp = doc.core_properties                                  # document properties: author, title, keywords
    cp.author = cp.last_modified_by = props['author']
    cp.title = props['title']
    cp.keywords = props['keywords']
    cp.comments = ''
    draft = os.path.join(work, 'draft.docx'); doc.save(draft)
    eq_json = os.path.join(work, 'eqs.json')
    with open(eq_json, 'w', encoding='utf-8') as fh:
        json.dump(E.items, fh, ensure_ascii=False)
    omml.main(draft, eq_json, out)
    return len(E.items)


def supplement_front(M):
    """Title block of the supplement, taken from that of the article."""
    title = next(b[1] for b in M if b[0] == 'title')
    front = [('title', 'Supplementary Material'), ('subtitle', f'for the article “{title}”')]
    front += [b for b in M if b[0] in ('authors', 'affil')]
    front.append(('p', 'Sections, equations, figures and tables whose numbers begin with S are in this document; '
                       'all others are in the article.'))
    return front


def main(out, supp_out):
    BL, s = blocks()
    M, S, secmap, stmap = two_documents(BL)
    M = place_floats(M, LATER)
    S = place_floats(S, LATER_S)
    if S:
        S = supplement_front(M) + S
    numbers, n_eq, n_fig, n_tab = number_blocks(M)
    numbers, s_eq, s_fig, s_tab = number_blocks(S, 'S', numbers)
    used = [b[1] for b in M + S if b[0] == 'img']
    figs = {k: os.path.join(HERE, 'figs', FIGS[k]) for k in used}
    missing = [v for v in figs.values() if not os.path.isfile(v)]
    if missing:
        sys.exit('figures missing (run pb_figs in Octave or MATLAB first): ' + ', '.join(missing))
    if s.get('field') is None:
        print('field module or field results absent: field section left out')
    else:
        assert not UNRESOLVED, 'sections cited but not found: ' + ', '.join(sorted(UNRESOLVED))
    textM, textS = all_text(M), all_text(S)
    keysM, keysS = cited_in(textM), cited_in(textS)
    lost = [k for k in CITED if k not in keysM and k not in keysS]
    assert not lost, 'citations not found in either document: ' + ', '.join(lost)
    if S and keysS and not any(b[0] == 'refs' for b in S):
        S.append(('refs',))
    for t in (textM, textS):                                   # every reference was resolved
        assert not re.search(r'\b(?:Section|Theorem|Proposition|Corollary|Lemma)s? #', t)
    props = dict(author=next(b[1] for b in M if b[0] == 'authors'), title=next(b[1] for b in M if b[0] == 'title'),
                 keywords=next(b[1] for b in M if b[0] == 'kw').split(':', 1)[1].strip())
    nfM = write_doc(M, numbers, figs, out, keysM, props)
    print('saved', out, '|', n_eq, 'numbered equations,', nfM, 'formulas in all |', n_fig, 'figures |', n_tab,
          'tables |', len(keysM), 'references | abstract of', len(s['abstract'].split()), 'words')
    if S:
        nfS = write_doc(S, numbers, figs, supp_out, keysS, dict(props, title='Supplementary Material: ' + props['title']))
        print('saved', supp_out, '|', s_eq, 'numbered equations,', nfS, 'formulas in all |', s_fig, 'figures |',
              s_tab, 'tables |', len(keysS), 'references')
        moved = {f'{k} {o}': v for (k, o), v in sorted(stmap.items()) if str(o) != v}
        print('sections:', ', '.join(f'{a}->{b}' for a, b in secmap.items() if a != b))
        print('statements renamed:', ', '.join(f'{a}->{b}' for a, b in moved.items()) or 'none')


if __name__ == '__main__':
    args = sys.argv[1:]
    READING = '--reading' in args
    LINE_NUMBERS = '--line-numbers' in args
    if '--spacing' in args:
        LINE_SPACING = float(args[args.index('--spacing') + 1])
        del args[args.index('--spacing'):args.index('--spacing') + 2]
    supp = None
    if '--supp' in args:
        supp = args[args.index('--supp') + 1]
        del args[args.index('--supp'):args.index('--supp') + 2]
    args = [a for a in args if not a.startswith('--')]
    out_ = args[0] if args else os.path.join(HERE, 'PROBIT_GO_article.docx')
    main(out_, supp or re.sub(r'\.docx$', '', out_) + '_supplementary.docx')
