"""Crossref records of the references of the PROBIT-GO article -> res/refs_probit.json (bibliographic data only).

usage: python3 fetch_refs_probit.py
Works without a Crossref record are entered by hand in probit_common.py (OTHER)."""
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOIS = {
    # mixing zones, interfaces and the screens of wells
    'werner2013': '10.1016/j.advwatres.2012.03.004', 'strack1976': '10.1029/WR012i006p01165',
    'paster2007': '10.1017/S0022112007006532', 'pool2011': '10.1029/2010WR010256',
    'lu2013': '10.1016/j.advwatres.2013.05.005', 'abarca2007': '10.1016/j.advwatres.2006.08.005',
    'volker1982': '10.1016/0022-1694(82)90015-4', 'lu2009': '10.1029/2008WR007643',
    'shalev2009': '10.1111/j.1745-6584.2008.00502.x', 'church1996': '10.1111/j.1745-6584.1996.tb01886.x',
    'reilly1993': '10.1111/j.1745-6584.1993.tb00854.x', 'carrera2010': '10.1007/s10040-009-0524-1',
    'sanford2010': '10.1007/s10040-009-0513-4', 'michael2017': '10.1002/2017WR020851',
    # censored data
    'tobin1958': '10.2307/1907382', 'helsel2006': '10.1016/j.chemosphere.2006.04.051',
    'shumway2002': '10.1021/es0111129', 'deoliveira2005': '10.1198/106186005X27518',
    'chib1992': '10.1016/0304-4076(92)90030-U', 'albert1993': '10.1080/01621459.1993.10476321',
    'abrahamsen2001': '10.1023/A:1011078716252', 'journel1983': '10.1007/BF01031292',
    # truncated and skew normal laws, multivariate normal probabilities
    'tallis1961': '10.1111/j.2517-6161.1961.tb00408.x', 'arellano2006': '10.1111/j.1467-9469.2006.00503.x',
    'durante2019': '10.1093/biomet/asz034', 'genz1992': '10.1080/10618600.1992.10477010',
    'genz2009': '10.1007/978-3-642-01689-9', 'botev2017': '10.1111/rssb.12162',
    'hajivassiliou1996': '10.1016/0304-4076(94)01716-6', 'keane1994': '10.2307/2951477',
    'saumard2014': '10.1214/14-SS107', 'sampford1953': '10.1214/aoms/1177729093',
    # filtering with censored, quantised and transformed values
    'kalman1960': '10.1115/1.3662552', 'allik2016': '10.1109/TCST.2015.2432155',
    'ribeiro2006': '10.1109/TSP.2006.882059', 'anderson1981': '10.1137/0319002',
    'bertino2003': '10.1111/j.1751-5823.2003.tb00194.x', 'simon2009': '10.5194/os-5-495-2009',
    'zhou2011': '10.1016/j.advwatres.2011.04.014', 'schoniger2012': '10.1029/2011WR010462',
    # quantisation, design, evidence, identification
    'max1960': '10.1109/TIT.1960.1057548', 'lloyd1982': '10.1109/TIT.1982.1056489',
    'lindley1956': '10.1214/aoms/1177728069', 'chaloner1995': '10.1214/ss/1177009939',
    'attia2018': '10.1088/1361-6420/aad210', 'kass1995': '10.1080/01621459.1995.10476572',
    'rothenberg1971': '10.2307/1913267',
    # the site
    'kumanova2014': '10.1007/s10040-014-1097-1', 'eftimi2023': '10.3390/hydrology10100193',
    'zeqiraj2026': '10.1016/j.jhydrol.2026.136559',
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
    json.dump(out, open(os.path.join(HERE, 'res', 'refs_probit.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'of', len(DOIS), 'records written')


if __name__ == '__main__':
    main()
