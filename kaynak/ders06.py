"""6. ders: on panel (ICP) ve kucuk veri ekrani (DED).
Ucak ders boyunca havada sabittir; ders bitince istenirse serbest birakilir. Tus adimlarinda once EKRANDAKI SONUC kontrol edilir (c_yazi);
oyun ekran yazisini vermiyorsa tusa basildigi kontrol edilir."""
import math
from ortak import *
AD = "6. Ders: Ön Panel Kontrolleri"
ALISTIRMA = 951
RADYO = [(ALISTIRMA, "Doğrudan telsiz alıştırmasına geç (ilk ekranda)")]
SAYFA = 5100                                             # bayrak: ekrandaki sayfanin numarasi (SAYFALAR sirasi)
EKRAN, UHF_OK, VHF_OK, NOKTA_OK, TCN_OK = 3010, 3011, 3012, 3013, 3014   # yazi okunabiliyor mu

# --- kucuk ekrandaki alanlarin yeri: sutun, satir, harf (oyunun DED_utilities.lua olculeri) ---
def alan(sutun, satir, harf, ek=0.005):
    px = 0.078994 / 192; x = (-100 + 8 * sutun + 4 + 4 * harf) * px; y = (13 * satir + 6.5 - 32.5) * px
    return (round(0.637 - 0.294 * y, 4), round(-0.104 - 0.956 * y, 4), round(0.141 + x, 4), 0.004, round(13 * px + 0.002, 4), round(8 * harf * px + ek, 4))
DED = ("PTR-DED-CENTER", 0.09)
ICP = ("PTR-ICP-BTN-NMB6-177", 0.13)
MFD_SAG = ("PTR-MFCD-R-CENTER", 0.12)

# --- tuslar: (cihaz 17 = on panel, komut, komut degeri, kokpit argumani ve araligi) ---
def _t(komut, arg, yon=1): return (17, komut, 0.5, 1.5, arg, 0.5, 1) if yon > 0 else (17, komut, -1.5, -0.5, arg, -1, -0.5)
T0, T1, T2, T3, T4, T5, T9 = _t(3002, 182), _t(3003, 171), _t(3004, 172), _t(3005, 173), _t(3006, 175), _t(3007, 176), _t(3011, 181)
COM1, COM2, LIST, ENTR, RCL, AA, AG = _t(3012, 165), _t(3013, 166), _t(3015, 168), _t(3016, 178), _t(3017, 174), _t(3018, 169), _t(3019, 170)
ARTI, EKSI, RTN, SEQ, ASAGI = _t(3030, 183), _t(3031, 183, -1), _t(3032, 184, -1), _t(3033, 184), _t(3035, 185, -1)
def dugme(n): return "PTR-ICP-BTN-" + n
K_ARTI, K_EKSI, K_RTN, K_SEQ, K_ASAGI = "PTR-ICP-RS-OFF-UP-183", "PTR-ICP-RS-OFF-DN-183", "PTR-ICP-TMB-RTN-184", "PTR-ICP-TMB-SEQ-184", "PTR-ICP-TMB-RTNSEQ-DN-185"

# --- sayfalar: (ad, [(eleman, yazi)]) ---
SAYFALAR = [("ANA SAYFA", [("VHF Label", "VHF")]), ("BİRİNCİ TELSİZ (UHF) SAYFASI", [("TOD Label", "TOD")]), ("İKİNCİ TELSİZ (VHF) SAYFASI", [("COM 2 Mode", "VHF")]),
            ("DOST-DÜŞMAN TANITMA (IFF) SAYFASI", [("IFF label", "IFF")]), ("LİSTE", [("LIST Label", "LIST")]), ("TACAN VE ILS SAYFASI", [("TCN Label", "TCN")]),
            ("ALÇAK İRTİFA UYARISI SAYFASI", [("ALOW label", "ALOW")]), ("ROTA NOKTASI SAYFASI", [("STEERPOINT LABEL", "STPT")]), ("SEYİR SAYFASI", [("CRUS_MODE", "CRUS")]),
            ("SAAT SAYFASI", [("TIME_label", "TIME")]), ("İŞARET NOKTASI SAYFASI", [("MARK", "MARK")]), ("KONUM DÜZELTME SAYFASI", [("FIX_SENSORS", "FIX")]),
            ("YÜKSEKLİK AYARI SAYFASI", [("ACAL_SENSORS", "ACAL"), ("AUTO_ACAL", "AUTO ACAL")])]
def sayfa(ad): return [[c_yazi(*e)] for a, es in SAYFALAR if a.startswith(ad) for e in es]
ANA, S_UHF, S_VHF, S_LIST, S_TCN, S_ALOW, S_CRUS = (sayfa(x) for x in ("ANA", "BİRİNCİ", "İKİNCİ", "LİSTE", "TACAN", "ALÇAK", "SEYİR"))
def yazi(eleman, degerler, en): return [[c_yazi(e, y)] for e in ([eleman] if isinstance(eleman, str) else eleman) for d in degerler for y in dolgulu(d, en)]
UHF = lambda *d: yazi("Selected UHF Frequency", d, 6)
VHF = lambda *d: yazi("Selected VHF Frequency", d, 6)
NOKTA = lambda *d: yazi("Selected Steerpoint", d, 3)
TCN = lambda *d: yazi("TCN CHAN Scratchpad", d, 4)      # onaylanmamis deger ters renkli ayri bir alandadir (.._inv), sayilmaz
TETIK = [('triggerOnce', 'ekran okunuyor', ANA, [a_set(EKRAN)])]
TETIK += [('triggerOnce', f'{ad} okunuyor', [[c_on(EKRAN)] + x for x in k], [a_set(b)]) for ad, b, k in
          (("uhf", UHF_OK, UHF("1", "2", "3", "305.00")), ("vhf", VHF_OK, VHF("1", "2", "3", "127.00")), ("nokta", NOKTA_OK, NOKTA(*"123456")), ("tacan", TCN_OK, TCN("1")))]
TETIK += [('triggerFront', f'sayfa {ad}', [[c_on(EKRAN), c_yazi(*e)] for e in es], [a_deger(SAYFA, i)]) for i, (ad, es) in enumerate(SAYFALAR, 1)]
CANLI = "local a={" + ','.join(f"'{ad}'" for ad, _ in SAYFALAR) + "} local v=tonumber(trigger.misc.getUserFlag('5100')) or 0 if a[v] then return 'ŞU AN KÜÇÜK EKRANDA: '..a[v] end return nil"

