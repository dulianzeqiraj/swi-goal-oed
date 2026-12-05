"""Builds the note «VERTETIMI-GO: can the origin of chloride be proven?» (English, Word, OMML equations, links).

usage: python build_vg_doc.py OUT.docx
Text: text_vg.py; figures: vg_figs.py; results: res/*.json (see README.md).
Needs pandoc (through ../ml_paradigms/word/omml.py).  If the private module fk_private_text.py is present, the note
gets a field section; that section and the built document are not part of the public repository."""
import json
import os
import re
import sys
import tempfile

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
for _k, _p in enumerate([HERE, os.path.join(EXP, 'garancia_go'), os.path.join(EXP, 'word_tools'),
                         os.path.join(EXP, 'ml_paradigms', 'word')]):
    sys.path.insert(_k, _p)
from build_sota import run, para, heading, table, shade, link  # noqa: E402
import omml  # noqa: E402
from build_gar_doc import Eqs, borders, fixed_widths, numref, mrich, display_eq, rich_cell, cell_par  # noqa: E402
import text_vg as T  # noqa: E402
import vg_figs as VF  # noqa: E402

FIGS = ('flow', 'fields', 'validity', 'verdict', 'transport', 'roed')
VERIFY = ('Verification note. The bibliographic data of every reference with a DOI are the Crossref record of that '
          'DOI; reference 13 is a conference paper without a DOI. References 1 and 2 were read from the files supplied '
          'by the author (the arXiv versions named in the list): the formulation, the algorithms and the numerical '
          'sections. References 29 to 31 are in the author\'s folder of papers and were identified from it. The other '
          'references are cited for the results that the text names; they were not re-read in full for this note, and '
          'what is said about them rests on their abstracts and records. Every number of Sections 6 to 9 and 11 is '
          'computed by the code in experiments/vertetimi_go from synthetic data. Generative AI tools assisted with '
          'the reading, the code and the drafting of this note; the author checks the statements, numbers and '
          'references and is responsible for them.')


def number_blocks(BL):
    numbers, n = {}, {'eq': 0, 'Figure': 0, 'Table': 0}
    for b in BL:
        if b[0] == 'eq':
            n['eq'] += 1; numbers[b[1]] = str(n['eq'])
        elif b[0] == 'cap':
            m = re.match(r'(Figure|Table) \{\{(\w+)\}\}', b[1])
            if m:
                n[m.group(1)] += 1; numbers['#' + m.group(2)] = str(n[m.group(1)])
    return numbers, n


def render_table(doc, b, E, numbers):
    hdr = [numref(c, numbers) for c in b[1]]
    rows = [[numref(c, numbers) for c in r_] for r_ in b[2]]
    widths, size = b[3], b[4]
    t = table(doc, [re.sub(r'\$', '', h) for h in hdr],
              [[re.sub(r'\*\*|\$|==', '', c) for c in r_] for r_ in rows], widths, size=size)
    for j, h in enumerate(hdr):
        if '$' in h:
            pp = t.rows[0].cells[j].paragraphs[0]
            for r_ in list(pp.runs):
                r_._r.getparent().remove(r_._r)
            mrich(pp, h, E, size=size, color='FFFFFF', bold=True)
    for i_, r_ in enumerate(rows, start=1):
        for j_, c in enumerate(r_):
            if '$' in c or '**' in c or '==' in c:
                rich_cell(t.rows[i_].cells[j_], c, E, numbers, size)
        if r_[0].startswith('**') and not any(r_[1:]):                # a group line across the table
            m_ = t.rows[i_].cells[0].merge(t.rows[i_].cells[-1])
            for pp in list(m_.paragraphs)[1:]:
                pp._p.getparent().remove(pp._p)
            shade(m_, 'EEF4FB')
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
    for r_ in t.rows:
        r_._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    if len(t.rows) <= 16:                                             # a short table stays on one page
        for r_ in t.rows[:-1]:
            for c_ in r_.cells:
                for pp in c_.paragraphs:
                    pp.paragraph_format.keep_with_next = True
    para(doc, 4)


