"""Ndërton rishikimin «Nga Ge & Qian te kufiri i njohurisë» (shqip, Word, barazime OMML, lidhje që klikohen).
usage: python build_neq_doc.py OUT.docx     (kërkon pandoc përmes ../ml_paradigms/word/omml.py)"""
import json, os, re, sys, tempfile, zipfile
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
HERE = os.path.dirname(os.path.abspath(__file__))
for k, p in enumerate([HERE, os.path.join(HERE, '..', 'garancia_go'), os.path.join(HERE, '..', 'word_tools'),
                       os.path.join(HERE, '..', 'ml_paradigms', 'word')]):
    sys.path.insert(k, p)
from build_sota import run, para, heading, table, shade, link  # noqa: E402
import omml  # noqa: E402
from build_gar_doc import Eqs, borders, fixed_widths, numref, mrich, display_eq, rich_cell, cell_par  # noqa: E402
import neq_figs as NF  # noqa: E402
from text_neq import blocks, all_refs  # noqa: E402

CARD = {'Caltech': ('A8441A', 'FCEEE7'), 'Oxford': ('1D5FAE', 'EAF1FB'), 'MIT': ('0B6E4C', 'E6F5EE'),
        'Harvard': ('4B3BB0', 'EEECFA'), 'ETH Zürich': ('0E5A63', 'E4F1F2')}
FIGS = ('geqian', 'network', 'tcoed')


def render_card(doc, c, E, numbers):
    dark, light = CARD[c['inst']]
    t = doc.add_table(rows=4, cols=1); borders(t, dark, 8); fixed_widths(t, [17.0])
    h = t.rows[0].cells[0]; shade(h, dark)
    p = cell_par(h, True)
    run(p, f"{c['id']}  ·  {c['inst']}  ·  {c['year']}  ·  citime (OpenAlex, dhjetor 2026): {c['cited']}", bold=True, size=9.5, color='FFFFFF')
    p = cell_par(h, False); run(p, c['title'], bold=True, size=11.5, color='FFFFFF')
    p = cell_par(h, False); run(p, c['short'], italic=True, size=10, color='FFFFFF')
    b = t.rows[1].cells[0]
    p = cell_par(b, True); run(p, c['authors'], size=10)
    p = cell_par(b, False); run(p, c['venue'], italic=True, size=10)
    p = cell_par(b, False); run(p, 'Lidhja: ', bold=True, size=10); link(p, c['url'], c['url'], size=10)
    p = cell_par(b, False); run(p, 'Afiliacioni dhe verifikimi: ', bold=True, size=9.5, color='52606D')
    run(p, c['ev'] + ' Niveli: ' + c['status'], italic=True, size=9.5, color='52606D')
    w = t.rows[2].cells[0]; shade(w, light)
    for k, (lab, key) in enumerate((('Aparati matematik. ', 'mat'), ('Aparati kimik. ', 'kim'), ('Aparati fizik. ', 'fiz'),
                                    ('Lidhja me Ge–Qian. ', 'lidhja'))):
        if c[key] == '—':
            continue
        p = cell_par(w, k == 0); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run(p, lab, bold=True, size=10.5, color=dark); mrich(p, c[key], E, size=10.5, numbers=numbers)
    s = t.rows[3].cells[0]; shade(s, 'E6F4EA')
    p = cell_par(s, True); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run(p, 'Çfarë marrim ne. ', bold=True, size=10.5, color='1E6B35'); mrich(p, c['merr'], E, size=10.5, numbers=numbers)
    for i_ in (0, 1, 3):
        t.rows[i_]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    for r_ in t.rows[:2]:
        for pp in r_.cells[0].paragraphs:
            pp.paragraph_format.keep_with_next = True
    para(doc, 6)


def render_refs(doc, cards):
    heading(doc, 'Referencat', 14, before=12)
    refs = all_refs()
    groups = [('Punimi bazë', [r for r in refs if r['key'] == 'G']),
              ('Njëzet e pesë punimet e rishikimit', [dict(key=c['id'], text='%s (%s). %s. %s.' % (c['authors'], c['year'], c['title'], c['venue']), url=c['url']) for c in cards]),
              ('Burime mbështetëse për risinë', [r for r in refs if r['key'].startswith('S')]),
              ('Dokumente dhe kod i autorit', [r for r in refs if r['key'].startswith('D')])]
    for title, items in groups:
        heading(doc, title, 11.5, color='2E6DB4', before=6)
        for r_ in items:
            p = para(doc, 2, 0.5)
            run(p, f"[{r_['key']}] ", bold=True, size=9.5, color='3d4652'); run(p, r_['text'] + ' ', size=9.5, color='3d4652')
            if r_.get('url'):
                link(p, r_['url'], r_['url'], size=9.5)
    p = para(doc, 2, before=8); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run(p, 'Shënim mbi verifikimin. Të dhënat bibliografike të çdo reference me DOI janë regjistri Crossref i atij DOI-je; '
           'afiliacionet në kartela janë regjistri OpenAlex (dhe Crossref, ku ekziston). Kartelat mbështeten te abstraktet: '
           'arXiv, doi.org dhe faqet e botuesve nuk hapeshin nga mjedisi i punës, prandaj nuk u lexua asnjë tekst i plotë; '
           'pohimet që shkojnë përtej abstraktit janë shënuar si të tilla. Çdo numër i Seksionit 7 llogaritet nga kodi në '
           'experiments/neq_go/. Në përgatitjen e këtij dokumenti (kërkimi i literaturës, kodi, hartimi) u përdorën mjete të '
           'inteligjencës artificiale gjeneruese; pohimet, numrat dhe referencat duhen kontrolluar nga autori, i cili mban '
           'përgjegjësinë për to.', italic=True, size=9.5, color='52606D')