S, adim = adimlar()
def tusla(id, metin, ses, isaret, tus, ekran=None, sart=False, deger=None, hata=None, enaz=1, resim=None):
    """Tus adimi. ekran: beklenen yazi (yoksa yalniz tus). sart: yazi tek basina yetmez, tusa da basilmis olmali.
    deger=(bayrak, sayfa): bu alan okunamiyorsa dogru sayfa ve tus yeterlidir."""
    P = [c_on(6000 + 10 * len(S) + i) for i in range(len(tus))]
    if ekran is None: k = [P]
    else:
        k = [[c_on(EKRAN)] + (P if sart else []) + e for e in ekran] + [[c_off(EKRAN)] + P]
        if deger: k += [[c_on(EKRAN), c_off(deger[0])] + x + P for x in deger[1]]
    adim(id, metin + OTO.replace("Konum", "İşlem"), ses, isaret, kosul=k, tus=tus, hata=hata, enaz=enaz, resim=resim, ucus=CANLI)

# ---------------------------------------------------------------- 1. PANELI TANIMA
adim("giris",
 "6. DERS BRİFİNGİ: ÖN PANEL KONTROLLERİ\n\nKartal 1, burası Öğretmen Pilot. Bugünkü göreviniz, ön panelden telsiz ve seyrüsefer bilgisi girmektir. Uçak ders boyunca havada SABİTTİR; uçurmanız gerekmez.\n\n- Her adımda basılacak düğme kutuyla gösterilir.\n- Sonuç küçük ekrandan okunur ve ders kendiliğinden ilerler.\n- Düğmeye sol tıklayınız ve yarım saniye basılı tutunuz.\n- Bir adımı atlamak için: telsiz menüsü ([\\], Türkçe klavyede Enter'ın solundaki virgül tuşu) > F10 > \"Bu adımı geç\".\n- Tekrar çalışıyorsanız: F10 > \"Doğrudan telsiz alıştırmasına geç\" seçiniz, ardından [BOŞLUK ÇUBUĞU]'na basınız." + BOS,
 "Kartal Bir, burası öğretmen pilot. Bugünkü göreviniz, ön panelden telsiz ve seyrüsefer bilgisi girmektir. Uçak ders boyunca havada sabittir, uçurmanız gerekmez. Basılacak düğmeler kutuyla gösterilecek, sonucu ekrandan birlikte teyit edeceğiz. Hazır olduğunuzda boşluk çubuğuna basınız.",
 bosluk=True, enaz=3, dal=[(ALISTIRMA, "uhf_ac")])

adim("panel",
 "TANITIM 1/4: ÖN PANEL VE KÜÇÜK EKRAN\n\nYERİ: Tam karşınızda, ön cam göstergesinin hemen altında.\n- SOLDAKİ büyük kutu: DÜĞME PANELİ (ICP). Bilgiyi buradan girersiniz.\n- SAĞDAKİ küçük kutu: KÜÇÜK VERİ EKRANI (DED). Sonucu buradan okursunuz.\n\nYAKINLAŞTIRMA: Fare tekerleğini, imleç bir düğmenin üzerinde değilken çeviriniz. Yazılar okunana kadar yaklaşınız.\n\nNEDEN: Telsiz, rota ve iniş yardımcıları tek yerden ayarlanır; başınızı kokpitin içine eğmeniz gerekmez." + BOS,
 "Ön panel tam karşınızda, ön cam göstergesinin hemen altındadır. Solda düğme paneli, sağda küçük veri ekranı bulunur. Bilgiyi düğmelerden girer, sonucu ekrandan okursunuz. Fare tekerleğiyle yazılar okunana kadar yaklaşınız.",
 [ICP, DED], bosluk=True, resim="06_panel.png")

adim("yetki",
 "TANITIM 2/4: PANEL YETKİSİ\n\nYERİ: Sol konsol, gaz kolunun gerisindeki panel. Üzerinde C & I yazan döner düğme.\n- UFC: Telsiz ve tanıtma sistemi ÖN PANELDEN kumanda edilir. Normal konum budur.\n- BACKUP: Ön panel arızalanırsa seçilen YEDEK konum.\n\nİŞLEM: Düğmenin UFC konumunda olduğunu teyit ediniz." + YAP,
 "Sol konsolda, gaz kolunun gerisindeki panelde bulunan yetki düğmesine bakınız. Düğme, ön panel konumunda olmalıdır. Yedek konum yalnızca ön panel arızalandığında kullanılır. Teyit edip boşluk çubuğuna basınız.",
 ["PTR-AUXCOM-TMB-CNI-542"], bosluk=True, arg=[(542, 0.7, 1.3)],
 hata="C & I düğmesi UFC konumunda değil. Düğmenin üzerine gelip sağ veya sol tıklayarak UFC konumuna getiriniz.")

adim("ana_sol",
 "TANITIM 3/4: ANA SAYFA, SOL TARAF\n\nKüçük ekranda açılışta ANA SAYFA (CNI) görünür. Kutuyla işaretli iki satır:\n- UHF: BİRİNCİ telsiz. Yanındaki rakam seçili kanaldır.\n- VHF: İKİNCİ telsiz. Yanındaki rakam seçili kanaldır.\n\nKanal, önceden kaydedilmiş frekanstır; radyodaki kayıtlı istasyonlar gibidir. Üç haneli ve noktalı bir sayı görürseniz (örneğin 305.00) o, frekansın kendisidir." + BOS,
 "Küçük ekranda ana sayfa görünür. Sol üstte birinci telsiz, onun altında ikinci telsiz yer alır. Yanlarındaki rakam, seçili kanaldır. Kanal, önceden kaydedilmiş frekans demektir.",
 [alan(1, 0, 11), alan(1, 2, 11)], bosluk=True, resim="06_ana.png")

