"""6. dersi oyunsuz oynatir: on panel (ICP) ve kucuk ekran (DED) taklidiyle.  python3 araclar/sinama06.py dersler/<ders>.miz [ayrinti]"""
import sys, os, json
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(KOK, 'araclar'), os.path.join(KOK, 'kaynak')]
from oyun import *
import ders06 as D
Sx = D.S; N = {s['id']: i for i, s in enumerate(Sx)}; G = Gorev(sys.argv[1]); AYR = len(sys.argv) > 2
con = json.load(open(KOK + '/araclar/pos.json'))['conn']; assert len(N) == len(Sx)
for s in Sx:
    for h in s['isaret']: n = h if isinstance(h, str) else h[0]; assert not isinstance(n, str) or n in con, n
TUS = {t: getattr(D, t) for t in 'T0 T1 T2 T3 T4 T5 T9 COM1 COM2 LIST ENTR RCL AA AG ARTI EKSI RTN SEQ ASAGI'.split()}

class Panel:
    """Kilavuzdaki kurallarla ICP/DED. dolgu: ekran alanlarinin boslukla doldurulma bicimi."""
    CRUS = ('TOS', 'RNG', 'HOME', 'EDR'); TCN = ('REC', 'T/R', 'A/A TR'); OK = ('STPT', 'UHF', 'VHF')
    def __init__(s, dolgu=str): s.sayfa = s.onceki = 'CNI'; s.uhf = s.vhf = '1'; s.nokta = 2; s.ok = 0; s.yaz = ''; s.crus = 0; s.tcn = 0; s.kanal = '1'; s.alan = 0; s.mod = 'NAV'; s.dolgu = dolgu; s.yaziyor = False
    def ac(s, p): s.onceki, s.sayfa = s.sayfa, p; s.yaz = ''; s.yaziyor = False; s.alan = 0
    def bas(s, t):
        r = t[1] if t[0] == 'T' else None
        if t in ('AA', 'AG'): s.mod = 'NAV' if s.mod == t else t
        elif t in ('COM1', 'COM2', 'LIST'): s.ac(s.onceki if s.sayfa == t else t)
        elif t == 'RTN': s.ac('CNI')
        elif s.sayfa == 'CNI':
            if r in ('1', '2', '4', '5', '9'): s.ac({'1': 'TILS', '2': 'ALOW', '4': 'STPT', '5': 'CRUS', '9': 'ACAL'}[r])
            elif t == 'ASAGI': s.ok = (s.ok + 1) % 3
            elif t in ('ARTI', 'EKSI'):
                y = 1 if t == 'ARTI' else -1; a = Panel.OK[s.ok]
                if a == 'STPT': s.nokta = (s.nokta - 1 + y) % 25 + 1
                else:
                    e = s.uhf if a == 'UHF' else s.vhf; e = str((int(e) - 1 + y) % 20 + 1) if '.' not in e else '1'
                    if a == 'UHF': s.uhf = e
                    else: s.vhf = e
        elif s.sayfa in ('COM1', 'COM2', 'TILS'):
            if r: s.yaz += r
            elif t == 'RCL': s.yaz = s.yaz[:-1]
            elif t == 'ASAGI': s.alan = (s.alan + 1) % 4; s.yaz = ''
            elif t == 'SEQ' and s.sayfa == 'TILS': s.tcn = (s.tcn + 1) % 3
            elif t == 'ENTR' and s.yaz:
                if s.sayfa == 'TILS':
                    if s.alan == 1 and 1 <= int(s.yaz) <= 126: s.kanal = str(int(s.yaz))
                    s.yaz = ''; return
                e = s.yaz
                if len(e) <= 2 and 1 <= int(e) <= 20: e = str(int(e))
                elif len(e) == 5: e = e[:3] + '.' + e[3:]
                else: return
                if s.sayfa == 'COM1': s.uhf = e
                else: s.vhf = e
                s.sayfa = s.onceki; s.yaz = ''
        elif s.sayfa == 'CRUS' and t == 'SEQ': s.crus = (s.crus + 1) % 4
    def ekran(s):
        f = s.dolgu; p = s.sayfa
        if p == 'CNI':
            e = {'VHF Label': 'VHF', 'Selected UHF Frequency': f(s.uhf), 'Selected VHF Frequency': f(s.vhf), 'Selected Steerpoint': f(str(s.nokta))}
            e[{'STPT': 'WPT', 'UHF': 'UHF', 'VHF': 'VHF'}[Panel.OK[s.ok]] + ' IncDecSymbol'] = 'a'; return e
        if p == 'COM1': return {'COM 1 Mode': 'UHF', 'TOD Label': 'TOD', 'Scratchpad': f(s.yaz)}
        if p == 'COM2': return {'COM 2 Mode': 'VHF', 'Scratchpad': f(s.yaz)}
        if p == 'TILS':
            e = {'TCN Label': 'TCN', 'TCN Mode': Panel.TCN[s.tcn], 'TCN CHAN Scratchpad' + ('_inv' if s.yaz and s.alan == 1 else ''): f(s.yaz if s.yaz and s.alan == 1 else s.kanal)}
            if s.alan == 1: e['TCN CHAN Asterisks_lhs'] = '*'
            return e
        if p == 'CRUS': m = Panel.CRUS[s.crus]; return {'CRUS_MODE': 'CRUS', m + '_MODE': m}
        return {'LIST': {'LIST Label': 'LIST'}, 'ALOW': {'ALOW label': 'ALOW'}, 'STPT': {'STEERPOINT LABEL': 'STPT'}, 'ACAL': {'AUTO_ACAL': 'AUTO ACAL'}}[p]

