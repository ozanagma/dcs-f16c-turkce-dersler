"""5. dersi oyunsuz oynatir ve paterni ucurur.  python3 araclar/sinama05.py dersler/<ders>.miz [ayrinti]"""
import sys, os, json, math
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(KOK, 'araclar'), os.path.join(KOK, 'kaynak')]
from oyun import *
import ders05 as D
Sx = D.S; N = {s['id']: i for i, s in enumerate(Sx)}; G = Gorev(sys.argv[1]); AYR = len(sys.argv) > 2
con = json.load(open(KOK + '/araclar/pos.json'))['conn']
for s in Sx:
    for h in s['isaret']: n = h if isinstance(h, str) else h[0]; assert not isinstance(n, str) or n in con, n
assert len(N) == len(Sx)
C, Sn = D._C, D._S
def ileri(u): return (u.x - D._X) * C + (u.z - D._Z) * Sn
def yan(u): return -(u.x - D._X) * Sn + (u.z - D._Z) * C
def yeni(betik=True, fuel=None):
    u = Ucak(-202674.55, 519735.09, 478.2, 331.03, 159.3)
    return Oyun(G, u, {56: .2, 57: .9, 58: .9, 59: .2, 360: 0, 105: .9, 95: .75}, betik)

def pilot(yat=68, esas=36, yon=-1, takim_gec=0, son_yuk=0, alc=0):
    """Komutlara yaklasik 1.5 sn gecikmeyle uyan pilot."""
    d = dict(id=None, t=0)
    def f(o, dt):
        u, i = o.u, Sx[o.cur]['id']
        if d['id'] != i: d.update(id=i, t=0)
        d['t'] += dt; g = d['t'] > 1.5
        yer = lambda x, h, k: x + max(-k * dt, min(k * dt, h - x))
        yatis = lambda h: setattr(u, 'yatis', yer(u.yatis, h, 60 if i in ('kir', 'dogrult') else 30)); hiz = lambda h, k: setattr(u, 'v', yer(u.v, h, k)); egim = lambda h: setattr(u, 'alc', yer(u.alc, h, 4))
        yuk = lambda h: egim(max(-6, min(6, (h - u.y) / 15)))
        if i == 'ilk': yatis(max(-20, min(20, -yan(u) / 20))); hiz(157, 3); yuk(478)
        elif i == 'kir' and g: yatis(yon * yat); hiz(110, 5.5); o.u.fren = .7; o.arg[95] = .57; egim(alc)
        elif i == 'dogrult' or i == 'takim' or i == 'ra_aoa':
            sap = (u.yon - 151 + 180) % 360 - 180; yatis(max(-40, min(40, -sap * 2))) if g or i != 'dogrult' else None; yuk(478)
            if i == 'takim' and d['t'] > 1.5 + takim_gec: u.takim_kol = 1
            hiz(78 if i == 'ra_aoa' else 100, 3.5 if i == 'ra_aoa' else 2)
        elif i == 'esas' and g:
            r = (u.yon - 331) % 360; r = 0 if r > 270 else r; k = yan(u); yatis(-esas if r > 12 else 0); hedef = (350 + 1200 * r / 180) / 3.28 + son_yuk; egim(max(-10, min(0, (hedef - u.y) / 4 - 6))); hiz(78, 2)
        elif i == 'son_yak':
            istenen = max(-25, min(25, -yan(u) / 12)); sap = (u.yon - (331 + istenen) + 180) % 360 - 180; yatis(max(-30, min(30, -sap * 2.5))); m = max(60, 150 - ileri(u)); egim(-math.degrees(math.atan2(u.y - 23, m)) if u.y > 24 else 0); hiz(76, 2)
        elif i == 'flare': yatis(0); egim(-1.6); hiz(70 if u.y > 24 else 60, 3)
        elif i in ('burun_havada', 'fren'): hiz(0, 3.5 if i == 'fren' else 2.5)
        elif i == 'pist_cik': hiz(0, 3)
    return f