adim("ana_sag",
 "TANITIM 4/4: ANA SAYFA, SAĞ TARAF\n\n- STPT: Seçili ROTA NOKTASI. Uçağın sizi yönelttiği noktanın numarasıdır.\n- Yanındaki yukarı-aşağı OK işareti: Bu değer artırma-azaltma tuşuyla değiştirilebilir, demektir.\n- Orta satırdaki saat: Sistem saati. Dünya saatini gösterir; Türkiye saatinden 3 saat geridir.\n- Sağ altta T harfi: TACAN kanalı. TACAN, yer istasyonunun yönünü ve uzaklığını veren seyrüsefer yardımcısıdır.\n\nHangi sayfada olursanız olunuz, sonunda bu ana sayfaya döneceksiniz." + BOS,
 "Sağ üstte seçili rota noktası bulunur. Yanındaki ok işareti, bu değerin artırma azaltma tuşuyla değiştirilebileceğini gösterir. Ortada sistem saati, sağ altta seyrüsefer istasyonunun kanalı yer alır.",
 [alan(14, 0, 9), alan(15, 2, 8), alan(19, 4, 5)], bosluk=True, resim="06_ana.png")

# ---------------------------------------------------------------- 2. ANA MOD
tusla("hava_bas",
 "ANA MOD: HAVA-HAVA\n\nYERİ: Düğme panelinin üst sırasında, sağdan ikinci düğme: A-A (hava-hava).\n\nİŞLEM: A-A düğmesine BİR KEZ basınız.\n\nNEDEN: Tek düğmeyle ön cam göstergesi, radar ve silah ekranı hava muharebesine göre düzenlenir.",
 "Üst sırada sağdan ikinci düğme, hava hava modudur. Bir kez basınız.",
 [dugme("AA-169")], [AA], hata="A-A düğmesine basıldığı görülmedi. Üst sırada sağdan ikinci düğmeye sol tıklayınız ve yarım saniye basılı tutunuz.")

adim("hava_bak",
 "ANA MOD DEĞİŞTİ: FARKI İNCELEYİNİZ\n\n- ÖN CAM GÖSTERGESİ: Nişan işaretleri belirdi.\n- SAĞ EKRAN: Harita yerine silah sayfası (SMS) açıldı.\n\nBaşlangıçtaki moda SEYRÜSEFER (NAV) denir. İniş ve yol uçuşu bu modda yapılır." + BOS,
 "Farkı inceleyiniz. Ön cam göstergesinde nişan işaretleri, sağ ekranda silah sayfası belirdi. Başlangıçtaki mod, seyrüsefer moduydu.",
 [HUD, MFD_SAG], bosluk=True, enaz=2)

tusla("hava_geri",
 "ANA MOD: SEYRÜSEFERE DÖNÜŞ\n\nKURAL: Aynı ana mod düğmesine İKİNCİ KEZ basınca seyrüsefer moduna dönülür.\n\nYERİ: Aynı düğme, A-A.\nİŞLEM: A-A düğmesine yeniden BİR KEZ basınız. Sağ ekranda harita geri gelmelidir.",
 "Aynı düğmeye ikinci kez basınca seyrüsefer moduna dönülür. Düğmeye yeniden basınız.",
 [dugme("AA-169"), MFD_SAG], [AA], hata="A-A düğmesine ikinci kez basıldığı görülmedi. Aynı düğmeye bir kez daha sol tıklayınız.")

tusla("yer_bas",
 "ANA MOD: HAVA-YER\n\nYERİ: Üst sıranın en sağındaki düğme: A-G (hava-yer).\n\nİŞLEM: A-G düğmesine BİR KEZ basınız. Ön cam göstergesi ve sağ ekran bu kez yer hedeflerine göre düzenlenir.",
 "Üst sıranın en sağındaki düğme, hava yer modudur. Bir kez basınız.",
 [dugme("AG-170")], [AG], hata="A-G düğmesine basıldığı görülmedi. Üst sıranın en sağındaki düğmeye sol tıklayınız.")

tusla("yer_geri",
 "ANA MOD: YENİDEN SEYRÜSEFER\n\nYERİ: Aynı düğme, A-G.\nİŞLEM: A-G düğmesine İKİNCİ KEZ basınız ve sağ ekranda haritanın geri geldiğini teyit ediniz.",
 "Aynı düğmeye ikinci kez basınız ve haritanın geri geldiğini teyit ediniz.",
 [dugme("AG-170"), MFD_SAG], [AG], hata="A-G düğmesine ikinci kez basıldığı görülmedi. Aynı düğmeye bir kez daha sol tıklayınız.")

# ---------------------------------------------------------------- 3. SAYFALAR ARASINDA GEZINME
tusla("liste_ac",
 "SAYFA AÇMA 1/6: DOĞRUDAN SAYFA DÜĞMELERİ\n\nYERİ: Üst sıradaki ilk dört düğme: COM 1 (birinci telsiz), COM 2 (ikinci telsiz), IFF (dost-düşman tanıtma) ve LIST (liste).\n\nKURAL: Bu dört düğme HER sayfadan çalışır ve kendi sayfasını hemen açar.\n\nİŞLEM: LIST düğmesine basınız.",
 "Üst sıradaki ilk dört düğme, hangi sayfada olursanız olun kendi sayfasını açar. Dördüncü düğmeye, listeye basınız.",
 [dugme("LIST-168"), DED], [LIST], S_LIST, hata="Küçük ekranda LIST sayfası görünmüyor. Üst sırada soldan dördüncü düğmeye, LIST'e basınız.")

tusla("liste_kapat",
 "SAYFA AÇMA 2/6: AYNI DÜĞMEYLE GERİ\n\nEkranda daha seyrek kullanılan sayfaların listesi var. Numarasına basılan sayfa açılır; şimdilik gerekmiyor.\n\nKURAL: Doğrudan sayfa düğmesine İKİNCİ KEZ basınca önceki sayfaya dönülür.\n\nYERİ: Aynı düğme, üst sırada soldan dördüncü.\nİŞLEM: LIST düğmesine yeniden basınız. Ana sayfa geri gelmelidir.",
 "Aynı düğmeye ikinci kez basınca önceki sayfaya dönülür. Liste düğmesine yeniden basınız.",
 [dugme("LIST-168"), DED], [LIST], ANA, hata="Ana sayfa görünmüyor. LIST düğmesine bir kez daha basınız.")

tusla("alcak_ac",
 "SAYFA AÇMA 3/6: RAKAM DÜĞMELERİ\n\nRakam düğmelerinin üzerinde küçük yazılar vardır: 1 T-ILS, 2 ALOW, 4 STPT, 5 CRUS... Her biri bir sayfa adıdır.\n\nKURAL: Rakam düğmeleri YALNIZCA ANA SAYFADA sayfa açar. Başka bir sayfada rakam yazar.\n\nYERİ: Rakamların üst sırasında ikinci düğme.\nİŞLEM: 2 (ALOW) düğmesine basınız. ALOW, alçak irtifa uyarısıdır.",
 "Rakam düğmeleri ana sayfada sayfa açar, başka sayfada rakam yazar. İki numaralı düğmeye basarak alçak irtifa uyarısı sayfasını açınız.",
 [dugme("NMB2-172"), DED], [T2], S_ALOW, hata="Küçük ekranda ALOW sayfası görünmüyor. Önce ana sayfada olmalısınız: veri kolunu sola, RTN konumuna alınız, ardından 2 düğmesine basınız.")