def render(BL, refs, figs, out, verify, work):
    numbers, n = number_blocks(BL)
    E = Eqs()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.0); sec.top_margin = sec.bottom_margin = Cm(1.8)
    st = doc.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(11)
    doc.core_properties.title = 'VËRTETIMI-GO: can the origin of chloride be proven?'
    doc.core_properties.author = 'Dulian Zeqiraj'
    doc.core_properties.language = 'en-GB'
    for bi, b in enumerate(BL):
        kind = b[0]; nxt = BL[bi + 1][0] if bi + 1 < len(BL) else None
        if kind == 'title':
            p = para(doc, 4); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; run(p, b[1], bold=True, size=19, color='1F3864')
        elif kind == 'subtitle':
            p = para(doc, 6); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; run(p, b[1], size=12, color='1F3864')
        elif kind == 'byline':
            p = para(doc, 12); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; run(p, b[1], italic=True, size=10, color='52606D')
        elif kind == 'h':
            heading(doc, b[1], 14, before=12)
        elif kind == 'h2':
            heading(doc, b[1], 12, color='2E6DB4', before=6)
        elif kind == 'p':
            p = para(doc, 5); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; mrich(p, b[1], E, numbers=numbers)
            if nxt == 'eq' or (nxt == 'table' and len(b[1]) < 420):
                p.paragraph_format.keep_with_next = True
        elif kind == 'b':
            p = para(doc, 3, 0.5); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            run(p, '• ', bold=True); mrich(p, b[1], E, numbers=numbers)
        elif kind in ('bbox', 'box'):
            col, fill = ('9DB8DC', 'EEF4FB') if kind == 'bbox' else ('7FB58E', 'E6F4EA')
            t = doc.add_table(rows=1, cols=1); borders(t, col, 6); fixed_widths(t, [17.0])
            c = t.rows[0].cells[0]; shade(c, fill)
            items = b[1] if isinstance(b[1], (list, tuple)) else [b[1]]
            for k, item in enumerate(items):
                p = cell_par(c, k == 0); p.paragraph_format.space_after = Pt(4); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                if kind == 'bbox':
                    run(p, '• ', bold=True, size=10.5, color='1F3864')
                mrich(p, item, E, size=10.5, numbers=numbers)
            para(doc, 6)
        elif kind == 'prop':
            t = doc.add_table(rows=1, cols=1); borders(t, 'B9C6D6', 6); fixed_widths(t, [17.0])
            c = t.rows[0].cells[0]; shade(c, 'F2F5F9')
            p = cell_par(c, True); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            run(p, b[1] + ' ', bold=True, size=11, color='1F3864'); mrich(p, b[2], E, size=11, numbers=numbers)
            t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
            para(doc, 2)
        elif kind == 'proof':
            p = para(doc, 6, 0.4); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            run(p, 'Proof. ', italic=True, bold=True, size=10.5); mrich(p, b[1], E, size=10.5, numbers=numbers)
            run(p, '  □', size=10.5)
        elif kind == 'eq':
            display_eq(doc, E, b[2], numbers[b[1]])
            if nxt in ('prop', 'box', 'bbox', 'table', 'eq'):         # two adjacent tables would merge into one
                sp = para(doc, 0); sp.paragraph_format.line_spacing = Pt(3)
        elif kind == 'table':
            render_table(doc, b, E, numbers)
        elif kind == 'img':
            if b[1] not in figs or not os.path.exists(figs[b[1]]):
                p = para(doc, 4); mrich(p, f'==Figure «{b[1]}» is missing: its result file was not found.==', E)
                continue
            p = para(doc, 2, before=4); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(figs[b[1]], width=Cm(b[2]))
        elif kind == 'cap':
            p = para(doc, 8); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            mrich(p, b[1], E, size=10, numbers=numbers, italic=True)
        elif kind == 'refs':
            heading(doc, 'References', 14, before=12)
            for r_ in refs:
                p = para(doc, 2, 0.5)
                run(p, f"[{r_['key']}] ", bold=True, size=9.5, color='3d4652'); run(p, r_['text'] + ' ', size=9.5, color='3d4652')
                if r_.get('url'):
                    link(p, r_['url'], r_['url'], size=9.5)
            p = para(doc, 2, before=8); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            run(p, verify, italic=True, size=9.5, color='52606D')
        else:
            raise ValueError('unknown block kind: %r' % (kind,))
    draft = os.path.join(work, 'draft.docx'); doc.save(draft)
    eq_json = os.path.join(work, 'eqs.json')
    json.dump(E.items, open(eq_json, 'w', encoding='utf-8'), ensure_ascii=False)
    omml.main(draft, eq_json, out)
    print('saved', out, '|', n['eq'], 'numbered equations,', len(E.items) - n['eq'], 'inline |', n['Figure'], 'figures |',
          n['Table'], 'tables')


def main(out):
    R = T.load_results()
    work = tempfile.mkdtemp()
    VF.main(work)
    figs = {k: os.path.join(work, f'fig_{k}.png') for k in FIGS}
    verify = VERIFY
    if T.FK is not None:                                              # private field section
        figs.update(T.FK.figures(work))
        verify = VERIFY + ' ' + T.FK.VERIFY
    render(T.blocks(R), T.all_refs(), figs, out, verify, work)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'VERTETIMI-GO.docx')