def oyna(p, betik=True, dogrudan=False, sinir=400, bekle_uyari=True):
    o = yeni(betik); o.pilot = p; yol = []; onceki = None; sure = {}
    assert o.dur and set(o.radyo) == {'Bu adımı geç', D.RADYO[0][1]}
    while True:
        i = o.cur; s = Sx[i]
        if i != onceki:
            yol.append(s['id']); onceki = i; ilk = o.t
            assert len(o.hl) == len(s['isaret']), (s['id'], o.hl); assert o.resim == s['resim'], (s['id'], o.resim)
            assert o.dur == (not (N['ilk'] <= i <= N['dogrult'] or i in (N['takim'], N['ra_aoa']) or i >= N['esas'])), ('sabitleme yanlis', s['id'], o.dur)
        if s['id'] == 'son': return o, yol, sure
        if dogrudan and s['id'] == 'giris': o.sn(3); o.flag[o.radyo[D.RADYO[0][1]]] = o.t; o.sn(2); assert o.cur == i; o.bosluk(); o.sn(1); continue
        if s['bosluk'] and i < N['ilk'] or s['id'].endswith(('brif1', 'brif2')):
            konumlu = (s['arg'] or s['kosul']) and s['id'] != 'yakit_oku'
            if konumlu:
                u = len(o.uyari); o.sn(4); o.bosluk(); o.sn(3); assert o.cur == i and len(o.uyari) == u + 1, ('yanlis konumda gecti veya uyari yok', s['id'])
                if s['id'] == 'altimetre_3004': o.arg.update({56: .3, 57: 0, 58: 0, 59: .4})
                for a, lo, hi in s['arg']: o.arg[a] = (lo + hi) / 2
                o.sn(3)
            else: o.sn(12); assert o.cur == i, ('beklemeden gecti', s['id']); o.bosluk(); o.sn(2)
            assert o.cur != i, ('takildi', s['id'])
        else:
            o.sn(1)
            if s['bosluk'] and (s['id'] != 'pist_cik' or o.u.v < 1) and o.t - ilk > 6: o.bosluk()
            sure[s['id']] = o.t - ilk
            if o.t - ilk > sinir: return o, yol, sure

def rapor(ad, o, yol, sure):
    print(f"\n== {ad}: {len(yol)} adim, bitti: {Sx[o.cur]['id'] == 'son'}; sureler", {k: v for k, v in sure.items() if k not in ('degerlendirme',)})
o, yol, sure = oyna(pilot()); rapor('iyi pilot', o, yol, sure); _k = ' '.join(y for _, c, y in o.gunluk if Sx[c]['id'] == 'kir'); assert 'motor devri yüksek' in _k and 'GAZ: kısıldı' in _k; assert Sx[o.cur]['id'] == 'son' and len(yol) == len(Sx)
if AYR:
    for t, c, y in o.gunluk:
        print(t, Sx[c]['id'], '|', ' | '.join(y.split('\n\n')[-1].split('\n')))
deg = [y for t, c, y in o.gunluk if Sx[c]['id'] == 'degerlendirme'][-1]; print(deg)
assert 'ölçülemedi' not in deg and '|' not in deg
tum = ' '.join(y for _, _, y in o.gunluk); assert 'PAS GEÇİNİZ' not in tum and 'YANLIŞ YÖN' not in tum and 'KAÇIRILDI' not in tum, 'iyi pilota yanlis uyari'
for ad, kw in (('dagink: yatis 50, yukselerek', dict(yat=50, alc=3)), ('sert: yatis 78, alcalarak', dict(yat=78, alc=-3)), ('takim 25 sn gec', dict(takim_gec=25)), ('esas donus zayif', dict(esas=28)), ('son yaklasma yuksek', dict(son_yuk=150)), ('saga donen', dict(yon=1))):
    o, yol, sure = oyna(pilot(**kw)); rapor(ad, o, yol, sure); g = ' '.join(y for _, _, y in o.gunluk)
    print('   duzeltmeler:', sorted({x.split('>')[1].strip() for x in g.split('\n') if '>' in x and 'UYGUN' not in x and 'F10' not in x}))
    if kw.get('esas') == 28 or kw.get('son_yuk') or kw.get('yon'): assert 'PAS GEÇİNİZ' in g, 'bozuk yaklasmada pas gec komutu yok'
    if kw.get('yon'): assert 'YANLIŞ YÖN' in g
    if o.gunluk: print('   ', ' / '.join([y for t, c, y in o.gunluk][-1].split('\n\n')[-1].split('\n')))
o, yol, sure = oyna(pilot(), betik=False); rapor('betikler calismazsa', o, yol, sure); assert Sx[o.cur]['id'] == 'son'
o, yol, sure = oyna(pilot(), dogrudan=True); rapor('dogrudan ucus', o, yol, sure); assert yol[:2] == ['giris', 'ucus_hazir'] and Sx[o.cur]['id'] == 'son'
o = yeni(); n = 0
while Sx[o.cur]['id'] != 'son':
    i = o.cur; o.sn(2)
    if o.cur == i: o.flag[950] = o.t; o.sn(1); n += 1
    assert o.cur != i, ('F10 gecmedi', Sx[i]['id']); assert o.dur == (not (N['ilk'] <= o.cur <= N['dogrult'] or o.cur in (N['takim'], N['ra_aoa']) or o.cur >= N['esas'])), Sx[o.cur]['id']
print('\nF10 ile gecis tamam,', n, 'adim')
sesli = [s['id'] for s in Sx if f"l10n/DEFAULT/{s['id']}.ogg" in G.z.namelist()]; print('sesli adim', len(sesli), '/', len(Sx))
o = yeni(); o.lua('YAKIT=0.2'); o.sn(4); o.bosluk(); o.sn(4); assert Sx[o.cur]['id'] == 'yakit_oku' and 'YETERSİZ' in o.txt, o.txt
o.bosluk(); o.sn(4); assert Sx[o.cur]['id'] == 'yakit_oku' and any('1500 librenin' in u for u in o.uyari); print('az yakitta ders ilerlemiyor ve uyariyor')
