"""Crossref records of the references of the MIRAGE-GO article -> res/refs_mirage.json (bibliographic data only).

usage: python3 fetch_refs_mirage.py
Books without a Crossref record are entered by hand in mirage_common.py (OTHER)."""
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOIS = {
    # leaky aquifers, storage of aquitards, diffusion into blocks
    'hantush1960': '10.1029/JZ065i011p03713', 'neuman1969': '10.1029/WR005i004p00803',
    'herrera1973': '10.1029/WR009i004p00995', 'haggerty1995': '10.1029/95WR10583',
    'carrera1998': '10.1007/s100400050143', 'konikow2007': '10.1029/2006WR005597',
    # filtering, smoothing, stability, misspecified filters, bias
    'kalman1960': '10.1115/1.3662552', 'rauch1965': '10.2514/3.3166', 'deyst1968': '10.1109/TAC.1968.1099024',
    'anderson1981': '10.1137/0319002', 'heffes1966': '10.1109/TAC.1966.1098392',
'fitzgerald1971': '10.1109/TAC.1971.1099836',
    'friedland1969': '10.1109/TAC.1969.1099223', 'dee1998': '10.1002/qj.49712454512', 'dee2005': '10.1256/qj.05.137',
    'vanloan1978': '10.1109/TAC.1978.1101743',
    # ensemble methods, Bayesian inversion, model discrepancy
    'evensen1994': '10.1029/94JC00572', 'evensen2009': '10.1007/978-3-642-03711-5',
    'emerick2013': '10.1016/j.cageo.2012.03.011', 'mandel2011': '10.1007/s10492-011-0031-2',
    'stuart2010': '10.1017/S0962492910000061', 'tarantola2005': '10.1137/1.9780898717921',
    'kennedy2001': '10.1111/1467-9868.00294', 'brynjarsdottir2014': '10.1088/0266-5611/30/11/114007',
    'oliver2018': '10.1007/s10596-017-9678-4', 'evensen2019': '10.1007/s10596-019-9819-z',
    # groundwater: data assimilation, structural error, data worth
    'doherty2010': '10.1029/2009WR008377', 'white2014': '10.1002/2013WR014767', 'white2018': '10.1016/j.envsoft.2018.06.009',
    'franssen2008': '10.1029/2007WR006505', 'chen2006': '10.1016/j.advwatres.2005.09.007',
    'erdal2016': '10.5194/hess-20-555-2016', 'dausman2010': '10.1111/j.1745-6584.2010.00679.x',
    'liu2007': '10.1029/2006WR005756', 'moradkhani2005': '10.1016/j.advwatres.2004.09.002',
    # coastal aquifers and legacies
    'werner2013': '10.1016/j.advwatres.2012.03.004', 'delsman2014': '10.5194/hess-18-3891-2014',
    # matrices
    'bjorck1973': '10.1090/S0025-5718-1973-0348991-3', 'horn2012': '10.1017/CBO9781139020411',
    # the site
    'zeqiraj2026': '10.1016/j.jhydrol.2026.136559', 'eftimi2023': '10.3390/hydrology10100193',
    'kumanova2014': '10.1007/s10040-014-1097-1',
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
        print(k, y, '|', '; '.join(a['family'] for a in au[:3]), '|', out[k]['title'][:70], '|', out[k]['journal'][:32],
              out[k]['volume'], out[k]['issue'], out[k]['page'])
    os.makedirs(os.path.join(HERE, 'res'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, 'res', 'refs_mirage.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'of', len(DOIS), 'records written')


if __name__ == '__main__':
    main()