DOGRU = dict(hava_bas=['AA'], hava_geri=['AA'], yer_bas=['AG'], yer_geri=['AG'], liste_ac=['LIST'], liste_kapat=['LIST'], alcak_ac=['T2'], rtn=['RTN'], seyir_ac=['T5'], seyir_seq=['SEQ'], seyir_rtn=['RTN'], nokta_arti=['ARTI'], nokta_eksi=['EKSI'],
  uhf_ac=['COM1'], uhf_yaz=['T2'], uhf_onay=['ENTR'], uhf_ok=['ASAGI'], uhf_arti=['ARTI'], vhf_ac=['COM2'], vhf_yanlis=['T9'], vhf_sil=['RCL'], vhf_yaz=['T1', 'T3', 'T1', 'T0', 'T0', 'ENTR'], tacan_ac=['T1'], tacan_mod=['SEQ'], tacan_alan=['ASAGI'], tacan_yaz=['T1', 'T6', 'ENTR'], tacan_rtn=['RTN'],
  sinav=['COM1', 'T5', 'ENTR'])
TUS['T6'] = D._t(3008, 177)
# yanlis denemeler: ders ilerlememeli; sonra duzeltme
YANLIS = dict(hava_bas=(['AG'], ['AG']), liste_ac=(['COM1'], ['COM1']), alcak_ac=(['T5'], ['RTN']), seyir_ac=(['T2'], ['RTN']), nokta_arti=(['EKSI'], ['ARTI']), uhf_ac=(['COM2'], ['COM2']), uhf_yaz=(['T9'], ['RCL']), uhf_onay=(['T5', 'ENTR'], ['RTN', 'COM1', 'T2']),
  uhf_arti=(['EKSI'], ['ARTI']), vhf_ac=(['COM1'], ['COM1']), vhf_yaz=(['T9', 'T9', 'ENTR'], ['RTN', 'COM2']), tacan_ac=(['T2'], ['RTN']), tacan_yaz=(['T9', 'ENTR'], []), tacan_mod=(['ASAGI'], []), sinav=(['COM1', 'T9', 'T9', 'ENTR'], ['RTN']))
ELLE = dict(sym_kis=(190, .2), sym_ac=(190, .8), sapma_ac=(186, 1), sapma_norm=(186, 0))

