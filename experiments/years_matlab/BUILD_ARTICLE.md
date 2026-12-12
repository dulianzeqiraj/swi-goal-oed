# Building the article

The Word file and its PDF are built from `res/years.json`, `res/refs_years.json` and `figs/` by a separate
builder that is not part of the MATLAB code. It needs Python 3.9 or later with `python-docx`, `lxml` and
`pypdf`, `pandoc`, LibreOffice and `pdftotext`.

```bash
python3 build_years_doc.py                                   # -> YEARS_GO_article.docx (formulas as OMML)
python3 tools/lo_bold.py YEARS_GO_article.docx lo.docx       # copy for LibreOffice (bold math, spaces)
soffice --headless --convert-to pdf lo.docx                  # -> lo.pdf
python3 tools/pdf_outline.py lo.pdf YEARS_GO_article.pdf     # bookmarks
```

`fetch_refs_years.py` checks every reference against Crossref and writes `res/refs_years.json`.
