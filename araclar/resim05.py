"""5. dersin patern semalarini cizer: python3 araclar/resim05.py  ->  kaynak/resim/05_*.png
Yukaridan gorunus; pist dikey, inis yonu yukari. Olcekli degildir, anlatim icindir."""
import os, math
from PIL import Image, ImageDraw, ImageFont
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = 3; W, H = 440, 600
FN = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
f = lambda b: ImageFont.truetype(FN, b * K)
ZEMIN, PIST, SOLUK, YAZI = (18, 26, 38), (120, 126, 134), (92, 108, 128), (235, 240, 246)
RENK = {1: (90, 200, 250), 2: (255, 176, 32), 3: (120, 220, 120), 4: (255, 120, 90), 5: (240, 220, 90)}
CX, UST, ALT = 318, 170, 330           # pist: x, ust uc, pist basi (alt uc)
SX, R = 118, 100                       # ruzgar alti hatti x'i; donus yaricapi
def yay(cx, cy, r, a0, a1, n=60): return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
BK = ALT - 30                          # donusun basladigi yer (pist basinin hemen ilerisi)
YOL = {1: [(CX + 9, 560), (CX + 9, BK)],
       2: yay((CX + 9 + SX) / 2, BK, (CX + 9 - SX) / 2, 0, 180),
       3: [(SX, BK), (SX, 430)],
       4: yay((CX - 9 + SX) / 2, 430, (CX - 9 - SX) / 2, 180, 360),
       5: [(CX - 9, 430), (CX - 9, ALT - 14)]}
def ok(d, p, q, renk, b=9):
    a = math.atan2(q[1] - p[1], q[0] - p[0]); u = [(q[0] + b * math.cos(a), q[1] + b * math.sin(a))] + [(q[0] + b * math.cos(a + s), q[1] + b * math.sin(a + s)) for s in (2.45, -2.45)]
    d.polygon([(x * K, y * K) for x, y in u], fill=renk)
def yaz(d, x, y, t, b=14, renk=YAZI, yer='la'): d.multiline_text((x * K, y * K), t, font=f(b), fill=renk, anchor=yer if '\n' not in t else 'la', spacing=3 * K)
def ucak(d, x, y, yon, renk):
    P = [(0, -13), (3, -4), (12, 5), (12, 8), (3, 6), (3, 10), (6, 14), (-6, 14), (-3, 10), (-3, 6), (-12, 8), (-12, 5), (-3, -4)]; a = math.radians(yon)
    d.polygon([((x + px * math.cos(a) - py * math.sin(a)) * K, (y + px * math.sin(a) + py * math.cos(a)) * K) for px, py in P], fill=renk)
def ciz(ad, baslik, vurgu, ek):
    im = Image.new('RGB', (W * K, H * K), ZEMIN); d = ImageDraw.Draw(im)
    d.rectangle([(CX - 13) * K, UST * K, (CX + 13) * K, ALT * K], fill=PIST)
    for y in range(UST + 14, ALT - 20, 18): d.line([(CX * K, y * K), (CX * K, (y + 9) * K)], fill=YAZI, width=2 * K)
    for x in range(-9, 10, 6): d.line([((CX + x) * K, (ALT - 11) * K), ((CX + x) * K, (ALT - 3) * K)], fill=YAZI, width=2 * K)
    for i in sorted(YOL, key=lambda i: i in vurgu):
        renk = RENK[i] if i in vurgu else SOLUK; g = 6 if i in vurgu else 3; p = YOL[i]
        d.line([(x * K, y * K) for x, y in p], fill=renk, width=g * K, joint='curve')
        m = len(p) // 2 if len(p) > 2 else None
        if m: ok(d, p[m - 1], p[m], renk, 9 if i in vurgu else 7)
        else:
            q = (p[0][0] + (p[1][0] - p[0][0]) * .55, p[0][1] + (p[1][1] - p[0][1]) * .55); ok(d, p[0], q, renk, 9 if i in vurgu else 7)
    yaz(d, W / 2, 18, baslik, 19, YAZI, 'ma'); ek(d)
    im.resize((W, H), Image.LANCZOS).quantize(64).save(os.path.join(KOK, 'kaynak', 'resim', ad), optimize=True)
def no(d, i, x, y):
    d.ellipse([(x - 13) * K, (y - 13) * K, (x + 13) * K, (y + 13) * K], fill=RENK[i]); d.text((x * K, y * K), str(i), font=f(16), fill=ZEMIN, anchor='mm')