def oyna(ad, okunur=True, dinler=True, dolgu=str, yanlis=False, basili=1, dogrudan=False, degisken=True):
    """okunur: oyun ekran yazisini veriyor; dinler: komut dinleme calisiyor; degisken: degeri degisen alanlar da okunuyor"""
    P = Panel(dolgu); o = Oyun(G, Ucak(-193510.6, 511133.2, 914.4, 94, 138.9), {542: 1, 190: .8, 186: 0}); yol = []
    assert o.dur and set(o.radyo) == {'Bu adımı geç', D.RADYO[0][1]}
    def tazele(): o.ekran = {k: v for k, v in P.ekran().items() if degisken or not k.startswith(('Selected', 'TCN CHAN Scr'))} if okunur else {}
    def bas(ts):
        for t in ts:
            c, k, lo, hi, arg, alo, ahi = TUS[t]; P.bas(t); v = 1.0 if hi > 0 else -1.0; o.arg[arg] = v
            if dinler: o.komut(c, k, v)
            tazele(); o.sn(basili); o.arg[arg] = 0.0; o.sn(1)
    tazele()
    while Sx[o.cur]['id'] != 'son':
        i = o.cur; s = Sx[i]; a = s['id']; yol.append(a); assert o.dur, a
        assert len(o.hl) == len(s['isaret']) and o.resim == s['resim'], (a, o.hl, o.resim)
        if dogrudan and a == 'giris': o.sn(3); o.flag[o.radyo[D.RADYO[0][1]]] = o.t; o.sn(2); assert o.cur == i; o.bosluk(); o.sn(1); assert Sx[o.cur]['id'] == 'uhf_ac'; continue
        o.sn(4); assert o.cur == i, ('islem yapilmadan gecti', ad, a)
        if AYR and yanlis: print(f"{a:12}", o.txt.split('\n\n')[-1][:90].replace('\n', ' | '))
        if s['bosluk']:
            if a == 'yetki': o.arg[542] = 0; o.sn(1); n = len(o.uyari); o.bosluk(); o.sn(3); assert o.cur == i and len(o.uyari) == n + 1; o.arg[542] = 1; o.sn(2)
            else: o.sn(8); assert o.cur == i; o.bosluk(); o.sn(2)
        elif a in ELLE:
            assert o.cur == i; arg, v = ELLE[a]
            if yanlis: n = len(o.uyari); o.sn(40); assert len(o.uyari) == n + 1, ('uyari yok', a)
            o.arg[arg] = v; o.sn(3)
        else:
            if yanlis and a in YANLIS:
                bas(YANLIS[a][0]); assert o.cur == i, ('yanlis tusla gecti', ad, a); n = len(o.uyari); o.sn(40); assert o.cur == i and (len(o.uyari) == n + 1 or n), ('uyari yok', a); bas(YANLIS[a][1])
                if yanlis and o.cur != i: raise AssertionError(('duzeltme adimi gecirdi', ad, a))
            for deneme in range(6):
                for t in DOGRU[a]:
                    if o.cur == i: bas([t])
                o.sn(1)
                if o.cur != i: break
        assert o.cur != i, ('takildi', ad, a, P.sayfa, P.__dict__)
    if okunur: assert (P.sayfa, P.uhf, P.vhf, P.kanal, P.mod) == ('CNI', '5', '131.00', '16', 'NAV') or dogrudan, P.__dict__
    print(f"{ad}: {len(yol)} adim tamam; uyari {len(o.uyari)}; {o.lua('return LOG[#LOG]')}"); return o, yol

for ad, f in (('bosluksuz', str), ('sola dolgulu', lambda x: x.rjust(6) if len(x) > 3 or '.' in x else x.rjust(3)), ('saga dolgulu', lambda x: x.ljust(3))): o, yol = oyna('ekran okunuyor, ' + ad, dolgu=f); assert len(yol) == N['son']
oyna('yanlis tuslar', yanlis=True)
oyna('degisen alanlar okunamiyor', degisken=False)
oyna('ekran okunamiyor, komut dinleme var', okunur=False)
oyna('ekran okunamiyor, dinleme yok, dugme konumu', okunur=False, dinler=False)
oyna('ekran okunuyor, dinleme yok', dinler=False)
oyna('dugme 3 sn basili tutuluyor', basili=3)
oyna('dugme 3 sn basili, dinleme yok', basili=3, dinler=False, okunur=False)
oyna('dogrudan alistirma', dogrudan=True)

