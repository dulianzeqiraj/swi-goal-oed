"""Teksti i rishikimit «Kalibrimi i saktë i modeleve PDE me rrjete nervore: 25 punimet 2020–2026 dhe risia MBETJA-GO»
(shqip). blocks(R) kthen listën e blloqeve; çdo numër i eksperimentit vjen nga res/mbetja.json (R).
Konventat: $matematikë brenda rreshtit$, **i trashë**, [tekst](url) lidhje, [[key]] numri i barazimit,
{{key}} numri i figurës ose i tabelës."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cards_kalib import CARDS, THEMES, INST_ORDER  # noqa: E402


def sq(v, k=2):
    return ('%.*f' % (k, v)).replace('.', ',')


def sci(v, k=1):
    """1,2·10^{-4} në LaTeX."""
    if v == 0:
        return '0'
    e = int(np.floor(np.log10(abs(v)))); m = v / 10 ** e
    return '%s\\cdot 10^{%d}' % (sq(m, k), e)


def th(n):
    return format(int(round(n)), ',').replace(',', ' ')


import numpy as np  # noqa: E402

REFS = [
    ('S1', 'Cotter, S. L., Dashti, M. & Stuart, A. M. (2010). Approximation of Bayesian inverse problems for PDEs. SIAM '
           'Journal on Numerical Analysis 48(1), 322–345.', 'https://doi.org/10.1137/090770734'),
    ('S2', 'Stuart, A. M. (2010). Inverse problems: a Bayesian perspective. Acta Numerica 19, 451–559.',
     'https://doi.org/10.1017/s0962492910000061'),
    ('S3', 'Rozza, G., Huynh, D. B. P. & Patera, A. T. (2008). Reduced basis approximation and a posteriori error '
           'estimation for affinely parametrized elliptic coercive partial differential equations. Archives of '
           'Computational Methods in Engineering 15(3), 229–275.', 'https://doi.org/10.1007/s11831-008-9019-9'),
    ('S4', 'Becker, R. & Rannacher, R. (2001). An optimal control approach to a posteriori error estimation in finite '
           'element methods. Acta Numerica 10, 1–102.', 'https://doi.org/10.1017/s0962492901000010'),
    ('S5', 'Pierce, N. A. & Giles, M. B. (2000). Adjoint recovery of superconvergent functionals from PDE '
           'approximations. SIAM Review 42(2), 247–264.', 'https://doi.org/10.1137/s0036144598349423'),
    ('S6', 'Manzoni, A., Pagani, S. & Lassila, T. (2016). Accurate solution of Bayesian inverse uncertainty '
           'quantification problems combining reduced basis methods and reduction error models. SIAM/ASA Journal on '
           'Uncertainty Quantification 4(1), 380–412.', 'https://doi.org/10.1137/140995817'),
    ('S7', 'Cao, L., O’Leary-Roseberry, T., Jha, P. K., Oden, J. T. & Ghattas, O. (2023). Residual-based error correction '
           'for neural operator accelerated infinite-dimensional Bayesian inverse problems. Journal of Computational '
           'Physics 486, 112104.', 'https://doi.org/10.1016/j.jcp.2023.112104'),
    ('S8', 'Jha, P. K. (2024). Residual-based error corrector operator to enhance accuracy and reliability of neural '
           'operator surrogates of nonlinear variational boundary-value problems. Computer Methods in Applied Mechanics '
           'and Engineering 419, 116595.', 'https://doi.org/10.1016/j.cma.2023.116595'),
    ('S9', 'Hillebrecht, B. & Unger, B. (2022). Certified machine learning: a posteriori error estimation for '
           'physics-informed neural networks. 2022 International Joint Conference on Neural Networks (IJCNN), 1–8.',
     'https://doi.org/10.1109/ijcnn55064.2022.9892569'),
    ('S10', 'Hillebrecht, B. & Unger, B. (2025). Rigorous a posteriori error bounds for PDE-defined PINNs. IEEE '
            'Transactions on Neural Networks and Learning Systems 36(1), 1583–1593.', 'https://doi.org/10.1109/tnnls.2023.3335837'),
    ('S11', 'Gao, Z., Yan, L. & Zhou, T. (2024). Adaptive operator learning for infinite-dimensional Bayesian inverse '
            'problems. SIAM/ASA Journal on Uncertainty Quantification 12(4), 1389–1423.', 'https://doi.org/10.1137/24m1643815'),
    ('S12', 'Haario, H., Saksman, E. & Tamminen, J. (2001). An adaptive Metropolis algorithm. Bernoulli 7(2), 223–242.',
     'https://doi.org/10.2307/3318737'),
    ('D1', 'Kodi dhe rezultatet e këtij rishikimi: experiments/mbetja_go/ (mbetja.py, run_mbetja.py, mbetja_figs.py, '
           'cards_kalib.py, text_kalib.py, build_kalib_doc.py; rezultatet në res/mbetja.json).', None),
]


def blocks(R):
    B = []
    A = B.append
    S = R['surrogates']; sA, sB, sC = S['A'], S['B'], S['C']
    qm = str(R.get('q_main', 2)); Ns = R['Ns']
    C0, Cq, C3 = sC['q']['0'], sC['q'][qm], sC['q']['3']
    nn = sC['no_net']
    ncal = {i: sum(1 for c in CARDS if c['inst'] == i) for i in INST_ORDER}
    ratio = R['truth_solves'] / Cq['E2']['true_solves_total']

    A(('title', 'Kalibrimi i saktë i modeleve PDE me rrjete nervore'))
    A(('subtitle', '25 punimet më të mira 2020–2026 të Caltech, Oxford dhe Harvard: teori e sofistikuar e kombinuar me '
                   'rrjete nervore, dhe risia MBETJA-GO, ku mbetja e PDE-së bëhet certifikata e kalibrimit'))
    A(('byline', 'Përgatitur për Prof. Asoc. Dr. Dulian Zeqiraj · Universiteti Politeknik i Tiranës, FGJM, Departamenti i '
                 'Burimeve Energjetike · 3 dhjetor 2026'))

    # ------------------------------------------------------------------ 1
    A(('h', '1. Përgjigja shkurt'))
    A(('bbox', [
        '**25 punimet.** U zgjodhën nga OpenAlex me filtrin e institucioneve (Caltech %d, Oxford %d, Harvard %d) për '
        'vitet 2020–2026. Çdo DOI u kontrollua te Crossref dhe çdo kartelë ka lidhjen që klikohet. Punimet ndahen në pesë '
        'drejtime: kalibrimi bajesian pa derivate (metodat Kalman), zëvendësuesit e operatorëve, modelet hibride me rrjet '
        'nervor brenda PDE-së, adjunkti dhe emulatorët, dhe paralajmërimet se kur rrjeti nervor nuk mjafton.'
        % (ncal['Caltech'], ncal['Oxford'], ncal['Harvard']),
        '**Çfarë mungon.** Rrjetet nervore e bëjnë kalibrimin të shpejtë, por asnjë nga 25 punimet nuk jep një garanci të '
        'llogaritshme që probabiliteti aposteriori i marrë me rrjetin është ai i PDE-së. Teoria e njohur (Cotter, Dashti '
        'dhe Stuart 2010) e kufizon distancën mes posteriorëve me konstante që nuk llogariten në praktikë.',
        '**Risia: MBETJA-GO.** Mbetja e PDE-së $r=b-A(\\theta)\\tilde u$ llogaritet për çdo $\\theta$ pa zgjidhur PDE-në. '
        'Duke e matur në normën e një operatori ankorë $P$ të faktorizuar një herë, ajo jep kufij deterministë për çdo '
        'vrojtim dhe për sasinë e vendimit, pastaj për log-raportin e peshave, dhe në fund një interval të certifikuar '
        '$[L,U]$ për probabilitetin aposteriori të ngjarjes. Zgjidhje të vërteta bëhen vetëm aty ku intervali i kërkon. '
        'E njëjta mbetje është edhe humbja pa etiketa e trajnimit: **humbja është certifikata**.',
        '**Prova numerike.** Në një akuifer bregdetar sintetik me 8 parametra dhe 6 puse vrojtimi, kufijtë mbuluan 100 %% '
        'të gabimeve të vërteta në të gjitha provat. Me 100 etiketa dhe trajnim me mbetje, intervali i certifikuar me '
        'gjerësi $\\leq 0{,}02$ për probabilitetin e ngjarjes «koka në pusin e furnizimit bie nën pragun» u arrit me '
        '%s zgjidhje të vërteta gjithsej, ndërsa MCMC me modelin e vërtetë përdori %s (rreth %s herë më shumë). '
        'Zëvendësuesi i trajnuar vetëm me të dhëna me 1000 etiketa kërkoi %s.'
        % (th(Cq['E2']['true_solves_total']), th(R['truth_solves']), th(round(ratio, -2)), th(sB['q'][qm]['E2']['true_solves_total'])),
    ]))

    # ------------------------------------------------------------------ 2
    A(('h', '2. Problemi: çfarë do të thotë kalibrim i saktë i një modeli PDE'))
    A(('p', 'Modeli fizik është një PDE me parametra $\\theta$ (p.sh. koeficientët e fushës së log-përcjellshmërisë). Pas '
            'diskretizimit ai bëhet sistemi'))
    A(('eq', 'pde', 'A(\\theta)\\,u(\\theta)=b(\\theta),\\qquad \\mathcal{G}(\\theta)=C^{\\top}u(\\theta)\\in\\mathbb{R}^{m},'))
    A(('p', 'ku $\\mathcal{G}$ është harta parametër → vrojtim. Me vrojtime $y=\\mathcal{G}(\\theta^{\\dagger})+\\xi$, '
            '$\\xi\\sim\\mathcal{N}(0,\\sigma^{2}I)$, dhe prior $\\pi$, kalibrimi bajesian kërkon posteriorin'))
    A(('eq', 'post', '\\mu(d\\theta)\\propto e^{-\\Phi(\\theta)}\\,\\pi(d\\theta),\\qquad \\Phi(\\theta)=\\frac{1}{2\\sigma^{2}}\\,\\lvert y-\\mathcal{G}(\\theta)\\rvert^{2}.'))
    A(('p', 'Vendimi praktik rrallë kërkon të gjithë posteriorin; zakonisht kërkon probabilitetin e një ngjarjes, p.sh. '
            '$P_{\\mu}(J<h_{kr})$, ku $J=c_{w}^{\\top}u$ është koka në pusin e furnizimit dhe $h_{kr}$ pragu i '
            'ndërhyrjes së ujit të kripur. MCMC kërkon $10^{4}$ deri $10^{6}$ zgjidhje të PDE-së. Tri familje përgjigjesh '
            'dalin nga 25 punimet:'))
    A(('b', '**Pa derivate dhe me pak zgjidhje** (C1, C2, C3, C9): metodat Kalman me ansambël afrohen te posteriori me '
            '$10^{2}$–$10^{3}$ zgjidhje, por saktësia e tyre si kuantifikim pasigurie garantohet vetëm afër rastit gausian.'))
    A(('b', '**Zëvendësues nervorë** (C4–C7, C10, O3, O4): PCA-Net, FNO, PINO, U-NO mësojnë hartën $\\theta\\mapsto u$; '
            'pastaj MCMC bëhet mbi zëvendësuesin $\\tilde u$, me posterior $\\nu\\propto e^{-\\tilde\\Phi}\\pi$.'))
    A(('b', '**Hibridë** (C8, C11, O1, O2, O5, O6, H1, H2, H6): rrjeti mëson vetëm pjesën e panjohur të modelit (mbyllje, '
            'burime, gabim strukturor), ndërsa PDE-ja mbetet. Punimet O7, H4, H5 përdorin rrjetin për adjunktin dhe për '
            'emulim, ndërsa H3 dhe H7 tregojnë kur rrjeti humbet ndaj metodave numerike dhe statistikore.'))
    A(('p', 'Fjala «saktë» në pyetjen e kalibrimit ka kuptim të qartë: probabiliteti që raportojmë duhet të jetë '
            '$P_{\\mu}$ i PDE-së, jo $P_{\\nu}$ i zëvendësuesit. Teoria e stabilitetit (Cotter, Dashti dhe Stuart 2010) '
            'tregon që $\\mu$ dhe $\\nu$ afrohen kur $\\tilde{\\mathcal{G}}\\to\\mathcal{G}$, por me konstante që nuk dihen '
            'për një $\\theta$ të dhënë. Kjo është boshllëku që trajton risia e Seksionit 7.'))

    # ------------------------------------------------------------------ 3
    A(('h', '3. Si u zgjodhën punimet'))
    A(('b', '**Burimi.** OpenAlex, me filtrin e institucionit sipas identifikuesve ROR (Caltech 05dxps055, Oxford '
            '052gg0110, Harvard 03vek6s52), vitet 2020–2026, artikuj dhe rishikime. Me 15 pyetje kërkimi (kalibrim i '
            'PDE-ve, probleme inverse, operatorë nervorë, PINN, metoda Kalman, mbyllje nervore, asimilim) u morën 638 '
            'kandidatë, të renditur sipas citimeve.'))
    A(('b', '**Kriteret.** (a) modeli është PDE ose operator i saj; (b) punimi kalibron parametra, mëson pjesë të modelit '
            'ose ndërton zëvendësuesin për kalibrim; (c) ka teori të sofistikuar (vërtetime konvergjence, analizë '
            'mean-field, teori operatorësh, kufij përgjithësimi) të kombinuar me rrjete nervore; (d) ndikim i provuar ose '
            'rëndësi metodologjike. Punimet që thjesht zbatojnë një rrjet pa teori u lanë jashtë.'))
    A(('b', '**Verifikimi.** Të 25 DOI-të u kontrolluan te Crossref (titulli, autorët, revista, vëllimi, faqet). '
            'Abstraktet u lexuan nga Crossref ose OpenAlex. Për katër punime (C1, C8, O1, O2) abstrakti nuk ishte i '
            'arritshëm: kartelat e tyre e shënojnë këtë dhe duhen kontrolluar te teksti. Citimet janë sipas OpenAlex '
            '(dhjetor 2026).'))
    A(('b', '**Kufiri i fjalës «më të mirët».** Zgjedhja është gjykim shkencor mbi vlerën për kalibrimin e modeleve PDE, '
            'jo renditje objektive. Disa punime kanë autorë në më shumë se një institucion; kartela tregon afiliacionin '
            'sipas OpenAlex.'))

    # ------------------------------------------------------------------ 4
    A(('h', '4. Tabela përmbledhëse me lidhjet'))
    rows = []
    for t in THEMES:
        rows.append(['**' + THEMES[t] + '**', '', '', '', ''])
        for c in [c for c in CARDS if c['theme'] == t]:
            rows.append([c['id'], c['inst'] + ' ' + str(c['year']), c['short'], c['venue'], '[doi](%s)' % c['url']])
    A(('table', ['Nr.', 'Inst., viti', 'Punimi (përmbledhje në shqip)', 'Revista', 'Lidhja'], rows, [1.0, 2.1, 6.4, 5.9, 1.6], 8.5, False))
    A(('cap', 'Tabela {{tab_list}}. Njëzet e pesë punimet sipas drejtimit. Titujt origjinalë në anglisht, autorët dhe '
              'lidhjet e plota janë te kartelat e Seksionit 5 dhe te referencat.'))

    # ------------------------------------------------------------------ 5
    A(('h', '5. Pesë drejtime dhe 25 kartelat'))
    A(('p', 'Çdo kartelë ka të njëjtën strukturë: titullin origjinal, autorët, revistën dhe lidhjen DOI; afiliacionin dhe '
            'nivelin e verifikimit; **PDE-në dhe problemin**, **teorinë**, **rolin e rrjetit nervor**, **si arrihet '
            'kalibrimi**, **lidhjen me MBETJA-GO** dhe **çfarë marrim ne** për modelet e akuiferëve bregdetarë.'))
    intro = {
        'T1': 'Metodat Kalman me ansambël e kthejnë kalibrimin në një sistem dinamik grimcash që nuk kërkon derivate. Caltech '
              'është qendra e kësaj teorie (Stuart, Schneider): nga CES, ku emulatori zëvendëson modelin, te analiza '
              'mean-field në Acta Numerica.',
        'T2': 'Zëvendësuesit e operatorëve mësojnë hartën nga parametri te zgjidhja e PDE-së. Teoria jep përafrim universal, '
              'norma konvergjence dhe kompleksitet mostre; Oxford shton teorinë e mësimit të funksioneve të Green-it.',
        'T3': 'Rrjeti nervor bëhet pjesë e modelit: burim, mbyllje, gabim strukturor ose interpolim brenda skemës numerike. '
              'Kalibrimi bëhet përmes zgjidhjes së PDE-së, shpesh me adjunkt.',
        'T4': 'Rrjeti jep adjunktin për asimilimin variacional, ose emulon funksionin burim–marrës që hyn në inversion.',
        'T5': 'Dy punime nga Harvard tregojnë kufijtë: humbja diskrete pa rrjet (ODIL) dhe metodat statistikore me strukturë '
              '(MAGI) shpesh janë më të sakta se PINN. Ky është kontrolli i shëndoshë për çdo projekt me rrjete.'}
    for t in THEMES:
        A(('h2', '5.%s %s' % (t[1], THEMES[t])))
        A(('p', intro[t]))
        for c in [c for c in CARDS if c['theme'] == t]:
            A(('card', c))

    # ------------------------------------------------------------------ 6
    A(('h', '6. Harta e boshllëkut: çfarë dihet për gabimin e zëvendësuesit'))
    A(('p', 'Tabela {{tab_gap}} krahason mjetet ekzistuese për gabimin e zëvendësuesit në kalibrim. Disa nga këto punime '
            'janë jashtë tri institucioneve; përfshihen sepse përcaktojnë kufirin e njohurisë. Për Cao et al. (2023) dhe '
            'Jha (2024) abstrakti nuk ishte i arritshëm, prandaj përshkrimi mbështetet te titulli.'))
    rows = [['Cotter, Dashti, Stuart 2010 [S1]', 'distanca Hellinger $\\mu$–$\\nu$ kufizohet nga gabimi i modelit', 'konstante të panjohura; nuk jep interval të llogaritshëm'],
            ['Rozza, Huynh, Patera 2008 [S3]', 'kufij a posteriori për bazat e reduktuara; kufiri i poshtëm i koercivitetit me metodën «min-θ»', 'për zëvendësues linearë (baza e reduktuar), jo për rrjete; jo për probabilitete aposteriori'],
            ['Becker, Rannacher 2001; Pierce, Giles 2000 [S4, S5]', 'korrigjim dual i funksionaleve me mbetjen e ponderuar nga adjunkti', 'vlerësim gabimi për zgjidhës numerikë, jo certifikatë për posteriorin'],
            ['Manzoni, Pagani, Lassila 2016 [S6]', 'baza e reduktuar me kufij + modele statistikore të gabimit të reduktimit në inversion bajesian', 'modeli i gabimit është statistikor; nuk ka rrjet nervor'],
            ['Cao et al. 2023; Jha 2024 [S7, S8]', 'mbetja përdoret për të korrigjuar operatorin nervor në inversion bajesian', 'qëllimi është saktësia (nga titulli); nuk raportohet interval i certifikuar'],
            ['Hillebrecht, Unger 2022, 2025 [S9, S10]', 'kufi i sipërm rigoroz për gabimin e një PINN pa njohur zgjidhjen', 'kufi për zgjidhjen, jo për posteriorin dhe as për vendimin'],
            ['Gao, Yan, Zhou 2024 [S11]', 'rifitim adaptiv i operatorit nervor gjatë inversionit (UKI, DeepONet)', 'zgjedhje lakmuese e pikave, por pa certifikatë'],
            ['**MBETJA-GO (ky dokument)**', 'kufij deterministë nga mbetja → log-raporti i peshave → interval $[L,U]$ për $P(\\text{ngjarje}\\mid y)$; rafinim lakmues; humbja = certifikata', 'vlen për çdo zëvendësues që respekton kushtet Dirichlet; në këtë formë kërkon PDE lineare eliptike në $u$']]
    A(('table', ['Punimi', 'Çfarë jep', 'Çfarë nuk jep'], rows, [4.4, 6.6, 6.0], 8.5, False))
    A(('cap', 'Tabela {{tab_gap}}. Kufiri i njohurisë për gabimin e zëvendësuesit në kalibrim. Kërkimi në OpenAlex '
              '(dhjetor 2026) për kufij të certifikuar të probabiliteteve aposteriori me zëvendësues nervorë nuk gjeti '
              'punim që i bashkon të tria: kufirin determinist, intervalin për vendimin dhe rafinimin lakmues.'))

    # ------------------------------------------------------------------ 7
    A(('h', '7. Risia: MBETJA-GO, mbetja e PDE-së si certifikatë e kalibrimit'))
    A(('p', '**Ideja në një fjali.** Rrjeti nervor nuk e di sa gabon, por PDE-ja e di: mbetja e saj, e matur në normën e '
            'duhur, jep kufij të fortë për çdo vrojtim. Kufijtë kalojnë te peshat e posteriorit dhe prej andej te një '
            'interval i certifikuar për probabilitetin e vendimit, që ngushtohet me zgjidhje të vërteta vetëm aty ku duhet.'))
    A(('img', 'pipeline', 16.5))
    A(('cap', 'Figura {{fig_pipe}}. Skema e MBETJA-GO. Rrjeti nervor jep fushën $\\tilde u(\\theta)$; MCMC mbi '
              'zëvendësuesin jep mostrat; mbetja e PDE-së jep certifikatën; certifikata jep intervalin $[L,U]$; rafinimi '
              'lakmues e ngushton intervalin derisa të arrijë tolerancën e vendimit.'))
    A(('h2', '7.1 Mjedisi'))
    A(('p', 'Supozojmë që $A(\\theta)=\\sum_{e}T_{e}(\\theta)K_{e}$, me $K_{e}\\succeq 0$ matricat e elementeve dhe '
            '$T_{e}(\\theta)>0$ përcjellshmëritë e elementeve. Kjo vlen për rrjedhjen e qëndrueshme në akuifer me elemente '
            'të fundme ose vëllime të fundme. Zëvendësuesi $\\tilde u(\\theta)$ është çdo fushë që respekton kushtet '
            'Dirichlet; mbetja e tij është'))
    A(('eq', 'res', 'r(\\theta)=b(\\theta)-A(\\theta)\\,\\tilde u(\\theta),\\qquad u(\\theta)-\\tilde u(\\theta)=A(\\theta)^{-1}r(\\theta).'))
    A(('p', 'Llogaritja e $r$ kërkon vetëm një prodhim matricë–vektor. Zgjedhim një ankorë $\\theta_{a}$, faktorizojmë '
            'një herë $P=A(\\theta_{a})$ dhe përcaktojmë'))
    A(('eq', 'gam', '\\gamma(\\theta)=\\min_{e}\\frac{T_{e}(\\theta)}{T_{e}(\\theta_{a})},\\qquad \\lVert v\\rVert_{P^{-1}}=\\sqrt{v^{\\top}P^{-1}v}.'))
    A(('p', 'Ky është kufiri i poshtëm «min-θ» i bazave të reduktuara (Rozza et al. 2008), por këtu përdoret për një '
            'rrjet nervor. Me disa ankora (në eksperiment 16, qendrat k-means të mostrave) çdo mostër përdor ankorën më '
            'të afërt.'))
    A(('h2', '7.2 Katër propozimet'))
    A(('prop', 'Propozimi 1 (certifikata e ankoruar).', 'Për çdo $\\theta$ dhe çdo funksional $c$ (vrojtim ose sasi '
            'vendimi) vlen $\\lvert c^{\\top}(u-\\tilde u)\\rvert\\leq\\lVert r\\rVert_{P^{-1}}\\,\\lVert c\\rVert_{P^{-1}}/\\gamma(\\theta)$.'))
    A(('proof', 'Meqë $T_{e}(\\theta)\\geq\\gamma T_{e}(\\theta_{a})$ dhe $K_{e}\\succeq 0$, kemi $A(\\theta)\\succeq\\gamma P$, '
                'prandaj $A^{-1}\\preceq\\gamma^{-1}P^{-1}$. Nga [[res]], $c^{\\top}(u-\\tilde u)=c^{\\top}A^{-1}r$; mosbarazimi '
                'Cauchy–Schwarz në prodhimin skalar të $A^{-1}$ jep $\\lvert c^{\\top}A^{-1}r\\rvert\\leq\\sqrt{c^{\\top}A^{-1}c}'
                '\\sqrt{r^{\\top}A^{-1}r}\\leq\\lVert c\\rVert_{P^{-1}}\\lVert r\\rVert_{P^{-1}}/\\gamma$.'))
    A(('prop', 'Propozimi 2 (korrigjimi dual i certifikuar).', 'Le të jenë $z=P^{-1}c$ (adjunkti i ankoruar) dhe '
            '$s=c-A(\\theta)z$. Atëherë $c^{\\top}u=c^{\\top}\\tilde u+z^{\\top}r+s^{\\top}A^{-1}r$ dhe'))
    A(('eq', 'dual', '\\left\\lvert c^{\\top}u-\\left(c^{\\top}\\tilde u+z^{\\top}r\\right)\\right\\rvert\\;\\leq\\;\\varepsilon_{c}(\\theta)=\\frac{\\lVert s\\rVert_{P^{-1}}\\,\\lVert r\\rVert_{P^{-1}}}{\\gamma(\\theta)}.'))
    A(('proof', '$c^{\\top}A^{-1}r=z^{\\top}r+(A^{-1}c-z)^{\\top}r$ dhe $A^{-1}c-z=A^{-1}(c-Az)=A^{-1}s$. Pjesa e mbetur '
                'kufizohet si në Propozimin 1, me $s$ në vend të $c$. Kur $\\theta$ është afër ankorës, $s$ është i vogël, '
                'prandaj kufiri është prodhim i dy sasive të vogla (efekti i superkonvergjencës së Pierce dhe Giles).'))
    A(('prop', 'Propozimi 3 (kufiri i log-raportit).', 'Le të jetë $\\mathcal{G}_{c}$ vektori i vrojtimeve të korrigjuara '
            'me kufij $\\varepsilon_{j}$ dhe $a=(y-\\mathcal{G}_{c})/\\sigma^{2}$. Atëherë '
            '$\\lvert\\Phi(\\theta)-\\Phi_{c}(\\theta)\\rvert\\leq\\eta(\\theta)$, ku'))
    A(('eq', 'eta', '\\eta=\\min\\left\\{\\sum_{j}\\frac{\\lvert y_{j}-\\mathcal{G}_{c,j}\\rvert\\,\\varepsilon_{j}+\\tfrac12\\varepsilon_{j}^{2}}{\\sigma^{2}},\\;\\frac{\\lVert S a\\rVert_{P^{-1}}\\lVert r\\rVert_{P^{-1}}}{\\gamma}+\\sum_{j}\\frac{\\varepsilon_{j}^{2}}{2\\sigma^{2}}\\right\\}.'))
    A(('proof', 'Me $\\rho=\\mathcal{G}-\\mathcal{G}_{c}$, kemi $\\Phi-\\Phi_{c}=-a^{\\top}\\rho+\\lvert\\rho\\rvert^{2}/(2\\sigma^{2})$. '
                'Shprehja e parë del nga $\\lvert\\rho_{j}\\rvert\\leq\\varepsilon_{j}$ për çdo $j$. Për të dytën, '
                '$a^{\\top}\\rho=(Sa)^{\\top}A^{-1}r$, ku $S=[s_{1},\\dots,s_{m}]$, dhe Cauchy–Schwarz zbatohet një herë për '
                'funksionalin e bashkuar $Sa$: kështu shuhen anulimet mes puseve, që kufiri komponent pas komponenti i humb.'))
    A(('prop', 'Propozimi 4 (intervali i certifikuar).', 'Le të jenë $\\theta_{1},\\dots,\\theta_{N}$ mostra nga posteriori '
            'i zëvendësuesit $\\nu$, $w_{i}=e^{-(\\Phi-\\tilde\\Phi)(\\theta_{i})}$ peshat e vërteta dhe '
            '$P_{IS}=\\sum_{i}w_{i}\\mathbf{1}_{A}(\\theta_{i})/\\sum_{i}w_{i}$ vlerësuesi me rëndësi. Me '
            '$\\ell_{i}=-(\\Phi_{c}-\\tilde\\Phi)(\\theta_{i})$ kemi $w_{i}\\in[\\underline w_{i},\\overline w_{i}]=[e^{\\ell_{i}-\\eta_{i}},e^{\\ell_{i}+\\eta_{i}}]$. '
            'Ndajmë mostrat në «sigurisht në $A$» ($J_{c}+\\varepsilon_{J}<h_{kr}$), «sigurisht jashtë» '
            '($J_{c}-\\varepsilon_{J}\\geq h_{kr}$) dhe «të paqarta». Atëherë $L\\leq P_{IS}\\leq U$, ku'))
    A(('eq', 'LU', 'L=\\frac{\\sum_{\\text{sig. }A}\\underline w_{i}}{\\sum_{\\text{sig. }A}\\underline w_{i}+\\sum_{\\text{jo sig. }A}\\overline w_{i}},\\qquad U=\\frac{\\sum_{\\text{mund }A}\\overline w_{i}}{\\sum_{\\text{mund }A}\\overline w_{i}+\\sum_{\\text{sig. jashtë}}\\underline w_{i}}.'))
    A(('proof', '$P_{IS}=a/(a+b)$ me $a=\\sum w_{i}\\mathbf{1}_{A}$ dhe $b=\\sum w_{i}\\mathbf{1}_{A^{c}}$ është rritëse në $a$ '
                'dhe zbritëse në $b$. Për $L$ zëvendësojmë $a$ me kufirin e poshtëm (vetëm mostrat sigurisht në $A$, me '
                '$\\underline w$) dhe $b$ me kufirin e sipërm (të gjitha të tjerat, me $\\overline w$); për $U$ anasjelltas. '
                'Për një mostër të rafinuar (zgjidhje e vërtetë) $\\underline w_{i}=\\overline w_{i}=w_{i}$ dhe anëtarësia dihet.'))
    A(('p', 'Garancia është deterministe dhe mbulon gabimin e zëvendësuesit. Gabimi Monte Carlo i $P_{IS}$ ndaj $P_{\\mu}$ '
            'mbetet statistikor dhe matet me madhësinë efektive të mostrës (ESS) të peshave. MBETJA-GO i raporton të dyja '
            'ndaras: $[L,U]$ për modelin, $\\pm$ ESS për mostrimin.'))
    A(('h2', '7.3 Algoritmi'))
    A(('b', '**Hapi 1, trajnimi i ndërgjegjshëm për certifikatën.** Rrjeti (PCA + MLP, si te C5) trajnohet me humbjen'))
    A(('eq', 'loss', '\\mathcal{L}=\\frac{1}{N_{e}}\\sum_{k=1}^{N_{e}}\\frac{\\lVert\\tilde u(\\theta_{k})-u(\\theta_{k})\\rVert^{2}}{n}\\;+\\;\\beta\\,\\frac{1}{N_{f}}\\sum_{l=1}^{N_{f}}\\lVert r(\\theta_{l})\\rVert_{P^{-1}}^{2}.'))
    A(('p', 'Termi i dytë nuk kërkon etiketa (zgjidhje të vërteta) dhe është pikërisht faktori $\\lVert r\\rVert_{P^{-1}}$ '
            'i certifikatës: duke ulur humbjen ulim kufirin. Pas një MCMC të parë mbi zëvendësuesin, rrjeti rifitohet pa '
            'etiketa në zonën e posteriorit (dy raunde), aty ku certifikata do të llogaritet.'))
    A(('b', '**Hapi 2, mostrimi.** MCMC adaptiv (Haario et al. 2001) mbi $\\tilde\\Phi$ jep $N$ mostra pa asnjë zgjidhje të PDE-së.'))
    A(('b', '**Hapi 3, ankorat.** $K$ qendra k-means të mostrave; çdo ankorë kushton një faktorizim (numërohet si zgjidhje e vërtetë).'))
    A(('b', '**Hapi 4, lustrimi (opsional).** $q$ hapa gradientësh të konjuguar të parakushtëzuar me $P$ e ankorës më të '
            'afërt. Çdo hap kushton një prodhim me $A(\\theta)$ dhe një zëvendësim prapa me faktorin ekzistues, pa faktorizim të ri.'))
    A(('b', '**Hapi 5, certifikimi.** Propozimet 1–3 për çdo mostër, pastaj $[L,U]$ nga Propozimi 4.'))
    A(('b', '**Hapi 6, rafinimi lakmues.** Zgjidhet saktë mostra me pikët më të lartë '
            '$\\overline w_{i}-\\underline w_{i}+\\overline w_{i}\\mathbf{1}_{\\text{e paqartë}}$, derisa $U-L\\leq$ toleranca.'))
    A(('p', '**Kostoja.** Numërojmë si «zgjidhje të vërteta» faktorizimet e reja të $A(\\theta)$: etiketat, ankorat dhe '
            'rafinimet. Certifikimi i një mostre kërkon $q+9$ zëvendësime prapa me faktorë ekzistues. Në 1-D të dyja '
            'kushtojnë njësoj; në modelet 2-D dhe 3-D të akuiferëve faktorizimi është disa rende madhësie më i shtrenjtë se '
            'zëvendësimi prapa, dhe ky është rasti ku MBETJA-GO fiton.'))

    # ------------------------------------------------------------------ 8
    A(('h', '8. Prova numerike'))
    A(('h2', '8.1 Akuiferi bregdetar sintetik'))
    A(('p', 'Akuifer i mbyllur 1-D (pa dimensione), nga brendësia ($x=0$) te deti ($x=1$):'))
    A(('eq', 'aq', '-\\left(T(x;\\theta)\\,h^{\\prime}\\right)^{\\prime}=R-Q\\,\\delta(x-x_{p}),\\quad h(0)=1,\\; h(1)=0,\\quad \\log T=\\sum_{i=1}^{8}\\theta_{i}s_{i}\\phi_{i}(x),\\;\\theta\\sim\\mathcal{N}(0,I).'))
    A(('p', 'Rimbushja $R=1{,}2$, pompimi $Q=0{,}9$ në $x_{p}=0{,}80$; $\\phi_{i}$ janë modë kosinusi me shkallë '
            '$s_{1}=0{,}55$, $s_{i}=0{,}75/(i-1)$. Elemente të fundme P1 me 200 elemente japin «të vërtetën». Gjashtë puse '
            'vrojtimi ($x=0{,}10;\\,0{,}25;\\,0{,}40;\\,0{,}55;\\,0{,}70;\\,0{,}95$) me zhurmë $\\sigma=0{,}02$. Ngjarja e '
            'vendimit është $h(x_{w})<h_{kr}=%s$ në pusin e furnizimit $x_{w}=0{,}88$: sipas Ghyben–Herzberg, ndërfaqja '
            'e ujit të kripur ndodhet afërsisht $40h$ nën nivelin e detit, prandaj një kokë më e ulët se pragu e sjell '
            'atë te filtri i pusit. Pragu u zgjodh që ngjarja të mos jetë triviale.' % sq(R['h_crit'], 3)))
    A(('p', 'Referenca: katër zinxhirë MCMC me modelin e vërtetë ($%s$ zgjidhje) japin $P_{\\mu}=%s\\pm%s$. Tre zëvendësues '
            'krahasohen: **A**, vetëm të dhëna, 100 etiketa; **B**, vetëm të dhëna, 1000 etiketa; **C**, 100 etiketa + '
            'humbja e mbetjes [[loss]] dhe rifitim pa etiketa në zonën e posteriorit (MBETJA-GO). Të tre kanë të njëjtën '
            'arkitekturë (32 moda PCA, MLP 8–128–128–32). Për secilin: %s mostra nga $\\nu$, 16 ankora, $q=0,\\dots,3$.'
            % (th(R['truth_solves']), sq(R['P_true'], 3), sq(R['P_true_se'], 3), th(Ns))))

    A(('h2', '8.2 E1: certifikata është e vlefshme dhe e mprehtë'))
    e = {k: S[k]['q']['0']['E1'] for k in 'ABC'}
    rows = []
    for k, lab in (('A', 'A: 100 etiketa'), ('B', 'B: 1000 etiketa'), ('C', 'C: 100 + mbetja')):
        x = e[k]
        rows.append([lab, '$%s$' % sci(x['err_goal']), '%d / %d / %d %%' % (round(100 * x['cov_global']), round(100 * x['cov_plain']), round(100 * x['cov_dual'])),
                     '$%s$' % sci(x['eps_global_goal']), '$%s$' % sci(x['eps_plain_goal']), '$%s$' % sci(x['eps_dual_goal']),
                     '%s / %s / %s' % (sq(x['eff_global'], 1), sq(x['eff_plain'], 1), sq(x['eff_dual'], 1))])
    A(('table', ['Zëvendësuesi', 'gabimi në $x_{w}$', 'mbulimi (gl./ank./dual)', '$\\varepsilon$ global', '$\\varepsilon$ ankoruar',
                 '$\\varepsilon$ dual', 'efektiviteti'], rows, [2.8, 2.1, 2.7, 2.1, 2.1, 2.1, 3.1], 8.5))
    A(('cap', 'Tabela {{tab_e1}}. Certifikatat në %s mostrat e posteriorit, pa lustrim ($q=0$); medianat për pusin e '
              'furnizimit. «Global»: një ankorë me $T\\equiv1$; «ankoruar»: 16 ankora; «dual»: Propozimi 2. Efektiviteti '
              'është raporti kufi / gabim i vërtetë (1 = i përsosur). Mbulimi është 100 %% në të gjitha rastet dhe për të 7 '
              'funksionalet (6 puse + qëllimi).' % th(Ns)))
    A(('img', 'cert', 16.5))
    A(('cap', 'Figura {{fig_cert}}. a) Kufiri kundrejt gabimit të vërtetë për zëvendësuesin C, $q=0$: asnjë pikë nën '
              'diagonale; ankorat dhe korrigjimi dual e ulin kufirin me rreth një rend madhësie ndaj ankorës globale. '
              'b) Mediana e $\\eta$ për tre zëvendësuesit si funksion i hapave të lustrimit $q$.'))
    A(('p', 'Korrigjimi dual e ul edhe gabimin e vetë parashikimit: për C, gabimi median në pusin e furnizimit bie nga '
            '$%s$ në $%s$ pa asnjë zgjidhje të re. Kufiri i bashkuar i Propozimit 3 e ul $\\eta$ rreth %s herë ndaj '
            'kufirit komponent pas komponenti (mediana $%s$ kundrejt $%s$ për C, $q=0$).'
            % (sci(C0['E1']['err_goal']), sci(C0['E1']['err_goal_corr']), sq(C0['E2']['eta_sep_med'] / C0['E2']['eta_med'], 1),
               sq(C0['E2']['eta_med'], 2), sq(C0['E2']['eta_sep_med'], 2))))

    A(('h2', '8.3 E2: intervali i certifikuar dhe rafinimi lakmues'))
    A(('img', 'interval', 16.5))
    A(('cap', 'Figura {{fig_int}}. Intervali $[L,U]$ për $P(h_{w}<h_{kr}\\mid y)$ me zëvendësuesin C dhe $q=%s$, si '
              'funksion i numrit të zgjidhjeve të vërteta. Intervali përmban gjithmonë $P_{IS}$; brezi i gjelbër është '
              '$P_{\\mu}\\pm2$ gabime standarde nga MCMC i vërtetë.' % qm))
    L0, U0 = Cq['E2']['L0'], Cq['E2']['U0']
    if L0 < 0.005 and U0 > 0.995:
        start = ('para çdo rafinimi intervali është ende $[0;\\,1]$: disa mostra në bishtin e posteriorit kanë $\\eta$ të '
                 'madh dhe secila prej tyre mund ta zhvendosë probabilitetin. Rafinimi lakmues i gjen pikërisht ato')
    else:
        start = 'para çdo rafinimi intervali është $[%s;\\,%s]$' % (sq(L0, 3), sq(U0, 3))
    A(('p', 'Me C dhe $q=%s$, %s: gjerësia bie nën 0,05 pas %s zgjidhjeve të vërteta dhe nën 0,02 pas %s. Rafinimi i rastit '
            'kërkon %s. Në fund $P_{IS}=%s$, me gabim standard Monte Carlo %s (ESS = %s nga %s mostra), '
            'në përputhje me $P_{\\mu}=%s$. Zëvendësuesi pa certifikatë jep $P_{\\nu}=%s$.'
            % (qm, start, Cq['E2']['M_greedy_005'], Cq['E2']['M_greedy_002'],
               ('%s zgjidhje për të dy pragjet' % th(Cq['E2']['M_random_002'])) if Cq['E2']['M_random_005'] == Cq['E2']['M_random_002']
               else 'përkatësisht %s dhe %s' % (th(Cq['E2']['M_random_005']), th(Cq['E2']['M_random_002'])),
               sq(sC['P_IS'], 3), sq(sC['P_IS_se'], 3), th(sC['ESS']), th(Ns), sq(R['P_true'], 3), sq(sC['P_naive'], 3))))
    A(('p', 'Në të gjitha rastet ($3$ zëvendësues $\\times$ $4$ vlera të $q$ $\\times$ dy rendet e rafinimit $\\times$ çdo $M$) '
            'vlen $L\\leq P_{IS}\\leq U$, $\\lvert\\Phi-\\Phi_{c}\\rvert\\leq\\eta$ për çdo mostër, dhe klasifikimi «sigurisht '
            'në / jashtë $A$» nuk gaboi asnjëherë.'))

    A(('h2', '8.4 E3: humbja është certifikata'))
    rows = []
    for k, lab in (('A', 'A: 100 etiketa'), ('B', 'B: 1000 etiketa'), ('C', 'C: 100 + mbetja')):
        s = S[k]
        tot = []
        for q in ('0', '1', '2', '3'):
            t = s['q'][q]['E2']['true_solves_total']
            tot.append(th(t) if t is not None else '> %s' % th(s['labels'] + 16 + Ns))
        rows.append([lab, sq(s['P_naive'], 3), '%s ± %s' % (sq(s['P_IS'], 3), sq(s['P_IS_se'], 3)), th(s['ESS']),
                     sq(s['q']['0']['E2']['eta_med'], 2), sq(s['q'][qm]['E2']['eta_med'], 3)] + tot)
    totn = []
    for q in ('0', '1', '2', '3'):
        t = nn[q]['E2']['true_solves_total']
        totn.append(th(t) if t is not None else '> %s' % th(16 + Ns))
    rows.append(['pa rrjet (nisja nga ankora), mostrat e C', '—', '—', '—', sq(nn['0']['E2']['eta_med'], 2), sq(nn[qm]['E2']['eta_med'], 3)] + totn)
    A(('table', ['Zëvendësuesi', '$P_{\\nu}$ (naiv)', '$P_{IS}$ ± g.s.', 'ESS', '$\\eta$ med., $q=0$', '$\\eta$ med., $q=%s$' % qm,
                 '$q=0$', '$q=1$', '$q=2$', '$q=3$'], rows, [3.3, 1.4, 2.1, 1.1, 1.5, 1.6, 1.5, 1.5, 1.5, 1.5], 8))
    A(('cap', 'Tabela {{tab_e3}}. Krahasimi i zëvendësuesve. Katër kolonat e fundit: zgjidhje të vërteta gjithsej (etiketa + '
              '16 ankora + rafinime) deri te intervali me gjerësi $\\leq0{,}02$, sipas hapave të lustrimit $q$. '
              'Referenca: $P_{\\mu}=%s\\pm%s$ me %s zgjidhje. Për A intervali ngushtohet shpejt rreth $P_{IS}$, por me ESS = %s '
              'ky $P_{IS}$ ka gabim standard %s dhe nuk vlen për vendim.' % (sq(R['P_true'], 3), sq(R['P_true_se'], 3), th(R['truth_solves']),
                                                                        th(sA['ESS']), sq(sA['P_IS_se'], 2))))
    A(('img', 'cost', 16.5))
    A(('cap', 'Figura {{fig_cost}}. Kostoja në zgjidhje të vërteta deri te intervali i certifikuar me gjerësi $\\leq0{,}02$ '
              '(shkallë logaritmike). Vija e ndërprerë: MCMC me modelin e vërtetë.'))
    A(('p', 'Tri mësime dalin nga Tabela {{tab_e3}}. **I pari:** C me 100 etiketa arrin certifikata më të forta se B me 1000 '
            'etiketa (mediana e $\\eta$ me $q=0$: $%s$ kundrejt $%s$), sepse trajnimi i ul pikërisht sasinë që hyn në '
            'kufi. **I dyti:** zëvendësuesi A ka ESS vetëm %s nga %s: posteriori i tij është larg posteriorit të vërtetë '
            '($P_{\\nu}=%s$ kundrejt $P_{\\mu}=%s$). Intervali i certifikuar mbetet i vlefshëm për $P_{IS}$, por ESS-ja e '
            'ulët tregon që mostrat duhen rimarrë; MBETJA-GO e zbulon këtë pa zgjidhur posteriorin e vërtetë. **I treti:** '
            'rrjeti ka vlerë edhe kur lustrimi është i lirë: duke nisur nga zgjidhja e ankorës pa rrjet, me $q=%s$ mediana '
            'e $\\eta$ është $%s$, ndërsa me rrjetin C është $%s$.'
            % (sq(C0['E2']['eta_med'], 2), sq(sB['q']['0']['E2']['eta_med'], 2), th(sA['ESS']), th(Ns), sq(sA['P_naive'], 3),
               sq(R['P_true'], 3), qm, sq(nn[qm]['E2']['eta_med'], 3), sq(Cq['E2']['eta_med'], 3))))

    A(('h2', '8.5 Çfarë tregon dhe çfarë nuk tregon prova'))
    A(('b', '**Tregon** që kufijtë e Propozimeve 1–4 janë të vlefshëm (100 %% mbulim) dhe mjaft të mprehtë (efektivitet '
            '%s–%s) për të vendosur me pak zgjidhje të vërteta: %s në vend të %s.'
            % (sq(min(S[k]['q'][q]['E1']['eff_dual'] for k in 'ABC' for q in ('0', '1', '2', '3')), 0),
               sq(max(S[k]['q'][q]['E1']['eff_dual'] for k in 'ABC' for q in ('0', '1', '2', '3')), 0),
               th(Cq['E2']['true_solves_total']), th(R['truth_solves']))))
    A(('b', '**Nuk tregon** fitimin në kohë: në 1-D një zgjidhje e vërtetë kushton sa një zëvendësim prapa. Fitimi real pritet '
            'në modelet 2-D dhe 3-D, ku faktorizimi dominon; kjo duhet matur.'))
    A(('b', '**Kufiri i teorisë.** Propozimi 1 kërkon operator eliptik linear në $u$ me varësi pozitive nga parametrat. '
            'Për rrjedhjen me densitet të ndryshueshëm (ndërhyrja e ujit të kripur e plotë) duhet një zgjerim me '
            'linearizim dhe me kufi për termin jolinear; ky është hapi i ardhshëm.'))
    A(('b', '**Monte Carlo.** Intervali certifikon $P_{IS}$, jo $P_{\\mu}$. Diferenca mes tyre është statistikore dhe '
            'raportohet me ESS; me më shumë mostra nga $\\nu$ (falas) ajo zvogëlohet.'))

    # ------------------------------------------------------------------ 9
    A(('h', '9. Si zbatohet te modelet e akuiferëve bregdetarë'))
    A(('b', '**Modelet e rrjedhjes (MODFLOW ose elemente të fundme).** Matrica $A(\\theta)$ ekziston në kod; mbetja e '
            'zëvendësuesit llogaritet me një prodhim. Ankorat janë 10–20 faktorizime në qendrat e posteriorit të zëvendësuesit.'))
    A(('b', '**Zëvendësuesi.** PCA-Net (C5), FNO ose PINO (C4) mbi fushat e kokës; trajtimi i kushteve kufitare duhet të jetë '
            'i saktë (Dirichlet në det dhe në kufirin e brendshëm), që mbetja të ketë kuptim.'))
    A(('b', '**Trajnimi.** Pak etiketa (100–200 simulime) + humbja e mbetjes [[loss]] mbi mijëra parametra pa etiketa, pastaj '
            'rifitim pa etiketa në zonën e posteriorit.'))
    A(('b', '**Vendimi.** Pyetja e menaxherit të shkruhet si ngjarje (p.sh. koka në pusin e furnizimit nën pragun '
            'Ghyben–Herzberg); raporti jep $[L,U]$, numrin e zgjidhjeve të vërteta të përdorura dhe ESS.'))
    A(('b', '**Lidhja me metodat Kalman.** Ansambli i metodave C2–C3 mund të shërbejë si $\\nu$; MBETJA-GO i shton atij një '
            'certifikatë a posteriori pa ndryshuar metodën.'))

    A(('h', '10. Përfundimi'))
    A(('p', 'Njëzet e pesë punimet e Caltech, Oxford dhe Harvard tregojnë se kalibrimi i modeleve PDE me rrjete nervore është '
            'i shpejtë, i shkallëzueshëm dhe teorikisht i mbështetur për përafrimin. Ajo që mungon është garancia për '
            'përgjigjen që i jepet vendimmarrësit. MBETJA-GO e jep këtë garanci me një mjet që çdo model PDE e ka tashmë, '
            'mbetjen e vetë ekuacionit: certifikata është e llogaritshme, deterministe dhe e ngushtueshme sipas nevojës, '
            'dhe e njëjta sasi që e certifikon rrjetin e trajnon atë pa etiketa.'))
    A(('refs',))
    return B, CARDS


def all_refs():
    return [dict(key=k, text=t, url=u) for k, t, u in REFS]
