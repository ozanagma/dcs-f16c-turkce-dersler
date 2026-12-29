"""Ders kaynagindan (kaynak/dersNN.py) gorev dosyasi uretir.
  python3 araclar/uret.py <eski.miz> <yeni.miz> <dersNN> [ses klasoru]
Ses klasoru verilmezse eski gorevin icindeki sesler kullanilir."""
import sys, os, re, zipfile, importlib
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(KOK, 'araclar'), os.path.join(KOK, 'kaynak')]
from mizlib import *
kaynak, cikti, modul = sys.argv[1:4]
sesdir = sys.argv[4] if len(sys.argv) > 4 else None
z = zipfile.ZipFile(kaynak)
D = importlib.import_module(modul); S = D.S
KAPLAMA = 'thk_191_filo'     # her derste oyuncunun ucagi: Turk Hava Kuvvetleri, 191. Filo
F = lambda k: 1000 + k      # adim basladi
B = lambda k: 2000 + k      # bosluk basildi
M = lambda k: 4000 + k      # mandal (belirsiz kontrol)
sozluk, kaynaklar, dosyalar = {}, {}, {}
def ses(ad):
    yol = 'l10n/DEFAULT/' + ad + '.ogg'
    if sesdir:
        p = os.path.join(sesdir, ad + '.ogg')
        if not os.path.exists(p): return None
        veri = open(p, 'rb').read()
    elif yol in z.namelist(): veri = z.read(yol)
    else: return None
    kaynaklar['ResKey_Adim_' + ad] = ad + '.ogg'; dosyalar[yol] = veri
    return 'ResKey_Adim_' + ad
def resim(ad):
    yol = 'l10n/DEFAULT/' + ad; dosyalar[yol] = open(os.path.join(KOK, 'kaynak', 'resim', ad), 'rb').read()
    anahtar = 'ResKey_Resim_' + ad.split('.')[0]; kaynaklar[anahtar] = ad; return anahtar
RESIMLI = any(s.get('resim') for s in S)
SIRA = {s['id']: k for k, s in enumerate(S)}
ISARET = lambda k: [100 + 10 * k + i for i in range(len(S[k]['isaret']))]
def hedefler(k):
    """k adiminin gecebilecegi adimlar: [(ek kosullar, adim)]"""
    s = S[k]; b = [f for f, _ in s['dal']]
    return [([c_on(f)], SIRA[h]) for f, h in s['dal']] + [([c_off(f) for f in b], SIRA[s['hedef']] if s['hedef'] else k + 1)]
def baslat(k, once=None):
    s = S[k]; key = f'DictKey_ActionText_{20000 + k}'; sozluk[key] = s['metin'].replace('{YAKIT}', 'göstergede okuduğunuz değer')
    ilk = once is None
    a = [] if ilk else [a_unhl(i) for i in ISARET(once)]
    a += s['once'] + [a_clr(D.SKIP), a_set(F(k)), a_stop(), a_text(key, s.get('sure', 1000), delay=2 if ilk else 0)]
    if s['canli']: a.append(a_script(canli_script(s['metin'], [F(h) for _, h in hedefler(k)])))
    if s.get('ucus'): a.append(a_script(ucus_script(s['metin'], [F(h) for _, h in hedefler(k)], s['ucus'])))
    if RESIMLI: a.append(a_picture(resim(s['resim'])) if s.get('resim') else a_picture_stop())
    r = ses(s['id'])
    if r: a.append(a_sound(r, 2 if ilk else 0))
    a += [a_hl(i, h) for i, h in zip(ISARET(k), s['isaret'])]
    a += [a_dinle(c, 7000 + 10 * k + i, lo, hi, cihaz) for i, (cihaz, c, lo, hi, *_) in enumerate(s.get('tus') or [])]
    if s['bosluk'] or s['mandal']: a.append(a_wait(B(k)))
    return a
sozluk['DictKey_ActionRadioText_20900'] = 'Bu adımı geç'
EK_BASLANGIC = []
for i, (bayrak, yazi) in enumerate(getattr(D, 'RADYO', []), 1):      # F10 menusune ek secenekler
    sozluk[f'DictKey_ActionRadioText_{20900 + i}'] = yazi; EK_BASLANGIC.append(a_radio(f'DictKey_ActionRadioText_{20900 + i}', bayrak))
