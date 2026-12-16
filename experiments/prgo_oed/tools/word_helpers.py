"""Word helpers of the MIRAGE-GO builder: formulas collected for OMML, rich text with $math$, **bold**, *italic*,
==yellow placeholders== and links, tables without borders and with fixed column widths."""
import re

from docx.enum.text import WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm

from build_sota import run, link

LINK_RE = re.compile(r'\[([^\]]+)\]\((https?://[^)\s]+)\)')

def upright(tex):
    tex = re.sub(r'\\bar\s*\{([^{}]*)\}', r'\\overline{\1}', tex)
    tex = re.sub(r'\\bar\s*(\\[A-Za-z]+|[A-Za-z])', r'\\overline{\1}', tex)
    return tex


class Eqs:
    def __init__(self):
        self.items = []

    def add(self, tex, display, size=None):
        tex = upright(tex)
        i = len(self.items)
        d = {'id': i, 'tex': tex, 'display': display}
        if size:
            d['size'] = size
        self.items.append(d)
        return f'§§EQ{i}§§' if display else f'§§IQ{i}§§'


def no_borders(t):
    tblPr = t._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{side}'); e.set(qn('w:val'), 'nil'); b.append(e)
    tblPr.append(b)


def fixed_widths(t, widths):
    t.autofit = False
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); t._tbl.tblPr.append(lay)
    for j, gc in enumerate(t._tbl.tblGrid.findall(qn('w:gridCol'))):
        gc.set(qn('w:w'), str(int(widths[j] * 567)))
    for row in t.rows:
        for j, w in enumerate(widths):
            row.cells[j].width = Cm(w)


def numref(text, numbers):
    text = re.sub(r'\[\[(\w+)\]\]', lambda m: f'({numbers[m.group(1)]})', text)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: numbers['#' + m.group(1)], text)


def plain(p, s, size, color=None, bold=False, italic=False):
    """**bold**, *italic*, ==yellow placeholder== inside a text segment (no math, no links)."""
    for j, seg in enumerate(s.split('==')):
        yellow = j % 2 == 1
        for k, s2 in enumerate(seg.split('**')):
            for l_, s3 in enumerate(s2.split('*')):
                if s3:
                    r_ = run(p, s3, bold=bold or (k % 2 == 1), italic=italic or (l_ % 2 == 1), size=size, color=color)
                    if yellow:
                        r_.font.highlight_color = WD_COLOR_INDEX.YELLOW


def mrich(p, text, E, size=11, numbers=None, color=None, bold=False, italic=False):
    """$math$, [text](url), **bold**, *italic*, ==yellow placeholder==."""
    if numbers:
        text = numref(text, numbers)
    for i, seg in enumerate(text.split('$')):
        if i % 2:
            run(p, E.add(seg, False, size=int(size * 2)), size=size)
            continue
        pos = 0
        for m in LINK_RE.finditer(seg):
            plain(p, seg[pos:m.start()], size, color, bold, italic)
            link(p, m.group(2), m.group(1), size=size)
            pos = m.end()
        plain(p, seg[pos:], size, color, bold, italic)