tusla("rtn",
 "SAYFA AÇMA 4/6: VERİ KOLU, ANA SAYFAYA DÖNÜŞ\n\nYERİ: Düğme panelinin alt orta kısmındaki küçük kol. Dört yöne itilir. Solunda RTN (geri), sağında SEQ (sıradaki) yazar.\n\nİŞLEM: Kolun SOL yanına, RTN'ye tıklayınız.\n\nEN ÖNEMLİ KURAL: Kaybolduğunuzda kolu sola itiniz. Her sayfadan ana sayfaya dönersiniz.\n\nNOT: Kılavuzlarda bu kolun adı DCS'tir (Data Control Switch); oyunun adıyla ilgisi yoktur.",
 "Panelin alt orta kısmındaki küçük kola, veri kolu denir. Kolu sola itiniz. Kaybolduğunuzda her zaman bunu yapınız. Her sayfadan ana sayfaya dönersiniz.",
 [K_RTN, DED], [RTN], ANA, hata="Ana sayfa görünmüyor. Panelin altındaki küçük kolun SOL yanına, RTN yazısının olduğu tarafa tıklayınız.")

tusla("seyir_ac",
 "SAYFA AÇMA 5/6: ALT SAYFALAR\n\nYERİ: Rakamların ikinci sırasında ortadaki düğme.\nİŞLEM: 5 (CRUS) düğmesine basınız. CRUS, seyir hesapları sayfasıdır: menzil, varış saati, en tutumlu hız.",
 "Beş numaralı düğmeye basarak seyir sayfasını açınız.",
 [dugme("NMB5-176"), DED], [T5], S_CRUS, hata="Küçük ekranda CRUS sayfası görünmüyor. Kolu sola iterek ana sayfaya dönünüz, ardından 5 düğmesine basınız.")

tusla("seyir_seq",
 "SAYFA AÇMA 6/6: SIRADAKİ ALT SAYFA\n\nSeyir sayfasının dört alt sayfası vardır: TOS (varış saati), RNG (menzil), HOME (üsse dönüş), EDR (havada kalma süresi).\n\nYERİ: Aynı veri kolu, bu kez SAĞ yanı: SEQ.\nİŞLEM: Kolu SAĞA itiniz. Ekranın üstünde RNG (menzil) yazana kadar tekrarlayınız.",
 "Aynı kolu bu kez sağa itiniz. Kol sağa itildikçe sıradaki alt sayfa açılır. Ekranın üstünde menzil sayfasını görünce durunuz.",
 [K_SEQ, alan(13, 0, 4)], [SEQ], [[c_yazi("RNG_MODE", "RNG")], [c_yazi("RNG_MODE_inv", "RNG")]], hata="Ekranın üstünde RNG yazısı görünmüyor. Veri kolunun SAĞ yanına, SEQ'e birer kez tıklayınız ve her tıklamadan sonra yazıyı okuyunuz.")

tusla("seyir_rtn",
 "ANA SAYFAYA DÖNÜNÜZ\n\nYERİ: Veri kolunun SOL yanı, RTN.\nİŞLEM: Kolu sola itiniz.",
 "Kolu sola iterek ana sayfaya dönünüz.",
 [K_RTN, DED], [RTN], ANA, hata="Ana sayfa görünmüyor. Veri kolunun SOL yanına, RTN'ye tıklayınız.")

# ---------------------------------------------------------------- 4. ARTIRMA AZALTMA
tusla("nokta_arti",
 "DEĞER DEĞİŞTİRME 1/2: ARTIRMA\n\nYERİ: Panelin sol alt köşesinde, üst ucu yukarı, alt ucu aşağı ok işaretli uzun tuş.\n\nAna sayfada ok işareti şu anda STPT'nin (rota noktası) yanındadır; tuş bu değeri değiştirir.\n\nİŞLEM: Tuşun ÜST ucuna, rota noktası 3 olana kadar birer kez basınız.",
 "Panelin sol alt köşesindeki artırma azaltma tuşunun üst ucuna basınız. Sağ üstteki rota noktası üç olunca durunuz.",
 [K_ARTI, alan(14, 0, 9)], [ARTI], NOKTA("3"), deger=(NOKTA_OK, ANA), hata="Rota noktası 3 değil. Tuşun üst ucu artırır, alt ucu azaltır. Birer kez basıp sağ üstteki rakamı okuyunuz. Ok işareti STPT'nin yanında değilse veri kolunu aşağı iterek oraya taşıyınız.")

tusla("nokta_eksi",
 "DEĞER DEĞİŞTİRME 2/2: AZALTMA\n\nYERİ: Aynı tuşun ALT ucu.\nİŞLEM: Rota noktası 2 olana kadar birer kez basınız.\n\nNEDEN: Uçuşta sıradaki noktaya geçmek için en sık kullanılan yol budur.",
 "Şimdi tuşun alt ucuna basarak rota noktasını iki yapınız.",
 [K_EKSI, alan(14, 0, 9)], [EKSI], NOKTA("2"), deger=(NOKTA_OK, ANA), hata="Rota noktası 2 değil. Tuşun alt ucuna birer kez basıp sağ üstteki rakamı okuyunuz.")

# ---------------------------------------------------------------- 5. BIRINCI TELSIZ: KANAL
tusla("uhf_ac",
 "BİRİNCİ TELSİZ 1/5: SAYFAYI AÇMA\n\nDURUM: Radar kontrol uçağı (AWACS) sizi 2. KANALDA bekliyor.\n\nYERİ: Üst sıranın en solundaki düğme: COM 1.\nİŞLEM: COM 1 düğmesine basınız.",
 "Radar kontrol uçağı sizi ikinci kanalda bekliyor. Üst sıranın en solundaki düğmeyle birinci telsiz sayfasını açınız.",
 [dugme("COM1-165"), DED], [COM1], S_UHF, hata="Birinci telsiz sayfası görünmüyor. Üst sıranın en solundaki COM 1 düğmesine basınız.")