if any(s.get('ucus') for s in S): EK_BASLANGIC.append(a_script(ucus_kitapligi()))
T = list(getattr(D, 'TETIK', []))
T += [('triggerStart', 'basla ' + S[0]['id'], [], [a_cmd(816), a_radio('DictKey_ActionRadioText_20900', D.SKIP)] + EK_BASLANGIC + baslat(0))]
for k in range(len(S) - 1):
    s = S[k]; t = [c_tsf(F(k), s['enaz'])]
    ek = [c_on(B(k))] if s['bosluk'] else []
    ek += [c_arg(*x) for x in s['arg']]
    for ad, bayrak, kosullar in getattr(D, 'YARDIMCI', []):
        if ad == s['id']: T.append(('triggerOnce', f'bayrak {bayrak} {ad}', [[c_tsf(F(k), 1)] + x for x in kosullar], [a_set(bayrak)]))
    for i, (_, _, _, _, arg, alo, ahi) in enumerate(s.get('tus') or []):      # tusa basildi: komut dinleme veya dugmenin konumu
        T.append(('triggerOnce', f'tus {s["id"]} {i}', [[c_on(F(k)), c_on(7000 + 10 * k + i)], [c_on(8000 + 10 * k + i), c_arg(arg, alo, ahi)]], [a_set(6000 + 10 * k + i)]))
        T.append(('triggerOnce', f'tus serbest {s["id"]} {i}', [[c_on(F(k)), c_arg(arg, -0.3, 0.3)]], [a_set(8000 + 10 * k + i)]))      # onceki adimdan basili kalan dugme sayilmaz
    if s['mandal']:
        T.append(('triggerOnce', 'mandal ' + s['id'], [[c_tsf(F(k), 2)] + s['mandal']], [a_set(M(k))]))
        alt = [t + [c_on(M(k))], t + [c_on(B(k))]]
    elif s['kosul']: alt = [t + ek + x for x in s['kosul']]
    else: alt = [t + ek]
    alt.append([c_tsf(F(k), 1), c_on(D.SKIP)])
    if s['id'] == 'aoa': T.append(('triggerOnce', 'aoa tutuldu', [[c_on(F(k)), c_arg(15, 0.28, 0.41)]], [a_set(3001)]))
    H = hedefler(k)
    for x, h in H: T.append(('triggerOnce', f'{s["id"]} > {S[h]["id"]}', [c + x for c in alt], baslat(h, k)))
    if s['hata']:
        key = f'DictKey_ActionText_{21000 + k}'; sozluk[key] = D.HATA + s['hata']
        bitmedi = [c_off(F(h)) for _, h in H]
        kos = [c_tsf(F(k), max(2, s['enaz'])), c_on(B(k))] + bitmedi if s['bosluk'] else [c_tsf(F(k), 40)] + bitmedi
        r = ses('hata')
        T.append(('triggerOnce', 'uyari ' + s['id'], [kos], [a_text(key, 30, False)] + ([a_stop(), a_sound(r)] if r else [])))
m = z.read('mission').decode('utf8')
eski = set(re.findall(r'\["file"\] = "(ResKey_\w+)"', m))
m = replace_section(m, 'trig', lua(compile_trig(T), 1, raw=True)); m = replace_section(m, 'trigrules', lua(rules(T), 1))
m = oyuncu_ayarla(m, KAPLAMA, getattr(D, 'YAKIT_KG', None))
m = bolge_ekle(m, getattr(D, 'BOLGE', []))
m = re.sub(r'\["maxDictId"\] = \d+', '["maxDictId"] = 21999', m)
d = z.read('l10n/DEFAULT/dictionary').decode('utf8')
d = re.sub(r'\t\["(?:DictKey_ActionText_2[01]\d{3}|DictKey_ActionRadioText_209\d\d)"\] = "(?:[^"\\]|\\.)*",\n', '', d, flags=re.S)  # onceki uretimin metinleri
ek = ''.join(f'\t["{k}"] = {lua(v, 0)},\n' for k, v in sozluk.items())
son = '} -- end of dictionary'; assert d.count(son) == 1; d = d.replace(son, ek + son)
ad_key = re.search(r'\["sortie"\] = "(\w+)"', m).group(1)
d, n = re.subn(r'(\["%s"\] = )"(?:[^"\\]|\\.)*"' % ad_key, lambda x: x.group(1) + lua(D.AD, 0), d); assert n == 1
r = z.read('l10n/DEFAULT/mapResource').decode('utf8')
atilan = set()
for k in eski:
    x = re.search(r'\t\["%s"\] = "([^"]*)",\n' % k, r)
    if x: atilan.add('l10n/DEFAULT/' + x.group(1)); r = r.replace(x.group(0), '')
son = '} -- end of mapResource'; assert r.count(son) == 1
r = r.replace(son, ''.join(f'\t["{k}"] = "{v}",\n' for k, v in kaynaklar.items()) + son)
yeni = {'mission': m, 'l10n/DEFAULT/dictionary': d, 'l10n/DEFAULT/mapResource': r}
with zipfile.ZipFile(cikti, 'w', zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist():
        if i.filename in atilan or i.filename in dosyalar or i.is_dir(): continue
        if i.filename.startswith('l10n/') and not i.filename.startswith('l10n/DEFAULT/'): continue  # diger diller
        o.writestr(i.filename, yeni[i.filename].encode('utf8') if i.filename in yeni else z.read(i))
    for ad, veri in dosyalar.items(): o.writestr(ad, veri)
print('adim', len(S), 'tetik', len(T), 'ses', len(dosyalar), 'atilan eski ses', len(atilan), '->', cikti)
