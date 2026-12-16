"""Crossref records of the references of the TRIAGE-GO article -> res/refs_triage.json (bibliographic data only).

usage: python3 fetch_refs_triage.py
Books without a Crossref record are entered by hand in triage_common.py (OTHER)."""
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOIS = {
    'kumanova2014': '10.1007/s10040-014-1097-1',
    # filtering, innovations, discretisation
    'kalman1960': '10.1115/1.3662552', 'kailath1968': '10.1109/TAC.1968.1099025',
    'vanloan1978': '10.1109/TAC.1978.1101743',
    # detection and isolation of jumps and faults
    'willsky1976': '10.1109/TAC.1976.1101146', 'mehra1971': '10.1016/0005-1098(71)90028-8',
    'chow1984': '10.1109/TAC.1984.1103593', 'page1954': '10.1093/biomet/41.1-2.100',
    'lorden1971': '10.1214/aoms/1177693055', 'scharf1994': '10.1109/78.301849',
    'lehmann2005': '10.1007/0-387-27605-X',
    # robust and multiple-model filtering
    'huber1964': '10.1214/aoms/1177703732', 'masreliez1977': '10.1109/TAC.1977.1101538',
    'agamennoni2012': '10.1109/TSP.2012.2208106', 'sarkka2009': '10.1109/TAC.2008.2008348',
    'blom1988': '10.1109/9.1299', 'alspach1972': '10.1109/TAC.1972.1100034',
    'barshalom2001': '10.1002/0471221279',
    # probability
    'ibragimov1956': '10.1137/1101021',
    # storms, tides and drought in aquifers
    'paldor2021': '10.1029/2020WR029213', 'cardenas2015': '10.1002/2015GL063418',
    'yang2013': '10.1016/j.jconhyd.2013.03.002', 'townley1995': '10.1016/0309-1708(95)00008-7',
    'jiao1999': '10.1029/1998WR900075', 'li2001': '10.1029/2000WR900296',
    'vanloon2015': '10.1002/wat2.1085', 'bloomfield2013': '10.5194/hess-17-4769-2013',
    'werner2013': '10.1016/j.advwatres.2012.03.004',
    # errors of sensors and records
    'post2013': '10.1007/s10040-013-0969-0', 'rau2019': '10.5194/hess-23-3603-2019',
    'leigh2019': '10.1016/j.scitotenv.2019.02.085',
    # data assimilation in groundwater
    'evensen1994': '10.1029/94JC00572', 'chen2006': '10.1016/j.advwatres.2005.09.007',
    'franssen2008': '10.1029/2007WR006505',
    # the site
    'zeqiraj2026': '10.1016/j.jhydrol.2026.136559', 'eftimi2023': '10.3390/hydrology10100193',
}


def main():
    out = {}
    for k, d in DOIS.items():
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
        print(k, y, '|', '; '.join(a['family'] for a in au[:3]), '|', out[k]['title'][:80], '|', out[k]['journal'][:32],
              out[k]['volume'], out[k]['issue'], out[k]['page'])
    os.makedirs(os.path.join(HERE, 'res'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, 'res', 'refs_triage.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'of', len(DOIS), 'records written')


if __name__ == '__main__':
    main()