def serbest(ad, elle=None, betik=True, gaz=.437):
    """Ders bittikten sonra ucagin serbest birakilmasi. elle: kullanici sabitlemeyi hazirlikta kendisi kaldirdi ('kalkti') veya kaldirip yeniden sabitledi ('geri')."""
    o = Oyun(G, Ucak(-193510.6, 511133.2, 914.4, 94, 138.9), {542: 1, 190: .8, 95: gaz}, betik)
    while Sx[o.cur]['id'] != 'son': o.sn(2); o.flag[950] = o.t; o.sn(1); o.arg[190] = .2 if Sx[o.cur]['id'] == 'sym_ac' else .8; o.arg[186] = 1 if Sx[o.cur]['id'] == 'sapma_norm' else 0
    o.sn(30); assert o.cur == N['son'] and o.dur; o.bosluk(); o.sn(2); assert o.cur == N['devam'] and o.dur
    o.sn(5); assert o.cur == N['devam'] and o.dur
    if gaz < .5: n = len(o.uyari); o.bosluk(); o.sn(5); assert o.cur == N['devam'] and o.dur and len(o.uyari) == n + 1 and 'Motor devri düşük' in o.uyari[-1], 'dusuk devir gecti'
    if elle: o.dur = False; o.sn(4)
    if elle == 'geri': o.dur = True; o.sn(3)
    if gaz < .5: o.arg[95] = .6
    else: o.bosluk()
    o.sn(3); assert o.cur == N['serbest'] and not o.dur, ('serbest kalmadi', ad, o.cur, o.dur)
    if betik:
        assert 'GUDAUTA MEYDANI' in o.txt and 'YÜKSEK ARAZİ' not in o.txt; ilk = o.txt.split('\n\n')[-1].replace('\n', ' / '); assert o.txt.count('UYGUN') == 1, o.txt
        o.lua('ESKI=land.getHeight land.getHeight=function(p) return p.y>ST.pos.p.z+1500 and 1200 or 21 end'); o.sn(2); assert 'YÜKSEK ARAZİ' in o.txt; o.lua('land.getHeight=ESKI')
        o.u.v = 90; o.sn(2); assert 'hız az' in o.txt; o.u.takim_kol = 1; o.sn(9); assert 'HÜCUM AÇISI' in o.txt and 'HIZ:' not in o.txt; o.u.takim_kol = 0; o.sn(9); o.u.v = 138.9
        o.u.y = 200; o.sn(2); assert 'alçaksınız' in o.txt; o.u.y = 23; o.u.yerde = True; o.sn(2); assert 'YERDESİNİZ' in o.txt; o.u.y = 914; o.u.yerde = False
    o.sn(20); assert o.cur == N['serbest'] and not o.dur; o.bosluk(); o.sn(2); assert o.cur == N['bitis'] and not o.dur and not o.hl; n = len(o.gunluk); o.sn(20); assert len(o.gunluk) == n and not o.dur, 'yazi kapanmadi'
    print(f'serbest ucus, {ad}: tamam', '| ' + ilk if betik else '')
serbest('gaz hazir', gaz=.6); serbest('gaz geride'); serbest('sabitleme elle kaldirilmis', 'kalkti'); serbest('elle kaldirilip yeniden sabitlenmis', 'geri'); serbest('betikler calismazsa', betik=False)
o = Oyun(G, Ucak(-193510.6, 511133.2, 914.4, 94, 138.9), {542: 1, 190: .8}); n = 0
while Sx[o.cur]['id'] != 'bitis':
    i = o.cur; o.sn(2); assert o.cur == i, Sx[i]['id']; o.flag[950] = o.t; o.sn(1); n += 1; assert o.cur == i + 1, ('F10 gecmedi', Sx[i]['id']); o.arg[190] = .2 if Sx[o.cur]['id'] == 'sym_ac' else .8; o.arg[186] = 1 if Sx[o.cur]['id'] == 'sapma_norm' else 0
assert not o.dur; print('F10 ile gecis tamam,', n, 'adim'); print('sesli adim', sum(f"l10n/DEFAULT/{s['id']}.ogg" in G.z.namelist() for s in Sx), '/', len(Sx))