adim("uhf_oku",
 "BİRİNCİ TELSİZ 2/5: SAYFAYI OKUMA\n\nİki kutuya bakınız:\n- SOL ÜST: Telsizin şu anda dinlediği kanal veya frekans.\n- SAĞ ORTA, iki YILDIZ (*) arasındaki boş alan: GİRİŞ ALANI.\n\nKURAL: Yıldızlar neredeyse, yazdığınız rakam oraya girer." + BOS,
 "Sol üstte, telsizin dinlediği kanal yazar. Sağ ortada iki yıldız arasındaki boş alan, giriş alanıdır. Yıldızlar neredeyse, yazdığınız rakam oraya girer.",
 [alan(2, 1, 6), alan(13, 2, 8)], bosluk=True, enaz=2, resim="06_uhf.png")

tusla("uhf_yaz",
 "BİRİNCİ TELSİZ 3/5: KANALI YAZMA\n\nBu sayfada rakam düğmeleri artık rakam yazar.\n\nYERİ: Rakamların üst sırasında ikinci düğme.\nİŞLEM: 2 düğmesine BİR KEZ basınız. Rakam, yıldızların arasında belirir.",
 "Bu sayfada düğmeler rakam yazar. İki düğmesine bir kez basınız.",
 [dugme("NMB2-172"), alan(13, 2, 8)], [T2], hata="2 düğmesine basıldığı görülmedi. Düğmeye sol tıklayınız ve yarım saniye basılı tutunuz.", resim="06_uhf.png")

tusla("uhf_onay",
 "BİRİNCİ TELSİZ 4/5: ONAYLAMA\n\nKURAL: Yazılan rakam, ENTR (onay) düğmesine basılmadan geçerli olmaz.\n\nYERİ: Rakamların sağındaki sütunda, ortadaki ENTR düğmesi.\nİŞLEM: ENTR düğmesine basınız. Ekran ana sayfaya döner ve UHF satırında 2 yazar.",
 "Yazılan rakam onaylanmadan geçerli olmaz. Rakamların sağındaki onay düğmesine basınız. Ana sayfada birinci telsizin yanında iki yazacaktır.",
 [dugme("ENTR-178"), alan(1, 0, 11)], [ENTR], UHF("2"), deger=(UHF_OK, ANA), hata="UHF satırında 2 yazmıyor. Baştan deneyiniz: veri kolunu sola (RTN) itiniz, ardından sırasıyla COM 1, 2 ve ENTR düğmelerine basınız.")

tusla("uhf_ok",
 "BİRİNCİ TELSİZ 5/5: OKU TELSİZE TAŞIMA\n\nKanalı ana sayfadan da değiştirebilirsiniz; bunun için ok işaretinin UHF satırında olması gerekir.\n\nYERİ: Veri kolunun ALT yanı.\nİŞLEM: Kolu AŞAĞI itiniz. Ok işareti UHF satırına gelene kadar birer kez tekrarlayınız.",
 "Kanalı ana sayfadan da değiştirebilirsiniz. Veri kolunu aşağı iterek ok işaretini birinci telsizin satırına getiriniz.",
 [K_ASAGI, alan(1, 0, 11)], [ASAGI], [[c_yazi("UHF IncDecSymbol", "a")]], sart=True, hata="Ok işareti UHF satırında değil. Veri kolunun ALT yanına birer kez tıklayınız ve oku izleyiniz.")

tusla("uhf_arti",
 "KANALI ANA SAYFADAN DEĞİŞTİRME\n\nYERİ: Sol alt köşedeki artırma tuşunun ÜST ucu.\nİŞLEM: UHF satırında 3 yazana kadar birer kez basınız.\n\nNEDEN: Sayfa açmadan, iki saniyede kanal değiştirmiş olursunuz.",
 "Artırma tuşunun üst ucuna basarak birinci telsizi üçüncü kanala alınız.",
 [K_ARTI, alan(1, 0, 11)], [ARTI], UHF("3"), deger=(UHF_OK, ANA), hata="UHF satırında 3 yazmıyor. Ok işareti UHF'nin yanında olmalıdır; değilse veri kolunu aşağı iterek taşıyınız. Artırma tuşunun üst ucu artırır, alt ucu azaltır.")

# ---------------------------------------------------------------- 6. IKINCI TELSIZ: FREKANS VE SILME
tusla("vhf_ac",
 "İKİNCİ TELSİZ 1/4: SAYFAYI AÇMA\n\nDURUM: Bu kez kanal numarası yok, yalnızca frekans verildi: 131.00.\n\nYERİ: Üst sırada soldan ikinci düğme: COM 2.\nİŞLEM: COM 2 düğmesine basınız.",
 "Bu kez kanal değil, frekans girilecek. Yüz otuz bir nokta sıfır sıfır. Üst sırada soldan ikinci düğmeyle ikinci telsiz sayfasını açınız.",
 [dugme("COM2-166"), DED], [COM2], S_VHF, hata="İkinci telsiz sayfası görünmüyor. Üst sırada soldan ikinci düğmeye, COM 2'ye basınız.")

tusla("vhf_yanlis",
 "İKİNCİ TELSİZ 2/4: BİLEREK YANLIŞ YAZMA\n\nSilmeyi öğrenmek için önce yanlış bir rakam yazacağız.\n\nYERİ: Rakamların alt sırasında, 8 ile 0 arasındaki düğme.\nİŞLEM: 9 düğmesine BİR KEZ basınız.",
 "Silmeyi öğrenmek için bilerek yanlış bir rakam yazacağız. Dokuz düğmesine bir kez basınız.",
 [dugme("NMB9-181"), alan(13, 2, 8)], [T9], hata="9 düğmesine basıldığı görülmedi. Düğmeye sol tıklayınız ve yarım saniye basılı tutunuz.")

tusla("vhf_sil",
 "İKİNCİ TELSİZ 3/4: SİLME\n\nYERİ: Rakamların sağındaki sütunda, en üstteki RCL düğmesi.\n- BİR KEZ basınca son rakam silinir.\n- İKİNCİ KEZ basınca giriş tümüyle iptal edilir, eski değer geri gelir.\n\nİŞLEM: RCL düğmesine BİR KEZ basınız. 9 rakamı silinir.",
 "Onay düğmesinin hemen üstündeki silme düğmesine bir kez basınız. Son yazılan rakam silinir.",
 [dugme("RCL-174"), alan(13, 2, 8)], [RCL], hata="RCL düğmesine basıldığı görülmedi. ENTR'nin hemen üstündeki düğmeye bir kez sol tıklayınız.")

