"""Crossref records of the references of the YEARS-GO article -> res/refs_years.json (bibliographic data only).

usage: python3 fetch_refs_years.py [KEY ...]
With keys, only those records are fetched again and merged into the existing file.
Works without a Crossref record (conference proceedings of machine learning) are entered by hand in
years_common.py (OTHER), after a check of their bibliographic data in dblp."""
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOIS = {
    # value learning, stochastic approximation, deep reinforcement learning
    'sutton1988': '10.1007/BF00115009', 'tsitsiklis1997': '10.1109/9.580874',
    'tsitsiklis1999': '10.1016/S0005-1098(99)00099-0', 'bradtke1996': '10.1023/A:1018056104778',
    'boyan2002': '10.1023/A:1017936530646', 'konda2003': '10.1137/S0363012901385691',
    'polyak1992': '10.1137/0330046', 'borkar2023': '10.1007/978-981-99-8277-6',
    'bhandari2021': '10.1287/opre.2020.2024', 'chen2024': '10.1287/opre.2022.0249',
    'khamaru2021': '10.1137/20M1331524', 'mnih2015': '10.1038/nature14236',
    'dabney2018': '10.1609/aaai.v32i1.11791', 'mei2018': '10.1073/pnas.1806579115',
    'werbos1990': '10.1109/5.58337', 'hornik1991': '10.1016/0893-6080(91)90009-T',
    # policy optimisation and its landscape
    'bhandari2024': '10.1287/opre.2021.0014', 'cen2022': '10.1287/opre.2021.2151',
    'li2023softmax': '10.1007/s10107-022-01920-6', 'tang2023': '10.1007/s10107-023-01938-4',
    'fatkhullin2021': '10.1137/20M1329858', 'hu2023': '10.1146/annurev-control-042920-020021',
    'polyak1963': '10.1016/0041-5553(63)90382-3', 'karimi2016': '10.1007/978-3-319-46128-1_50',
    'amari1998': '10.1162/089976698300017746', 'youla1976': '10.1109/TAC.1976.1101223',
    # offline learning and statistical limits
    'rashidinejad2022': '10.1109/TIT.2022.3185139', 'yan2023': '10.1109/TIT.2023.3299840',
    'azar2013': '10.1007/s10994-013-5368-1', 'li2024model': '10.1287/opre.2023.2451',
    'li2024q': '10.1287/opre.2023.2450', 'zhang2025': '10.1145/3733592',
    # local asymptotic minimax theory, Markov chains, quantiles, Gaussian moments
    'vandervaart1998': '10.1017/CBO9780511802256', 'lecam2000': '10.1007/978-1-4612-1166-2',
    'greenwood1995': '10.1214/aos/1176324459', 'kreiss1987': '10.1214/aos/1176350256',
    'geyer1992': '10.1214/ss/1177011137', 'levin2017': '10.1090/mbk/107',
    'bahadur1966': '10.1214/aoms/1177699450', 'sen1972': '10.1016/0047-259X(72)90011-5',
    'wu2005': '10.1214/009053605000000291',
    'isserlis1918': '10.1093/biomet/12.1-2.134', 'plackett1954': '10.1093/biomet/41.3-4.351',
    'magnus1978': '10.1111/j.1467-9574.1978.tb01399.x',
    # filtering, control, identification for control
    'kalman1960': '10.1115/1.3662552', 'wonham1968': '10.1137/0306023', 'smith1968': '10.1137/0116017',
    'hewer1971': '10.1109/TAC.1971.1099755',
    'lin2006': '10.1137/040617650', 'gevers1986': '10.1016/0005-1098(86)90064-6',
    'bombois2006': '10.1016/j.automatica.2006.05.016', 'hjalmarsson2005': '10.1016/j.automatica.2004.11.021',
    'forssell1999': '10.1016/S0005-1098(99)00022-9', 'dean2020': '10.1007/s10208-019-09426-y',
    'ziemann2025': '10.1109/TAC.2024.3439132',
    # coastal aquifers, slow exchange with clays
    'werner2013': '10.1016/j.advwatres.2012.03.004', 'ketabchi2015': '10.1007/s10040-015-1254-1',
    'haggerty1995': '10.1029/95WR10583', 'chapman2005': '10.1029/2005WR004224',
    'kumanova2014': '10.1007/s10040-014-1097-1', 'eftimi2023': '10.3390/hydrology10100193',
}


def main(only=()):
    path = os.path.join(HERE, 'res', 'refs_years.json')
    out = json.load(open(path, encoding='utf-8')) if only and os.path.isfile(path) else {}
    for k, d in DOIS.items():
        if only and k not in only:
            continue
        req = urllib.request.Request('https://api.crossref.org/works/' + urllib.request.quote(d, safe='/()<>:;.-_'),
                                     headers={'User-Agent': 'doc-builder/1.0'})
        m, err = None, ''
        for _ in range(4):
            try:
                m = json.load(urllib.request.urlopen(req, timeout=40))['message']
                break
            except Exception as e:  # noqa: BLE001
                err = str(e)
                time.sleep(2.0)
        if m is None:
            print('NOT FOUND', k, d, err)
            continue
        au = [dict(given=a.get('given', ''), family=a.get('family', a.get('name', ''))) for a in m.get('author', [])] or \
             [dict(given=a.get('given', ''), family=a.get('family', a.get('name', ''))) for a in m.get('editor', [])]
        y = (m.get('published-print') or m.get('published-online') or m.get('issued'))['date-parts'][0][0]
        out[k] = dict(doi=d, title=(m.get('title') or [''])[0], authors=au, year=y,
                      journal=(m.get('container-title') or [''])[0], volume=m.get('volume'), issue=m.get('issue'),
                      page=m.get('page') or m.get('article-number'), publisher=m.get('publisher'), type=m.get('type'))
        print(k, y, '|', '; '.join(a['family'] for a in au[:3]), '|', out[k]['title'][:70], '|', out[k]['journal'][:30],
              out[k]['volume'], out[k]['issue'], out[k]['page'])
    os.makedirs(os.path.join(HERE, 'res'), exist_ok=True)
    out = {k: out[k] for k in DOIS if k in out}              # order of DOIS
    json.dump(out, open(path, 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'of', len(DOIS), 'records written')


if __name__ == '__main__':
    import sys
    main(tuple(sys.argv[1:]))