def number_blocks(BL):
    numbers, n = {}, {'eq': 0, 'Figura': 0, 'Tabela': 0}
    for b in BL:
        if b[0] == 'eq':
            n['eq'] += 1; numbers[b[1]] = str(n['eq'])
        elif b[0] == 'cap':
            m = re.match(r'(Figura|Tabela) \{\{(\w+)\}\}', b[1])
            if m:
                n[m.group(1)] += 1; numbers['#' + m.group(2)] = str(n[m.group(1)])
    return numbers, n


def main(out):
    R = json.load(open(os.path.join(HERE, 'res', 'poc.json')))
    BL, cards = blocks(R)
    numbers, n = number_blocks(BL)
    E = Eqs()
    work = tempfile.mkdtemp()
    NF.main(work)
    figs = {k: os.path.join(work, f'fig_{k}.png') for k in FIGS}
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.0); sec.top_margin = sec.bottom_margin = Cm(1.8)
    st = doc.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(11)
    for bi, b in enumerate(BL):
        kind = b[0]; nxt = BL[bi + 1][0] if bi + 1 < len(BL) else None
        if kind == 'refs':
            render_refs(doc, cards)
        elif kind == 'title':
            p = para(doc, 4); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; run(p, b[1], bold=True, size=20, color='1F3864')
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
            if nxt in ('eq', 'img'):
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
            run(p, 'Vërtetimi. ', italic=True, bold=True, size=10.5); mrich(p, b[1], E, size=10.5, numbers=numbers)
            run(p, '  □', size=10.5)
        elif kind == 'eq':
            display_eq(doc, E, b[2], numbers[b[1]])
        elif kind == 'table':
            hdr, rows, widths, size = b[1], b[2], b[3], b[4]
            t = table(doc, [re.sub(r'\$', '', h) for h in hdr], [[re.sub(r'\*\*|\$|\[([^\]]+)\]\([^)]+\)', lambda m: m.group(1) or '', c) for c in r_] for r_ in rows], widths, size=size)
            for j, h in enumerate(hdr):
                if '$' in h:
                    pp = t.rows[0].cells[j].paragraphs[0]
                    for r_ in list(pp.runs):
                        r_._r.getparent().remove(r_._r)
                    mrich(pp, h, E, size=size, color='FFFFFF', bold=True)
            for i_, r_ in enumerate(rows, start=1):
                for j_, c in enumerate(r_):
                    if '$' in c or '**' in c or '](' in c:
                        rich_cell(t.rows[i_].cells[j_], c, E, numbers, size)
                if r_[0].startswith('**') and not any(r_[1:]):
                    m_ = t.rows[i_].cells[0].merge(t.rows[i_].cells[-1])
                    for pp in list(m_.paragraphs)[1:]:
                        pp._p.getparent().remove(pp._p)
                    shade(m_, 'EEF4FB')
            t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
            if len(b) < 6 or b[5]:
                for r_ in t.rows[:-1]:
                    for c_ in r_.cells:
                        for pp in c_.paragraphs:
                            pp.paragraph_format.keep_with_next = True
            para(doc, 4)
        elif kind == 'img':
            p = para(doc, 2, before=4); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(figs[b[1]], width=Cm(b[2]))
        elif kind == 'cap':
            p = para(doc, 8); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            mrich(p, b[1], E, size=10, numbers=numbers, italic=True)
        elif kind == 'card':
            render_card(doc, b[1], E, numbers)
        elif kind == 'pb':
            p = para(doc, 0); p.add_run().add_break(WD_BREAK.PAGE)
    draft = os.path.join(work, 'draft.docx'); doc.save(draft)
    eq_json = os.path.join(work, 'eqs.json')
    json.dump(E.items, open(eq_json, 'w', encoding='utf-8'), ensure_ascii=False)
    tmp = os.path.join(work, 'final.docx')
    omml.main(draft, eq_json, tmp)
    # gjuha e korrektorit: shqip
    with zipfile.ZipFile(tmp) as zin, zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename == 'word/styles.xml':
                data = data.replace(b'w:val="en-US" w:eastAsia="en-US"', b'w:val="sq-AL" w:eastAsia="en-US"')
            zout.writestr(info, data)
    print('saved', out, '|', n['eq'], 'barazime të numëruara,', len(E.items) - n['eq'], 'brenda rreshtit |', n['Figura'], 'figura |', n['Tabela'], 'tabela |', len(cards), 'kartela')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'GE_QIAN_25_ARTIKUJ.docx')