tusla("vhf_yaz",
 "İKİNCİ TELSİZ 4/4: FREKANS GİRME\n\nKURAL: Nokta yazılmaz, rakamlar art arda girilir.\n\nYERİ: 1 ve 3 rakamların üst sırasındadır. 0 (sıfır) alt sıranın en sağındadır, üzerinde M-SEL yazar. ENTR, RCL'nin hemen altındadır.\nİŞLEM: Sırasıyla 1, 3, 1, 0, 0, ardından ENTR düğmesine basınız.\n\nEkran ana sayfaya döner ve VHF satırında 131.00 yazar.",
 "Nokta yazılmaz. Sırasıyla bir, üç, bir, sıfır, sıfır yazınız ve onaylayınız. Ana sayfada ikinci telsizin yanında yeni frekans görünecektir.",
 [dugme("NMB1-171"), dugme("NMB3-173"), dugme("NMB0-182"), dugme("ENTR-178")], [ENTR], VHF("131.00", "131.000"), deger=(VHF_OK, ANA), enaz=2, hata="VHF satırında 131.00 yazmıyor. Baştan deneyiniz: veri kolunu sola (RTN) itiniz, COM 2'ye basınız, 1 3 1 0 0 yazınız, ENTR'ye basınız.")

# ---------------------------------------------------------------- 7. TACAN SAYFASI
tusla("tacan_ac",
 "ÇOK ALANLI SAYFA 1/5: AÇMA\n\nBu sayfada birden çok giriş alanı vardır. Örnek olarak bir seyrüsefer istasyonu ayarlayacağız: Batumi, TACAN kanalı 16.\n\nYERİ: Rakamların üst sırasında en soldaki düğme.\nİŞLEM: Ana sayfadayken 1 (T-ILS) düğmesine basınız.",
 "Şimdi birden çok giriş alanı olan bir sayfa göreceğiz. Bir numaralı düğmeye basarak seyrüsefer sayfasını açınız.",
 [dugme("NMB1-171"), DED], [T1], S_TCN, hata="Seyrüsefer sayfası açılmadı. Kolu sola iterek ana sayfaya dönünüz, ardından 1 düğmesine basınız.")

tusla("tacan_mod",
 "ÇOK ALANLI SAYFA 2/5: ÇALIŞMA BİÇİMİ\n\nSol üstte TCN'nin yanında çalışma biçimi yazar:\n- REC: Yalnızca yön bilgisi alınır.\n- T/R: Yön VE uzaklık alınır. Normal kullanım budur.\n- A/A TR: Başka bir uçakla aradaki uzaklık.\n\nYERİ: Veri kolunun SAĞ yanı, SEQ.\nİŞLEM: Kolu sağa itiniz; T/R yazana kadar birer kez tekrarlayınız.",
 "Sol üstteki çalışma biçimini değiştireceğiz. Veri kolunu sağa itiniz ve yön ile uzaklığı birlikte veren biçimi görünce durunuz.",
 [K_SEQ, alan(1, 0, 10)], [SEQ], [[c_yazi("TCN Mode", "T/R")]], sart=True, resim="06_tacan.png", hata="Sol üstte T/R yazmıyor. Veri kolunun SAĞ yanına birer kez tıklayınız. Üç biçim sırayla döner: REC, T/R, A/A TR.")

tusla("tacan_alan",
 "ÇOK ALANLI SAYFA 3/5: YILDIZLARI TAŞIMA\n\nYazacağımız alan CHAN (kanal) alanıdır; yıldızlar oraya taşınmalıdır.\n\nYERİ: Veri kolunun ALT yanı.\nİŞLEM: Kolu AŞAĞI itiniz ve yıldızların CHAN'in iki yanına geçtiğini görünüz.",
 "Yıldızları kanal alanına taşıyınız. Veri kolunu aşağı itiniz.",
 [K_ASAGI, alan(0, 3, 9)], [ASAGI], [[c_yazi("TCN CHAN Asterisks_lhs", "*")]], sart=True, resim="06_tacan.png", hata="Yıldızlar CHAN alanında değil. Veri kolunun ALT yanına birer kez tıklayınız ve yıldızları izleyiniz.")

tusla("tacan_yaz",
 "ÇOK ALANLI SAYFA 4/5: KANAL GİRME\n\nYERİ: 1 üst sırada en solda, 6 ikinci sırada sağda, ENTR onun hemen yanındadır.\nİŞLEM: Sırasıyla 1, 6, ardından ENTR düğmesine basınız. CHAN'in yanında 16 yazmalıdır.\n\nFARK: Telsiz sayfasının aksine, bu sayfa onaydan sonra kapanmaz. Aynı sayfada başka alanları da doldurabilirsiniz.",
 "Bir ve altı yazıp onaylayınız. Telsiz sayfasından farklı olarak, bu sayfa onaydan sonra açık kalır.",
 [dugme("NMB1-171"), dugme("NMB6-177"), dugme("ENTR-178"), alan(0, 3, 9)], [ENTR], TCN("16"), sart=True, deger=(TCN_OK, S_TCN), enaz=2, resim="06_tacan.png", hata="CHAN alanında 16 yazmıyor. Yanlış rakam varsa RCL ile siliniz. Yıldızlar CHAN'in iki yanında olmalıdır; değilse veri kolunu aşağı itiniz. Ardından 1, 6 ve ENTR'ye basınız.")

tusla("tacan_rtn",
 "ÇOK ALANLI SAYFA 5/5: ANA SAYFAYA DÖNÜŞ\n\nYERİ: Veri kolunun SOL yanı, RTN.\nİŞLEM: Kolu sola itiniz. Ana sayfanın sağ altında artık T harfinin yanında 16 yazar.",
 "Kolu sola iterek ana sayfaya dönünüz. Sağ altta yeni kanal görünecektir.",
 [K_RTN, alan(19, 4, 5)], [RTN], ANA, hata="Ana sayfa görünmüyor. Veri kolunun SOL yanına, RTN'ye tıklayınız.")

