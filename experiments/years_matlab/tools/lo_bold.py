#!/usr/bin/env python3
"""Copy of a docx for the PDF made with LibreOffice, which reads Word math differently from Word.

LibreOffice turns every math run into a piece of its own formula language and ignores the run
styles, so in the copy:
  - a bold run (m:sty b) is prefixed with "bold nitalic", which draws it bold upright as in Word;
  - a double-struck or script run (\\mathbb, \\mathcal) gets the Unicode letter it stands for;
  - upright letters (\\mathrm{diag}, \\mathrm{Cl}, \\mathrm{d}r), which pandoc writes one letter
    per run, are joined into one run of normal text;
  - the wide spaces of \\quad, \\qquad, \\; and \\, become blanks of that language (it drops
    plain spaces).
The Word file itself is not changed; only the copy given to LibreOffice is.

usage: lo_bold.py in.docx out.docx
"""
import string
import sys
import zipfile

from lxml import etree

M = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
NS = {'m': M}
V = '{%s}val' % M
DOUBLE = {'E': '\U0001D53C', 'R': 'ℝ', 'N': 'ℕ', 'P': 'ℙ', 'Z': 'ℤ', 'Q': 'ℚ'}
SCRIPT = {'B': 'ℬ', 'E': 'ℰ', 'F': 'ℱ', 'H': 'ℋ', 'I': 'ℐ', 'L': 'ℒ',
          'M': 'ℳ', 'R': 'ℛ'}
BLANKS = {'\u2001': '~~', '\u2003': '~~', '\u2000': '~', '\u2002': '~', '\u2004': '``', '\u2005': '``',
          '\u2006': '`', '\u2009': '`', '\u200A': '', '\u200B': '', '\u00A0': '~', ' ': ''}


def _script(ch):
    if ch in SCRIPT:
        return SCRIPT[ch]
    if 'A' <= ch <= 'Z':
        return chr(0x1D49C + ord(ch) - ord('A'))
    return ch


def _rpr(r):
    rp = r.find('m:rPr', NS)
    if rp is None:
        rp = etree.Element('{%s}rPr' % M)
        r.insert(0, rp)
    return rp


def _normal(r):
    rp = _rpr(r)
    for k in list(rp):
        rp.remove(k)
    rp.append(etree.Element('{%s}nor' % M))


def _kind(r):
    """'b' bold, 'scr' double-struck or script, 'rm' upright letters, 'sp' wide space, None otherwise."""
    if etree.QName(r).localname != 'r':
        return None
    t = r.find('m:t', NS)
    rp = r.find('m:rPr', NS)
    if t is None or t.text is None:
        return None
    sty = rp.find('m:sty', NS) if rp is not None else None
    scr = rp.find('m:scr', NS) if rp is not None else None
    nor = rp.find('m:nor', NS) if rp is not None else None
    if scr is not None and scr.get(V) in ('double-struck', 'script'):
        return 'scr'
    if sty is not None and sty.get(V) in ('b', 'bi'):
        return 'b'
    if nor is None and sty is not None and sty.get(V) == 'p' and t.text.strip() \
            and all(c in string.ascii_letters for c in t.text.strip()):
        return 'rm'
    if t.text and all(c in BLANKS for c in t.text) and t.text.strip(' '):
        return 'sp'
    return None


def mark(xml):
    root = etree.fromstring(xml)
    count = dict(b=0, scr=0, rm=0, sp=0)
    for r in list(root.iter('{%s}r' % M)):
        if r.getparent() is None:
            continue
        k = _kind(r)
        if k is None:
            continue
        t = r.find('m:t', NS)
        if k == 'b':
            sty = r.find('m:rPr/m:sty', NS)
            style = 'bold nitalic ' if sty.get(V) == 'b' else 'bold ital '
            t.text = ' '.join(style + ch for ch in t.text.strip())
            rp = r.find('m:rPr', NS)
            rp.remove(sty)
            if not len(rp):
                r.remove(rp)
        elif k == 'scr':
            kind = r.find('m:rPr/m:scr', NS).get(V)
            t.text = ''.join(DOUBLE.get(c, c) if kind == 'double-struck' else _script(c) for c in t.text.strip())
            _normal(r)
        elif k == 'rm':
            nxt = r.getnext()
            while nxt is not None and _kind(nxt) == 'rm':     # \mathrm{diag}: one run per letter
                t.text += nxt.find('m:t', NS).text.strip()
                gone, nxt = nxt, nxt.getnext()
                gone.getparent().remove(gone)
            t.text = t.text.strip()
            _normal(r)
        else:
            t.text = ''.join(BLANKS[c] for c in t.text)
            t.attrib.pop('{http://www.w3.org/XML/1998/namespace}space', None)
        count[k] += 1
    return etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True), count


def main(src, dst):
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename == 'word/document.xml':
                data, n = mark(data)
                print(f"LibreOffice copy -> {dst}: {n['b']} bold runs, {n['scr']} double-struck or script, "
                      f"{n['rm']} upright words, {n['sp']} wide spaces")
            zout.writestr(info, data)


if __name__ == '__main__':
    main(*sys.argv[1:3])
