"""6. dersin semalari: python3 araclar/resim06.py -> kaynak/resim/06_*.png
Kucuk ekran sayfalari oyundaki sutun/satir yerlesimiyle cizilir; degerler ornektir."""
import os
from PIL import Image, ImageDraw, ImageFont
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = 3; W = 460
FN = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'; FM = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
f = lambda b, n=FN: ImageFont.truetype(n, round(b * K))
ZEMIN, KUTU, YAZI, YESIL, DUGME = (18, 26, 38), (34, 44, 60), (235, 240, 246), (120, 255, 130), (62, 74, 94)
R = {1: (90, 200, 250), 2: (255, 176, 32), 3: (120, 220, 120), 4: (255, 95, 95), 5: (250, 240, 110), 6: (205, 150, 255)}
def tuval(h, baslik):
    im = Image.new('RGB', (W * K, h * K), ZEMIN); d = ImageDraw.Draw(im); d.text((W / 2 * K, 12 * K), baslik, font=f(18), fill=YAZI, anchor='ma'); return im, d
def kaydet(im, ad, h): im.resize((W, h), Image.LANCZOS).quantize(200, dither=Image.Dither.NONE).save(os.path.join(KOK, 'kaynak', 'resim', ad), optimize=True)
def yaz(d, x, y, t, b=13, renk=YAZI, yer='la'): d.text((x * K, y * K), t, font=f(b, FM if '▲' in t else FN), fill=renk, anchor=yer)
def no(d, x, y, i, r=10): d.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill=R[i]); d.text((x * K, y * K), str(i), font=f(12.5), fill=ZEMIN, anchor='mm')
def aciklama(d, y, satirlar):
    for i, a, b in satirlar:
        no(d, 22, y + 9, i); yaz(d, 40, y, a, 13.5, R[i]); yaz(d, 40, y + 18, b, 12); y += 42
def ekran(d, y, yazilar, kutular):
    """24 sutun x 5 satir; yazilar: (sutun, satir, metin[, ters]); kutular: (no, sutun, satir, harf)"""
    c, l, x0 = 17.6, 25, 19
    d.rounded_rectangle([10 * K, y * K, (W - 10) * K, (y + 5 * l + 14) * K], 6 * K, fill=(4, 10, 6), outline=DUGME, width=2 * K)
    for s, r, m, *t in yazilar:
        for i, h in enumerate(m):
            x, yy = x0 + c * (s + i), y + 7 + l * r
            if t: d.rectangle([x * K, yy * K, (x + c) * K, (yy + l) * K], fill=YESIL)
            if h == 'a': d.polygon([((x + c / 2 + a) * K, (yy + b) * K) for a, b in ((0, 3), (5, 10), (-5, 10))], fill=YESIL); d.polygon([((x + c / 2 + a) * K, (yy + b) * K) for a, b in ((0, 22), (5, 15), (-5, 15))], fill=YESIL)
            else: d.text(((x + c / 2) * K, (yy + l / 2) * K), h, font=f(21, FM), fill=(4, 10, 6) if t else YESIL, anchor='mm')
    for i, s, r, n in kutular:
        x, yy = x0 + c * s - 2, y + 7 + l * r; d.rounded_rectangle([x * K, yy * K, (x + c * n + 4) * K, (yy + l) * K], 4 * K, outline=R[i], width=round(2.4 * K))