# ---------------------------------------------------------------- 8. DIGER KUMANDALAR
adim("sym_kis",
 "DİĞER KUMANDALAR 1/5: GÖSTERGE PARLAKLIĞI\n\nYERİ: Panelin sol üst kenarındaki dikey tekerlek: SYM. Ön cam göstergesindeki yazıların parlaklığını ayarlar.\n\nİŞLEM: Fare imleci tekerleğin üzerindeyken fare tekerleğini AŞAĞI çeviriniz. Ön cam göstergesindeki yazılar solar." + OTO,
 "Panelin sol üst kenarındaki tekerlek, ön cam göstergesinin parlaklığını ayarlar. Tekerleği aşağı çeviriniz ve yazıların solduğunu görünüz.",
 ["PTR-ICP-LVR-SYM-190", HUD], arg=[(190, -0.1, 0.4)], enaz=2,
 hata="Parlaklık yeterince kısılmadı. Fare imleci SYM tekerleğinin üzerindeyken fare tekerleğini aşağı çevirmeye devam ediniz.")

adim("sym_ac",
 "DİĞER KUMANDALAR 2/5: PARLAKLIĞI GERİ AÇMA\n\nYERİ: Aynı tekerlek, SYM.\nİŞLEM: Fare tekerleğini YUKARI çeviriniz. Yazılar yeniden parlak olmalıdır.\n\nNEDEN: Ön cam göstergesi boş görünüyorsa ilk bakılacak yer burasıdır; motor çalıştırırken de buradan açılır." + OTO,
 "Aynı tekerleği yukarı çevirerek parlaklığı geri açınız. Ön cam göstergesi boşsa ilk bakılacak yer burasıdır.",
 ["PTR-ICP-LVR-SYM-190", HUD], arg=[(190, 0.65, 1.1)], enaz=2,
 hata="Parlaklık henüz geri açılmadı. SYM tekerleğini yukarı çevirmeye devam ediniz.")

adim("sapma_ac",
 "DİĞER KUMANDALAR 3/5: RÜZGÂR SAPMASI ANAHTARI\n\nYERİ: Panelin alt kısmında, veri kolunun hemen sağındaki üç konumlu anahtar.\n- YUKARI (DRIFT C/O): Kanatlı daire yandan rüzgârda bile ORTADA tutulur.\n- ORTA (NORM): Daire uçağın gerçek yolunu gösterir. Normal konum budur.\n- AŞAĞI (WARN RESET): Göstergedeki uyarı yazılarını siler; bırakınca ortaya döner.\n\nİŞLEM: Anahtarı YUKARI alınız (sağ tıklayınız)." + OTO,
 "Veri kolunun hemen sağındaki anahtar üç konumludur. Yukarıda daireyi ortada tutar, ortada gerçek uçuş yolunu gösterir, aşağıda uyarı yazılarını siler. Anahtarı yukarı alınız.",
 ["PTR-ICP-TMB-DRIFT-186", HUD], arg=[(186, 0.6, 1.1)], enaz=2,
 hata="Anahtar yukarıda, DRIFT C/O konumunda değil. Anahtarın üzerine gelip sağ tıklayınız.")

adim("sapma_norm",
 "DİĞER KUMANDALAR 4/5: NORMAL KONUMA DÖNÜŞ\n\nYERİ: Aynı anahtar.\nİŞLEM: Anahtarı ORTA konuma, NORM'a alınız (yeniden sağ tıklayınız).\n\nNEDEN: İnişte daire uçağın GERÇEK yolunu göstermelidir. Anahtar yukarıda unutulursa yandan rüzgârda pistin yanına gidersiniz." + OTO,
 "Anahtarı orta konuma geri alınız. İnişte daire, uçağın gerçek yolunu göstermelidir.",
 ["PTR-ICP-TMB-DRIFT-186"], arg=[(186, -0.2, 0.2)], enaz=2,
 hata="Anahtar orta konumda değil. Anahtarın üzerine gelip yeniden sağ tıklayınız; olmazsa fare tekerleğini çeviriniz.")

adim("islevsiz",
 "DİĞER KUMANDALAR 5/5: ŞİMDİLİK KULLANILMAYANLAR\n\n- SAĞ ÜST TEKERLEK (RET DEPR): Yedek nişangâhı yukarı-aşağı alır. Yalnızca nişan sistemi arızalanınca gerekir.\n- ALT İKİ TEKERLEK (BRT ve CONT), WX düğmesi, küçük artırma tuşu ve GAIN anahtarı: Gece görüş kamerası içindir. Bu uçakta o kamera yoktur; DOKUNMANIZ GEREKMEZ." + BOS,
 "Kutuyla işaretli kumandaları şimdilik kullanmayacağız. Sağ üstteki tekerlek yedek nişangâh içindir. Diğerleri, bu uçakta bulunmayan bir kameraya aittir. Dokunmanız gerekmez.",
 ["PTR-ICP-LVR-RET-192", "PTR-ICP-LVR-BRT-191", "PTR-ICP-LVR-CONT-193", "PTR-ICP-BTN-WX-187", "PTR-ICP-RS-FLIR-UP-188", "PTR-ICP-TMB-GAIN-189"], bosluk=True)

# ---------------------------------------------------------------- 9. ALISTIRMA
tusla("sinav",
 "KENDİ BAŞINIZA: KANAL DEĞİŞTİRME\n\nKULE: Kartal 1, birinci telsizde 5. KANALA geçiniz.\n\nYERİ: COM 1 üst sıranın en solunda, 5 rakamların tam ortasında, ENTR rakamların sağındadır; kutuyla işaretlidir.\nİŞLEM: Öğrendiğiniz sırayla yapınız: sayfayı aç, rakamı yaz, onayla. Ana sayfada UHF satırında 5 yazınca görev tamamdır.",
 "Kartal Bir, birinci telsizde beşinci kanala geçiniz. Sayfayı açınız, rakamı yazınız, onaylayınız.",
 [dugme("COM1-165"), dugme("NMB5-176"), dugme("ENTR-178"), alan(1, 0, 11)], [ENTR], UHF("5"), deger=(UHF_OK, ANA), enaz=2, hata="UHF satırında 5 yazmıyor. Baştan deneyiniz: veri kolunu sola (RTN) itiniz, ardından sırasıyla COM 1, 5 ve ENTR düğmelerine basınız.")