def genel(d):
    for i, x, y in ((1, 352, 520), (2, 222, 172), (3, 92, 375), (4, 212, 556), (5, 283, 385)): no(d, i, x, y)
    yaz(d, 372, 482, 'İLK\nYAKLAŞMA', 11, RENK[1]); yaz(d, 222, 146, 'TEPE DÖNÜŞÜ', 12, RENK[2], 'mm'); yaz(d, 14, 398, 'RÜZGÂR\nALTI', 12, RENK[3]); yaz(d, 212, 580, 'ESAS DÖNÜŞ', 12, RENK[4], 'mm'); yaz(d, 208, 402, 'SON\nYAKLAŞMA', 12, RENK[5]); yaz(d, 340, 240, 'PİST', 13)
def b1(d):
    ucak(d, CX + 9, 470, 0, YAZI); yaz(d, 14, 60, 'HIZ: 300 knot\nYÜKSEKLİK: 1550 feet\nYÖN: 325', 16, RENK[1]); yaz(d, 340, 240, 'PİST', 13); yaz(d, 128, 540, 'Pistle aynı hatta,\nalçalmadan', 14)
def b2(d):
    ucak(d, CX + 9, BK - 4, -20, YAZI); yaz(d, 14, 60, 'YATIŞ: 70 derece, SOLA\nGAZ: yüzde 80\nHIZ FRENİ: açık', 16, RENK[2]); yaz(d, 338, 296, 'BAŞLANGIÇ:\npist başının\nüzeri', 12); yaz(d, 128, 280, 'Yükseklik\ndeğişmez:\n1550 feet', 14); yaz(d, 14, 562, 'Daireyi ufuk çizgisinde tutunuz', 14)
def b3(d):
    ucak(d, SX, 372, 180, YAZI); yaz(d, 14, 60, 'İNİŞ TAKIMI: aşağı\nHÜCUM AÇISI: 11 derece\nYÜKSEKLİK: 1550 feet', 16, RENK[3])
    for a in range(0, 100, 10):
        p = lambda t: ((SX + (CX - SX) * t) * K, (430 + (ALT - 430) * t) * K); d.line([p(a / 100), p(a / 100 + .05)], fill=YAZI, width=2 * K)
    yaz(d, 14, 440, 'DÖNÜŞ\nNOKTASI', 13, RENK[4]); yaz(d, 14, 556, 'Pist başı, kanat ucunun gerisine kaydığında', 13); yaz(d, 344, 306, 'PİST\nBAŞI', 13); yaz(d, 14, 340, 'YÖN\n145', 14)
def b4(d):
    ucak(d, 137, 486, 145, YAZI); yaz(d, 14, 60, 'YATIŞ: 30-45 derece, SOLA\nHÜCUM AÇISI: 11-13 derece\nDaire: -5 çizgisinin hemen altı', 16, RENK[4]); yaz(d, 14, 418, 'BAŞI\n1550 feet', 13); yaz(d, 340, 418, 'SONU\n300-400 feet', 13); yaz(d, W / 2, 562, 'Yatış 45 dereceyi geçmez', 14, YAZI, 'mm')
def b345(d):
    for i, x, y in ((3, 92, 375), (4, 212, 556), (5, 283, 385)): no(d, i, x, y)
    yaz(d, 14, 60, '3. Takım aşağı, yavaşlama\n4. Alçalarak dönüş\n5. Düz yaklaşma ve iniş', 16); yaz(d, 14, 398, 'RÜZGÂR\nALTI', 12, RENK[3]); yaz(d, 212, 580, 'ESAS DÖNÜŞ', 12, RENK[4], 'mm'); yaz(d, 208, 402, 'SON\nYAKLAŞMA', 12, RENK[5])
os.makedirs(os.path.join(KOK, 'kaynak', 'resim'), exist_ok=True)
ciz('05_patern.png', 'İNİŞ PATERNİ', (1, 2, 3, 4, 5), genel)
ciz('05_bolum1.png', '1. İLK YAKLAŞMA', (1,), b1)
ciz('05_bolum2.png', '2. TEPE DÖNÜŞÜ', (2,), b2)
ciz('05_bolum3.png', '3. RÜZGÂR ALTI', (3,), b3)
ciz('05_bolum4.png', '4. ESAS DÖNÜŞ', (4,), b4)
ciz('05_bolum345.png', '3, 4 VE 5. BÖLÜMLER', (3, 4, 5), b345)