def panel():
    h = 560; im, d = tuval(h, 'DÜĞME PANELİ (ICP)'); d.rounded_rectangle([40 * K, 44 * K, 420 * K, 326 * K], 10 * K, fill=KUTU)
    def b(x, y, t, renk, w=48, hh=34, alt=None):
        d.rounded_rectangle([(x - w / 2) * K, (y - hh / 2) * K, (x + w / 2) * K, (y + hh / 2) * K], 5 * K, fill=DUGME, outline=renk, width=round(2.4 * K))
        yaz(d, x, y - (6 if alt else 0), t, 13 if len(t) < 5 else 10.5, YAZI, 'mm')
        if alt: yaz(d, x, y + 9, alt, 9, renk, 'mm')
    for i, t in enumerate(('COM1', 'COM2', 'IFF', 'LIST')): b(80 + 58 * i, 72, t, R[1])
    b(322, 72, 'A-A', R[2]); b(380, 72, 'A-G', R[2])
    for i, (t, a) in enumerate((('1', 'T-ILS'), ('2', 'ALOW'), ('3', ''), ('4', 'STPT'), ('5', 'CRUS'), ('6', 'TIME'), ('7', 'MARK'), ('8', 'FIX'), ('9', 'A-CAL'))): b(112 + 58 * (i % 3), 124 + 48 * (i // 3), t, R[3], alt=a or None, hh=38)
    b(290, 124, 'RCL', R[4], hh=38); b(290, 172, 'ENTR', R[4], hh=38); b(290, 220, '0', R[3], alt='M-SEL', hh=38)
    b(74, 278, '▲▼', R[5], w=30, hh=62); d.rounded_rectangle([150 * K, 250 * K, 228 * K, 312 * K], 8 * K, fill=DUGME, outline=R[6], width=round(2.4 * K)); d.ellipse([181 * K, 273 * K, 197 * K, 289 * K], fill=R[6]); yaz(d, 168, 281, 'RTN', 9.5, YAZI, 'mm'); yaz(d, 211, 281, 'SEQ', 9.5, YAZI, 'mm')
    for y, t in ((262, '▲'), (300, '▼')): d.text((189 * K, y * K), t, font=f(10, FM), fill=YAZI, anchor='mm')
    b(290, 278, 'DRIFT', DUGME, w=50, hh=52); b(56, 124, 'SYM', DUGME, w=26, hh=40); b(404, 124, 'RET', DUGME, w=26, hh=40); b(56, 212, 'BRT', DUGME, w=26, hh=40); b(404, 212, 'CONT', DUGME, w=30, hh=40); b(360, 124, 'WX', DUGME, w=38, hh=38); b(360, 180, '▲▼', DUGME, w=28, hh=48); b(360, 250, 'GAIN', DUGME, w=44, hh=40)
    y = 338
    for i, a in ((1, 'Doğrudan sayfa açar: telsizler, tanıtma, liste'), (2, 'Ana mod: hava-hava, hava-yer'), (3, 'Ana sayfada sayfa açar, diğer sayfalarda rakam yazar'), (4, 'RCL siler, ENTR onaylar'), (5, 'Ok işaretinin yanındaki değeri artırır, azaltır'), (6, 'Veri kolu: SOL ana sayfa, SAĞ sıradaki,')): no(d, 22, y + 9, i); yaz(d, 40, y, a, 12.5); y += 30
    yaz(d, 40, y - 12, 'YUKARI-AŞAĞI oku veya yıldızları taşır', 12.5); kaydet(im.crop((0, 0, W * K, h * K)), '06_panel.png', h)
os.makedirs(os.path.join(KOK, 'kaynak', 'resim'), exist_ok=True); panel()
im, d = tuval(430, 'KÜÇÜK EKRAN: ANA SAYFA (CNI)')
ekran(d, 42, [(1, 0, 'UHF'), (6, 0, '1'), (14, 0, 'STPT'), (19, 0, 'a'), (20, 0, '2'), (1, 2, 'VHF'), (6, 2, '1'), (15, 2, '12:00:00'), (1, 4, 'M'), (19, 4, 'T'), (20, 4, '1'), (23, 4, 'X')], [(1, 1, 0, 11), (2, 1, 2, 11), (3, 14, 0, 9), (4, 15, 2, 8), (5, 19, 4, 5)])
aciklama(d, 196, [(1, 'BİRİNCİ TELSİZ (UHF)', 'Seçili kanal veya frekans'), (2, 'İKİNCİ TELSİZ (VHF)', 'Seçili kanal veya frekans'), (3, 'ROTA NOKTASI (STPT)', 'Ok işareti: artırma tuşu bu değeri değiştirir'), (4, 'SİSTEM SAATİ', 'Dünya saati (Türkiye saatinden 3 saat geri)'), (5, 'TACAN KANALI', 'Seyrüsefer istasyonu')]); kaydet(im, '06_ana.png', 430)
im, d = tuval(390, 'BİRİNCİ TELSİZ SAYFASI (COM 1)')
ekran(d, 42, [(5, 0, 'UHF'), (13, 0, 'BOTH'), (2, 1, '1'), (13, 2, '*', 1), (20, 2, '*', 1), (2, 3, 'PRE     a'), (7, 3, '1'), (5, 4, '305.00'), (17, 3, 'TOD'), (18, 4, 'NB')], [(1, 2, 1, 6), (2, 13, 2, 8), (3, 2, 3, 9)])
aciklama(d, 196, [(1, 'ŞU ANDA DİNLENEN', 'Kanal numarası veya frekans'), (2, 'GİRİŞ ALANI', 'Yazdığınız rakam yıldızların arasına girer'), (3, 'KAYITLI KANALLAR (PRE)', 'Altındaki sayı, o kanalın frekansıdır')])
yaz(d, 14, 332, 'Sıra: rakamı yaz  >  ENTR ile onayla', 14, YAZI); yaz(d, 14, 354, 'Yanlış yazarsanız: RCL ile sil', 14, YAZI); kaydet(im, '06_uhf.png', 390)
im, d = tuval(400, 'TACAN VE ILS SAYFASI (T-ILS)')
ekran(d, 42, [(1, 0, 'TCN'), (5, 0, 'T/R'), (13, 0, 'ILS'), (18, 0, 'ON'), (4, 3, '*', 1), (8, 3, '*', 1), (0, 2, 'BCN'), (0, 3, 'CHAN'), (5, 3, '16'), (0, 4, 'BAND'), (5, 4, 'X(0)'), (12, 3, 'FRQ'), (17, 3, '108.10'), (12, 4, 'CRS'), (17, 4, '0')], [(1, 1, 0, 10), (2, 0, 3, 9), (3, 0, 4, 9), (4, 12, 3, 11)])
aciklama(d, 196, [(1, 'ÇALIŞMA BİÇİMİ', 'Veri kolu SAĞA (SEQ) itilince değişir'), (2, 'KANAL (CHAN)', 'Yıldızlar buradayken yazılır'), (3, 'BANT (X veya Y)', '0 ve ENTR ile değişir; bu derste değiştirilmez'), (4, 'ILS FREKANSI', 'Aletli iniş sistemi; ayrı bir dersin konusu')]); kaydet(im, '06_tacan.png', 400)