adim("son",
 "GÖREV TAMAMLANDI\n\nKartal 1, ön paneli kullanmayı öğrendiniz. Tebrik ederim.\n\nAKLINIZDA KALSIN:\n- Kaybolduğunuzda: veri kolu SOLA, ana sayfa.\n- Rakam, yıldızların arasına girer; ENTR ile onaylanır, RCL ile silinir.\n- Ok işareti neredeyse, artırma tuşu onu değiştirir.\n- Kanal değiştirme: COM 1, rakam, ENTR.\n\nŞİMDİ NE YAPABİLİRSİNİZ:\n- UÇMAYA DEVAM: [BOŞLUK ÇUBUĞU]. Uçak hemen hareket etmez; önce kısa bir hazırlık yapılır.\n- TEKRAR ÇALIŞMA: [LShift + R]\n- DERSİ BİTİRME: [ESC]",
 "Kartal Bir, görev tamamlandı. Aklınızda kalsın. Kaybolduğunuzda veri kolunu sola itiniz. Rakam yıldızların arasına girer, onay düğmesiyle geçerli olur. Tebrik ederim. Uçmaya devam etmek isterseniz boşluk çubuğuna basınız.", bosluk=True, enaz=3,
 once=[a_script("local g=trigger.misc.getUserFlag env.info('DERS06 ekran='..tostring(g('3010'))..' uhf='..tostring(g('3011'))..' vhf='..tostring(g('3012'))..' nokta='..tostring(g('3013'))..' tacan='..tostring(g('3014'))..' dinleme='..tostring(g('" + str(7000 + 10 * [s['id'] for s in S].index('hava_bas')) + "')))")])

# ---------------------------------------------------------------- 10. SERBEST UCUS (istege bagli)
HAREKET = 3020                                           # bayrak: ucak zaten hareket ediyor (kullanici sabitlemeyi kendisi kaldirmis)
adim("devam",
 "SERBEST UÇUŞ 1/2: HAZIRLIK\n\nUçak şu anda yaklaşık 3000 feet yükseklikte, burnu doğuya dönük olarak sabittir. Sağınız DENİZ, solunuz DAĞDIR.\n\nİŞLEM:\n1. JOYSTICK: Ortada bırakınız.\n2. GAZ: Gaz kolunu, motor devri yüzde 80-90 olacak biçimde ileri alınız.\n\nYERİ: Devir, orta panelin sağındaki yuvarlak RPM (motor devri) göstergesinden okunur; kutuyla işaretlidir.\n\nNEDEN: Uçak serbest kalınca gaz kolunuzun gerçek konumu geçerli olur. Kol geride kalırsa uçak hız kaybeder ve alçalır.\n\nDİKKAT: [BOŞLUK ÇUBUĞU]'na bastığınızda motor devri kontrol edilir ve uçak HAREKETE GEÇER.",
 "Uçağı serbest bırakmadan önce hazırlanınız. Joysticki ortada bırakınız. Gaz kolunu ileri alıp motor devrini yüzde seksen ile doksan arasına getiriniz. Sağınız deniz, solunuz dağdır. Boşluk çubuğuna bastığınızda uçak harekete geçecektir.",
 [DEVIR], bosluk=True, arg=[(95, 0.5, 1.0)], enaz=4,     # 0.5: yaklasik yuzde 75 devir
 hata="Motor devri düşük. Gaz kolunu ileri alınız, RPM göstergesinde en az 80 okuyunuz. Devir 75'i geçince uçak kendiliğinden HAREKETE GEÇER. Devir hiç değişmiyorsa: telsiz menüsü > F10 > \"Bu adımı geç\".",
 ucus="""local k=DERS.k
 trigger.action.setUserFlag('3020',(k.i0 and math.abs(d.ileri-k.i0)+math.abs(d.yan-k.y0)>30) or false)
 k.i0=d.ileri k.y0=d.yan return nil""")

adim("serbest",
 "SERBEST UÇUŞ 2/2: UÇAK SİZDE\n\nÖnce kanatları düz, burnu ufukta tutunuz. Ardından istediğiniz gibi uçunuz.\n\n- Uçağı yeniden sabitlemek veya serbest bırakmak: [Sol Shift + Sol Windows + Pause]\n- Bu yazıyı kapatmak: [BOŞLUK ÇUBUĞU]",
 "Uçak sizde. Önce kanatları düz, burnu ufukta tutunuz. Hızınızı ve yüksekliğinizi ekrandan izleyebilirsiniz.",
 [HUD_HIZ, HUD_YUK], bosluk=True, enaz=5,
 ucus="""if not d.u:inAir() then return 'YERDESİNİZ. Tekrar uçmak için: [LShift + R]' end
 local s,q,v='',d.u:getPosition().p,d.u:getVelocity()
 for t=5,30,5 do if land.getHeight({x=q.x+v.x*t,y=q.z+v.z*t})>q.y+v.y*t-90 and (DERS.parca(d,0) or 0)<0.5 then s='ÖNÜNÜZDE YÜKSEK ARAZİ: burnu kaldırınız ve denize doğru dönünüz'..string.char(10) break end end
 if (DERS.parca(d,0) or 0)>0.5 then s=s..DERS.aci(d) else s=s..DERS.sat('HIZ',DERS.yu(d.hiz,5),' knot',230,450,'hız az: gazı artırınız, burnu hafifçe indiriniz','hız fazla: gazı azaltınız') end
 local f=DERS.yu(d.agl*3.28084,50)
 s=s..'YERDEN YÜKSEKLİK: '..tostring(f)..' feet'..((f<1000 and (DERS.parca(d,0) or 0)<0.5 and '  >  alçaksınız: burnu kaldırınız') or '')..string.char(10)
 local a,b=-197784.8-q.x,517046.7-q.z
 local y=DERS.yu((math.deg(math.atan2(b,a))-6)%360,5) if y==0 then y=360 end
 return s..'GUDAUTA MEYDANI: yön '..string.format('%03d',y)..', uzaklık '..string.format('%.1f',math.sqrt(a*a+b*b)/1852)..' mil'""")

adim("bitis",
 "İYİ UÇUŞLAR, KARTAL 1\n\nYeniden sabitlemek: [Sol Shift + Sol Windows + Pause]\nTekrar çalışmak: [LShift + R]     Bitirmek: [ESC]",
 "İyi uçuşlar, Kartal Bir. Öğretmen pilot, tamam.", enaz=0, sure=15)
TETIK += [('triggerOnce', 'ucak serbest', [[c_on(1000 + [s['id'] for s in S].index('serbest')), c_off(HAREKET)]], [a_cmd(816)])]
