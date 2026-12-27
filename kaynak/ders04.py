"""4. ders: duz yaklasma ile inis - kucuk adimli surum. Dil: ogretmen pilotun resmi brifingi (siz hitabi).
Her adim: kimlik, metin, ses (okunus), isaretler, gecis kosulu.
  bosluk=True        : [BOSLUK] beklenir
  arg=[(no,min,max)] : kokpit anahtari bu aralikta olmadan gecilmez
  hedef='id'         : siradaki adim yerine buraya gecer
  dal=[(bayrak,id)]  : bayrak acikse bu adima gecer
  canli=True         : metindeki {YAKIT} oyundan okunan yakitla her saniye guncellenir
"""
from mizlib import *
AD = "4. Ders: Düz Yaklaşma ile İniş"
YAKIT_KG = 2000                # brifing sirasinda da yakit yaniyor, baslangic yakiti artirildi
U = 7039                       # oyuncunun ucagi
OFF = (-0.3, 0.3)
BOS = "\n\nHazır olduğunuzda [BOŞLUK ÇUBUĞU]'na basınız."
YAP = "\n\nTamamladığınızda [BOŞLUK ÇUBUĞU]'na basınız. Konum kontrol edilecektir."
OTO = "\n\nKonum doğrulandığında ders kendiliğinden ilerler."
HATA = "TEYİT EDİLEMEDİ: "

YAKIT   = (0.65, -0.436, 0.364, 0.09)
ADI     = (0.683, -0.415, 0.0, 0.10)
SAI     = (0.785, -0.189, 0.147, 0.09)
ALTI    = (0.69, -0.32, 0.045, 0.09)
TEKER   = (0.59, -0.42, -0.316, 0.07)
HIZFREN = (0.507, -0.539, -0.432, 0.05)
EPUISIK = (0.082, -0.628, -0.442, 0.05)
HUD     = ("PTR-HUD-CENTER", 0.16)

# --- yakit igneleri: AL = arg 613, FR = arg 614 (mainpanel_init.lua olcegi, libre) ---
def igne(lb):
    L = [0, 500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4200]; A = [0, .1, .2, .301, .401, .502, .603, .702, .801, .84]
    if lb <= 0: return -1
    for i in range(9):
        if lb <= L[i + 1]: return round(A[i] + (A[i + 1] - A[i]) * (lb - L[i]) / (L[i + 1] - L[i]), 4)
    return 1
AL_AGIR, FR_AGIR = 3101, 3102
def agir(coklu, az): return [[c_arg(coklu, igne(x), igne(x + 100)), c_arg(az, -1, igne(x - 250))] for x in range(300, 4200, 100)]
YARDIMCI = [('yakit_igne', AL_AGIR, agir(613, 614)), ('yakit_igne', FR_AGIR, agir(614, 613))]   # (adim, bayrak, kosullar)

S = []
def adim(id, metin, ses, isaret=(), bosluk=False, arg=(), kosul=None, enaz=1, hata=None, once=(), mandal=None, hedef=None, dal=(), canli=False):
    S.append(dict(id=id, metin=metin, ses=ses, isaret=list(isaret), bosluk=bosluk, arg=list(arg), kosul=kosul, enaz=enaz, hata=hata, once=list(once), mandal=mandal, hedef=hedef, dal=list(dal), canli=canli))

# ---------------------------------------------------------------- 1. YAKLASMA ONCESI KONTROLLER (duraklatilmis)
adim("giris",
 "4. DERS BRİFİNGİ: DÜZ YAKLAŞMA İLE İNİŞ\n\nKartal 1, burası Öğretmen Pilot. Bugünkü göreviniz, uçağı düz yaklaşma ile Gudauta meydanına indirmektir.\n\n- Uçak havada sabit tutuluyor. Kontrolleri acele etmeden yapınız.\n- Kullanacağınız her düğme ve gösterge kokpitte kutuyla işaretlenir.\n- Anahtarların konumu kontrol edilir. Konum yanlışsa ders ilerlemez ve düzeltme bildirilir.\n- Fare: sağ tık anahtarı yukarı, sol tık aşağı alır.\n- Bir adımı atlamak için: telsiz menüsü ([\\], Türkçe klavyede Enter'ın solundaki virgül tuşu) > F10 > \"Bu adımı geç\"." + BOS,
 "Kartal Bir, burası öğretmen pilot. Bugünkü göreviniz, uçağı düz yaklaşma ile Gudauta meydanına indirmektir. Uçağınız şu anda havada sabit tutuluyor. Kontrolleri sırayla ve acele etmeden yapacağız. Kullanacağınız her düğme kokpitte kutuyla işaretlenecektir. Hazır olduğunuzda boşluk çubuğuna basınız.",
 bosluk=True, enaz=3)

adim("yakit_oku",
 "YAKIT KONTROLÜ 1/4: TOPLAM YAKIT\n\nYERİ: Sağ dizinizin üzerinde, sağ ekranın sağ altındaki yuvarlak yakıt göstergesi (FUEL).\n\nİŞLEM: Göstergenin alt kısmındaki rakamı okuyunuz. Bu rakam, uçaktaki toplam yakıttır (libre).\n\nŞU ANKİ YAKITINIZ: {YAKIT}\nBu iniş için gereken en az miktar: 1500 libre.\n\nNot: Uçak sabit tutulurken de motor yakıt harcar; değer yavaşça azalır." + BOS,
 "Yakıt kontrolü ile başlıyoruz. Sağ dizinizin üzerindeki yuvarlak yakıt göstergesine bakınız. Alt kısımdaki rakam, toplam yakıtınızı gösterir. Ekranda yazan değerle karşılaştırınız.",
 [YAKIT], bosluk=True, canli=True)

adim("yakit_sec",
 "YAKIT KONTROLÜ 2/4: GÖSTERGE SEÇİCİSİ\n\nYERİ: Bacaklarınızın arasındaki orta panelin sağ tarafı. Üzerinde FUEL QTY SEL (yakıt göstergesi seçici) yazan döner düğme.\n\nİŞLEM: Düğmenin NORM (normal) konumunda olduğunu teyit ediniz. Değilse fare tekerleğiyle NORM'a getiriniz.\n\nNEDEN: Bu düğme, göstergedeki iki iğnenin hangi depoları ölçeceğini seçer. NORM'da ana depolar ölçülür." + YAP,
 "Bacaklarınızın arasındaki orta panelin sağ tarafında, yakıt göstergesi seçicisi bulunur. Düğmenin normal konumda olduğunu teyit ediniz, ardından boşluk çubuğuna basınız.",
 ["PTR-CDCP-TMB-FMODE-158"], bosluk=True, arg=[(158, 0.05, 0.15)],
 hata="Gösterge seçicisi NORM konumunda değil. Düğmenin üzerinde fare tekerleğini çeviriniz; çizgi NORM yazısını göstermelidir.")

adim("yakit_igne",
 "YAKIT KONTROLÜ 3/4: DENGE\n\nYERİ: Sağdaki yuvarlak yakıt göstergesinin iki iğnesi.\n- AL iğnesi: ARKA gövde ve SOL kanat depoları.\n- FR iğnesi: ÖN gövde ve SAĞ kanat depoları.\n\nKIRMIZI NE DEMEK: İğnelerden birinin dibinde kırmızı görünüyorsa iki iğne birbirinden fazla ayrılmıştır; yakıt dengesizdir. Büyük değeri gösteren taraf ağırdır ve uçağın burnu ile kuyruğu arasındaki denge bozulur.\n\nİŞLEM: İğneleri inceleyiniz. İki iğnenin değerini ders de okur; dengesizlik varsa bir sonraki adımda düzeltme yaptırılır." + BOS,
 "Şimdi göstergenin iki iğnesini inceleyiniz. Bir iğne arka depoları, diğeri ön depoları gösterir. İğnenin dibinde kırmızı görünüyorsa, yakıt ön ve arka depolar arasında dengesizdir. Dengesizlik varsa bir sonraki adımda birlikte düzelteceğiz. Boşluk çubuğuna basınız.",
 [YAKIT], bosluk=True, enaz=4, dal=[(AL_AGIR, "bes_aft"), (FR_AGIR, "bes_fwd")], hedef="bes_norm")

adim("bes_aft",
 "YAKIT KONTROLÜ 4/4: DENGESİZLİK VAR, ARKA DEPOLAR AĞIR\n\nDURUM: AL iğnesi FR iğnesinden belirgin biçimde yüksek. Motoru bir süre yalnızca arka depolardan besleyeceğiz.\n\nYERİ: Sol konsol, gaz kolunun arkası. Üzerinde ENGINE FEED (motor besleme) yazan döner düğme.\n\nİŞLEM: Düğmeyi AFT (arka) konumuna getiriniz. NORM'dan bir kademe ileridedir; fare tekerleğini kullanınız.\n\nSONRASI: Beklemenize gerek yok. Diğer kontroller sırasında iğneler yaklaşır; uçuştan önce düğmeyi NORM'a birlikte alacağız." + YAP,
 "Yakıt dengesiz. Arka depolar daha ağır. Sola ve aşağıya bakınız. Gaz kolunun arkasındaki motor besleme düğmesini bir kademe ilerletip arka depo konumuna getiriniz. Uçuştan önce normal konuma geri alacağız.",
 ["PTR-FUELCP-TMB-ENGFEED-556"], bosluk=True, arg=[(556, 0.16, 0.24)], hedef="isik_inis",
 hata="ENGINE FEED düğmesi AFT konumunda değil. Sıra şöyledir: OFF, NORM, AFT, FWD. Fare tekerleğiyle AFT'a getiriniz.")

adim("bes_fwd",
 "YAKIT KONTROLÜ 4/4: DENGESİZLİK VAR, ÖN DEPOLAR AĞIR\n\nDURUM: FR iğnesi AL iğnesinden belirgin biçimde yüksek. Motoru bir süre yalnızca ön depolardan besleyeceğiz.\n\nYERİ: Sol konsol, gaz kolunun arkası. Üzerinde ENGINE FEED (motor besleme) yazan döner düğme.\n\nİŞLEM: Düğmeyi FWD (ön) konumuna getiriniz. NORM'dan iki kademe ileridedir; fare tekerleğini kullanınız.\n\nSONRASI: Beklemenize gerek yok. Diğer kontroller sırasında iğneler yaklaşır; uçuştan önce düğmeyi NORM'a birlikte alacağız." + YAP,
 "Yakıt dengesiz. Ön depolar daha ağır. Sola ve aşağıya bakınız. Gaz kolunun arkasındaki motor besleme düğmesini iki kademe ilerletip ön depo konumuna getiriniz. Uçuştan önce normal konuma geri alacağız.",
 ["PTR-FUELCP-TMB-ENGFEED-556"], bosluk=True, arg=[(556, 0.26, 0.34)], hedef="isik_inis",
 hata="ENGINE FEED düğmesi FWD konumunda değil. Sıra şöyledir: OFF, NORM, AFT, FWD. Fare tekerleğiyle FWD'ye getiriniz.")

adim("bes_norm",
 "YAKIT KONTROLÜ 4/4: MOTOR BESLEME\n\nDURUM: İki iğne birbirine yakın. Yakıt dengesi iniş için uygundur.\n\nYERİ: Sol konsol, gaz kolunun arkası. Üzerinde ENGINE FEED (motor besleme) yazan döner düğme.\n\nİŞLEM: Düğmenin NORM (normal) konumunda olduğunu teyit ediniz. NORM'da motor ön ve arka depolardan birlikte beslenir ve denge kendiliğinden korunur." + YAP,
 "Yakıt dengesi uygundur. Şimdi sola ve aşağıya bakınız. Gaz kolunun arkasındaki motor besleme düğmesinin normal konumda olduğunu teyit ediniz, ardından boşluk çubuğuna basınız.",
 ["PTR-FUELCP-TMB-ENGFEED-556"], bosluk=True, arg=[(556, 0.05, 0.15)],
 hata="ENGINE FEED düğmesi NORM konumunda değil. Düğmenin üzerinde fare tekerleğini çevirerek NORM'a getiriniz.")

adim("isik_inis",
 "İNİŞ IŞIĞI: AÇIK\n\nYERİ: Sol dizinizin üzerindeki panel. İniş takımı kolunun (ucu tekerlek biçimli kol) sol altında, LIGHTS (ışıklar) yazan üç konumlu anahtar.\n- YUKARI (LANDING): iniş ışığı\n- ORTA (OFF): kapalı\n- AŞAĞI (TAXI): yer hareketi ışığı\n\nİŞLEM: Anahtarı YUKARI, LANDING konumuna alınız.\n\nNEDEN: Kule ve diğer uçaklar sizi daha erken görür." + YAP,
 "İniş ışığı. Sol dizinizin üzerindeki panelde, iniş takımı kolunun sol altındaki ışık anahtarını en yukarı konuma alınız. Ardından boşluk çubuğuna basınız.",
 ["PTR-LGCP-TMB-LIGHTS-360"], bosluk=True, arg=[(360, 0.7, 1)],
 hata="Işık anahtarı LANDING konumunda değil. Anahtar en YUKARIDA olmalıdır; üzerine gelip sağ tıklayınız.")

adim("master_arm",
 "SİLAH ANA EMNİYETİ: KAPALI\n\nYERİ: Sol ekranın hemen solundaki dar panel. Üzerinde MASTER ARM (silah ana emniyeti) yazan üç konumlu anahtar.\n- YUKARI (MASTER ARM): Silahlar ateşlenebilir.\n- ORTA (OFF): Silahlar kilitlidir, ateşlenemez.\n- AŞAĞI (SIMULATE): Eğitim konumudur. Nişan bilgileri görünür, ancak silah bırakılmaz.\n\nİŞLEM: Anahtarın ORTA konumda olduğunu teyit ediniz. İniş her zaman silahlar kilitliyken yapılır." + YAP,
 "Silah ana emniyeti. Sol ekranın hemen solundaki dar panele bakınız. Anahtar yukarıdayken silahlar ateşlenebilir, ortadayken kilitlidir, aşağıdayken yalnızca eğitim amaçlı çalışır. İniş için orta konumda olduğunu teyit ediniz.",
 ["PTR-CLCP-TMB-MASTER-105"], bosluk=True, arg=[(105, *OFF)],
 hata="Silah ana emniyeti orta konumda değil. Anahtar yukarıdaysa sol, aşağıdaysa sağ tıklayınız.")

adim("laser_arm",
 "LAZER EMNİYETİ: KAPALI\n\nYERİ: Aynı dar panelde, silah ana emniyetinin biraz üstünde LASER ARM (lazer emniyeti) yazan anahtar.\n- YUKARI: Lazer ateşlenebilir.\n- AŞAĞI (OFF): Lazer kapalıdır.\n\nİŞLEM: Anahtarın AŞAĞIDA olduğunu teyit ediniz.\n\nNEDEN: Lazer, yerdeki personelin gözüne kalıcı zarar verebilir." + YAP,
 "Lazer emniyeti. Aynı panelde, biraz yukarıdaki anahtarın aşağıda, yani kapalı olduğunu teyit ediniz.",
 ["PTR-CLCP-TMB-LASER-103"], bosluk=True, arg=[(103, *OFF)],
 hata="Lazer emniyeti kapalı değil. Anahtarın üzerine gelip sol tıklayınız; aşağı inmelidir.")

adim("ufuk_hud",
 "DURUM GÖSTERGELERİ 1/3: ÖN CAM GÖSTERGESİ (HUD)\n\nYERİ: Tam karşınızda, ön camdaki yeşil gösterge.\n\nİŞLEM: Uzun yatay çizgi ufuktur. Burnun ufka göre yüksekliğini ve kanatların yatışını belirleyiniz. Bu değeri sonraki iki göstergeyle karşılaştıracaksınız.\n\nNEDEN: Üç gösterge aynı durumu vermelidir. Biri farklıysa arızalı olabilir." + BOS,
 "Durum göstergelerini karşılaştıracağız. Önce tam karşınızdaki yeşil göstergeye bakınız. Burnun ve kanatların ufka göre durumunu belirleyiniz.",
 [HUD], bosluk=True)

adim("ufuk_adi",
 "DURUM GÖSTERGELERİ 2/3: ANA UFUK GÖSTERGESİ (ADI)\n\nYERİ: Bacaklarınızın arasındaki orta panelde bulunan büyük küre. Üst yarısı gökyüzünü, alt yarısı yeri temsil eder.\n\nİŞLEM: Kürenin gösterdiği burun ve kanat durumunun ön cam göstergesiyle aynı olduğunu teyit ediniz." + BOS,
 "Şimdi bacaklarınızın arasındaki orta panelde bulunan küreye bakınız. Bu, ana ufuk göstergesidir. Ön cam göstergesiyle aynı durumu gösterdiğini teyit ediniz.",
 [ADI], bosluk=True)

adim("ufuk_sai",
 "DURUM GÖSTERGELERİ 3/3: YEDEK UFUK GÖSTERGESİ\n\nYERİ: Sağ ekranın üzerindeki küçük yuvarlak gösterge. İkinci kutu, göstergenin sağ altındaki ayar düğmesini işaretler.\n\nİŞLEM: Aynı durumu gösterdiğini teyit ediniz. Farklıysa ayar düğmesine sol tıklayıp kısa süre basılı tutunuz ve bırakınız; gösterge kendini düzeltir.\n\nNEDEN: Ana sistemler arızalanırsa uçağı bu göstergeyle uçurursunuz." + BOS,
 "Son olarak, sağ ekranın üzerindeki küçük yedek ufuk göstergesine bakınız. Aynı durumu gösterdiğini teyit ediniz. Farklıysa ayar düğmesine basılı tutup bırakınız.",
 [SAI, "PTR-SAI-LVR-CAGE-P-66"], bosluk=True)

adim("altimetre_basinc",
 "ALTİMETRE 1/3: BASINÇ AYARI 29.92\n\nYERİ: Orta panelin sağ üstündeki yuvarlak yükseklik göstergesi (altimetre). Ayar düğmesi göstergenin sol alt köşesindedir.\n\nİŞLEM: Göstergenin içindeki küçük pencerede 29.92 değerini teyit ediniz. Farklıysa ayar düğmesinin üzerinde fare tekerleğini çeviriniz.\n\nNEDEN: Altimetre yüksekliği hava basıncından hesaplar. Yanlış basınç, yanlış yükseklik demektir." + YAP,
 "Altimetre ayarı. Orta panelin sağ üstündeki yükseklik göstergesine bakınız. Küçük pencerede yirmi dokuz doksan iki değerini teyit ediniz. Farklıysa sol alt köşedeki düğmeyi fare tekerleğiyle çeviriniz.",
 [ALTI, "PTR-ALT-LVR-SET-62"], bosluk=True, arg=[(58, 0.85, 0.99), (57, 0.85, 0.99)],
 hata="Basınç 29.92 olarak okunamadı. Altimetrenin sol alt köşesindeki düğmenin üzerinde fare tekerleğini çeviriniz. Pencerede 29.92 yazdığı hâlde ders ilerlemiyorsa: telsiz menüsü > F10 > \"Bu adımı geç\".")

adim("altimetre_pneu",
 "ALTİMETRE 2/3: YEDEK ÇALIŞMA DENEMESİ\n\nYERİ: Altimetrenin sağ alt köşesindeki küçük kol.\n- ELECT: Elektrikli, normal çalışma.\n- PNEU: Yalnızca hava basıncıyla çalışan yedek mod.\n\nİŞLEM: Kola SAĞ tıklayınız. Göstergede PNEU yazılı küçük bayrak belirir. Yükseklik, ön cam göstergesindekinden en fazla 75 feet farklı olmalıdır." + OTO,
 "Altimetrenin sağ alt köşesindeki küçük kola sağ tıklayınız. Gösterge yedek çalışmaya geçer. Yüksekliğin ön cam göstergesiyle uyumlu olduğunu teyit ediniz.",
 ["PTR-ALT-TMB-MODE-60", ALTI], kosul=[[c_arg(61, 0.5, 1)], [c_arg(60, 0.5, 1)]], enaz=3,
 hata="Altimetre yedek moda (PNEU) geçmedi. Sağ alt köşedeki kola SAĞ tıklayıp bir saniye basılı tutunuz.")

adim("altimetre_elect",
 "ALTİMETRE 3/3: NORMAL ÇALIŞMAYA DÖNÜŞ\n\nYERİ: Aynı kol.\n\nİŞLEM: Bu kez SOL tıklayınız (ELECT). PNEU bayrağı kaybolmalıdır." + OTO,
 "Aynı kola bu kez sol tıklayınız. Altimetre normal çalışmaya döner.",
 ["PTR-ALT-TMB-MODE-60", ALTI], kosul=[[c_arg(61, -1, 0.3), c_arg(60, -1, 0.3)]], enaz=4,
 hata="Altimetre yedek modda kaldı. Aynı kola SOL tıklayıp bir saniye basılı tutunuz.")

adim("pod",
 "BİLGİ: HEDEFLEME KAMERASI\n\nGövde altında hedefleme kamerası (pod) taşıyan uçaklarda kamera, inişten önce bekleme moduna alınır. Böylece merceği pistten sıçrayan taşlardan korunur.\n\nBugünkü uçağınızda bu kamera bulunmuyor. İşlem gerekmiyor." + BOS,
 "Bilgi notu. Hedefleme kamerası taşıyan uçaklarda, kamera inişten önce kapatılır. Uçağınızda bu kamera bulunmuyor. Devam ediniz.",
 bosluk=True, dal=[(AL_AGIR, "bes_geri"), (FR_AGIR, "bes_geri")], hedef="on_giris")

adim("bes_geri",
 "MOTOR BESLEME: NORM KONUMUNA DÖNÜŞ\n\nYERİ: Sol konsol, gaz kolunun arkasındaki ENGINE FEED (motor besleme) düğmesi.\n\nİŞLEM: Düğmeyi NORM konumuna geri alınız. Ardından sağdaki yakıt göstergesine bakıp iğnelerin yaklaştığını kontrol ediniz.\n\nNEDEN: Düğme tek tarafta unutulursa o taraftaki depo boşalır ve motor durabilir. İğneler tam eşitlenmediyse de NORM'a alınız; kalan fark bu dersi engellemez." + YAP,
 "Motor besleme düğmesini normal konuma geri alınız. Bu düğme tek tarafta unutulursa motor durabilir. Ardından boşluk çubuğuna basınız.",
 ["PTR-FUELCP-TMB-ENGFEED-556", YAKIT], bosluk=True, arg=[(556, 0.05, 0.15)],
 hata="ENGINE FEED düğmesi NORM konumunda değil. Sıra şöyledir: OFF, NORM, AFT, FWD. Fare tekerleğiyle NORM'a getiriniz.")

# ---------------------------------------------------------------- 2. YAKLASMA BRIFINGI (hala duraklatilmis)
adim("on_giris",
 "YAKLAŞMA BRİFİNGİ\n\nKontroller tamamlandı. Uçuş sırasında metin okumaya vaktiniz az olacaktır. Bu nedenle yaklaşmada kullanacağınız beş noktayı uçak sabitken gösteriyorum." + BOS,
 "Kontroller tamamlandı. Şimdi yaklaşma brifingi. Uçuş sırasında kullanacağınız beş noktayı, uçak sabitken sırayla göstereceğim.",
 bosluk=True)

adim("on_kol",
 "YAKLAŞMA BRİFİNGİ 1/5: İNİŞ TAKIMI KOLU\n\nYERİ: Sol dizinizin üzerindeki panelin sağında, ucu tekerlek biçimli büyük kol.\n\nKULLANIMI: [G] tuşu, joystick 9. düğme veya kola tıklama.\n\nDİKKAT: Şu anda indirmeyiniz. Yalnızca yerini belirleyiniz." + BOS,
 "Bir. İniş takımı kolu. Sol dizinizin üzerinde, ucu tekerlek biçimli kol. Komutu verdiğimde indireceksiniz. Şu anda dokunmayınız.",
 ["PTR-LGCP-ARM-LG-362"], bosluk=True)

adim("on_teker",
 "YAKLAŞMA BRİFİNGİ 2/5: İNİŞ TAKIMI IŞIKLARI\n\nYERİ: İniş takımı kolunun sol üstünde, uçak çiziminin içindeki üç küçük ışık. Biri burun, ikisi ana tekerlekler içindir.\n\nANLAMI: Üç YEŞİL ışık, tekerleklerin indiğini ve kilitlendiğini bildirir. Üç yeşil görülmeden inilmez." + BOS,
 "İki. İniş takımı ışıkları. Kolun sol üstünde üç küçük ışık bulunur. Üç yeşil ışık, tekerleklerin indiğini ve kilitlendiğini bildirir. Üç yeşil görmeden iniş yapılmaz.",
 [TEKER], bosluk=True)

adim("on_fren",
 "YAKLAŞMA BRİFİNGİ 3/5: HIZ FRENİ\n\nGÖREVİ: Kuyruktaki kapakları açarak uçağı havada yavaşlatır.\n\nKULLANIMI:\n- Açma: joystick 7. düğme veya [LShift + B], BASILI tutulur.\n- Kapama: joystick 8. düğme veya [LCtrl + B].\n\nGÖSTERGESİ: Sol panelin sol alt köşesindeki küçük pencere. Kapalıyken CLOSED yazar, açıkken noktalar görünür." + BOS,
 "Üç. Hız freni. Kuyruktaki kapakları açarak uçağı yavaşlatır. Açmak için yedinci düğmeyi basılı tutunuz. Kapatmak için sekizinci düğmeyi kullanınız.",
 [HIZFREN], bosluk=True)

adim("on_aoa",
 "YAKLAŞMA BRİFİNGİ 4/5: HÜCUM AÇISI IŞIKLARI\n\nTANIM: Hücum açısı, kanadın havayı karşılama açısıdır. Uçak yavaşladıkça artar. İnişte hedef 11 derecedir.\n\nYERİ: Ön cam göstergesinin hemen solundaki dikey üç ışık.\n- ÜST, kırmızı: hız düşük, açı fazla.\n- ORTA, yeşil halka: hız uygun.\n- ALT, sarı: hız yüksek, açı az.\n\nNot: 11 derece civarında yeşil ile sarı arasında geçiş görülmesi normaldir." + BOS,
 "Dört. Hücum açısı ışıkları. Ön cam göstergesinin hemen solunda, dikey üç ışık bulunur. Üstteki kırmızı, hızınızın düşük olduğunu bildirir. Ortadaki yeşil, hızın uygun olduğunu gösterir. Alttaki sarı, hızınızın yüksek olduğunu bildirir.",
 [("PTR-AOA-LVL-794", 0.07)], bosluk=True)

adim("on_fpm",
 "YAKLAŞMA BRİFİNGİ 5/5: UÇUŞ YOLU İŞARETİ\n\nYERİ: Karşınızdaki ön cam göstergesi.\n- Kanatlı küçük daire, uçuş yolu işaretidir. Burnun baktığı yeri değil, uçağın gerçekte GİTTİĞİ yeri gösterir.\n- Tekerlekler indiğinde kesik bir -2.5 derece çizgisi belirir. Bu, ideal alçalma açısıdır.\n\nHEDEF: Daireyi ve -2.5 derece çizgisini birlikte pistin başına yerleştireceksiniz." + BOS,
 "Beş. Uçuş yolu işareti. Karşınızdaki göstergede bulunan kanatlı küçük daire, uçağın gerçekte gittiği yeri gösterir. Alçalırken bu daireyi pistin başına yerleştireceksiniz.",
 [HUD], bosluk=True)

adim("ucus_hazir",
 "YAKLAŞMAYA HAZIRLIK\n\nUygulama sırası:\n1. Gazı azaltınız.\n2. İniş takımını indiriniz.\n3. Hız frenini açınız.\n4. 11 derece hücum açısına yavaşlayınız.\n5. Kapıları izleyerek piste ininiz.\n\nHer komut sırası geldiğinde verilecektir. Sağ elinizi joysticke, sol elinizi gaza alınız.\n\nDİKKAT: [BOŞLUK ÇUBUĞU]'na bastığınızda uçak HAREKETE GEÇER.",
 "Kartal Bir, yaklaşmaya hazırlanınız. Sağ elinizi levyeye, sol elinizi gaza alınız. Boşluk çubuğuna bastığınızda uçak harekete geçecektir. Önünüzdeki kapıları izleyiniz.",
 bosluk=True, once=[a_gates(U, 1)])

# ---------------------------------------------------------------- 3. YAKLASMA (ucak hareketli, kisa komutlar)
adim("takim",
 "İNİŞ TAKIMI: AŞAĞI\n\n1. Gazı azaltınız. Hız (ön cam göstergesinin solu) 300'ün altında olmalıdır.\n2. İniş takımını indiriniz: [G] veya joystick 9.\n3. Üç yeşil ışığı teyit ediniz.\n\nKapıları izlemeye devam ediniz.",
 "Kartal Bir, gazı azaltınız. Hız üç yüzün altında iken iniş takımını indiriniz. Üç yeşili teyit ediniz.",
 ["PTR-LGCP-ARM-LG-362", TEKER], arg=[(350, 0.2, 1), (351, 0.2, 1), (352, 0.2, 1)], enaz=3, once=[a_cmd(816)],
 hata="Üç yeşil ışık henüz görülmedi. İniş takımını indiriniz: [G] veya joystick 9. Hız 300'ün altında olmalıdır.")

adim("fren_ac",
 "ÜÇ YEŞİL TEYİT EDİLDİ. HIZ FRENİ: AÇIK\n\nJoystick 7. düğmeyi veya [LShift + B] tuşlarını yaklaşık 3 saniye BASILI tutunuz.\n\nHız fazla düşerse gazı bir miktar artırınız. Ders ilerlemezse [BOŞLUK ÇUBUĞU]'na basınız.",
 "Üç yeşil teyit edildi. Hız frenini açınız. Yedinci düğmeyi üç saniye basılı tutunuz.",
 [HIZFREN], mandal=[c_uarg(U, 182, 0.2, 1)], enaz=2,
 hata="Hız freni açılmadı. Joystick 7. düğmeyi veya [LShift + B] tuşlarını BASILI tutunuz. Açıksa [BOŞLUK ÇUBUĞU] ile devam ediniz.")

adim("aoa",
 "HÜCUM AÇISI: 11 DERECE\n\nGazı azaltınız, burnu yavaşça kaldırınız. Soldaki ışıklarda YEŞİL halkayı elde ediniz.\n\nJoysticki sürekli çekmek gerekiyorsa trim (ince ayar) yapınız: joystick 5 basılıyken 12. düğmeye 2-3 kez kısa basınız.",
 "Yaklaşma hızına yavaşlayınız. Gazı azaltınız, burnu yavaşça kaldırınız. Soldaki ışıklarda yeşil halkayı elde ediniz.",
 [("PTR-AOA-LVL-794", 0.07)],
 kosul=[[c_on(3001), c_tsf(3001, 3), c_arg(15, 0.28, 0.41)], [c_zone(U, 166)]], enaz=5)

adim("tut",
 "HÜCUM AÇISI UYGUN. MUHAFAZA EDİNİZ\n\n- Alçalma fazlaysa: gazı bir miktar ARTIRINIZ.\n- Alçalma azsa: gazı bir miktar AZALTINIZ.\n- Burnu küçük hareketlerle kontrol ediniz.\n\nKapıları izlemeye devam ediniz.",
 "Yaklaşma uygun. Bu durumu muhafaza ediniz. Alçalmayı gazla, burnu küçük hareketlerle kontrol ediniz.",
 [HUD], kosul=[[c_zone(U, 166)]], enaz=8)

adim("suzulus",
 "KARTAL 1, İNİŞ SERBEST\n\nKanatlı daireyi ve -2.5 derece çizgisini PİSTİN BAŞINA yerleştiriniz.\n\n- Daire pist başının gerisinde kalıyorsa gazı bir miktar artırınız.\n- Daire pist başının ilerisine kaçıyorsa gazı bir miktar azaltınız.",
 "Kartal Bir, iniş serbest. Kanatlı daireyi pistin başına yerleştiriniz. Düzeltmeleri küçük yapınız.",
 [], kosul=[[c_zone(U, 167), c_low(U, 75)]], enaz=5)

adim("flare",
 "PİST ÜZERİNDESİNİZ. PALYE\n\n1. Daireyi pistin biraz ilerisine kaydırınız.\n2. Joysticki YAVAŞÇA geri çekerek alçalmayı yumuşatınız (palye). Düz uçuşa geçmeyiniz.\n3. Gazı tamamen kısınız.",
 "Palye. Levyeyi yavaşça geri çekiniz. Gazı tamamen kısınız.",
 [], kosul=[[c_slow(U, 72), c_low(U, 4)]], enaz=2)

adim("burun_havada",
 "TEKER TEMASI. BURNU HAVADA TUTUNUZ\n\nJoysticki hafif geride tutunuz. Havada kalan burun uçağı frenler. 13 dereceyi aşmayınız; kuyruk piste değebilir.\n\nHız 100'ün altına inene kadar tekerlek freni kullanmayınız.",
 "Teker teması. Burnu havada tutunuz. Hız yüze inene kadar bekleyiniz.",
 [], kosul=[[c_slow(U, 51.5), c_low(U, 4)]], enaz=1)

adim("fren",
 "BURUN AŞAĞI. FREN\n\n1. Burnu yavaşça piste indiriniz.\n2. Hız frenini tam açınız: joystick 7 veya [LShift + B], basılı.\n3. Joysticki tamamen geri çekiniz.\n4. Tekerlek freni: [W], basılı.\n\nPist ortasını dümenle koruyunuz (joysticki sağa sola çeviriniz).",
 "Burnu yavaşça indiriniz. Hız frenini tam açınız. Levyeyi geri çekiniz ve tekerlek frenini uygulayınız. Pist ortasını koruyunuz.",
 [], kosul=[[c_slow(U, 15.4), c_low(U, 4)]], enaz=1)

adim("pist_cik",
 "İNİŞ TAMAMLANDI. PİSTİ BOŞALTINIZ\n\n1. Burun tekerleği yönlendirmesini açınız: joystick 3 veya [S].\n2. İlk SOL taksi yoluna dönünüz. Dönüş hızı yaklaşık 10 knot olmalıdır.\n3. Pisti tamamen terk edince [W] ile DURUNUZ.\n\nDurduğunuzda [BOŞLUK ÇUBUĞU]'na basınız. Uçağın durduğu kontrol edilecektir.",
 "Kartal Bir, başarılı bir iniş. Burun tekerleği yönlendirmesini açınız, üçüncü düğme. İlk sol taksi yolundan pisti boşaltınız ve durunuz. Durduğunuzda boşluk çubuğuna basınız.",
 [], bosluk=True, kosul=[[c_slow(U, 1)]], enaz=3,
 hata="Uçak hareket hâlinde. Gazı tamamen kısınız ve [W] tuşunu basılı tutunuz.")

# ---------------------------------------------------------------- 4. INIS SONRASI KONTROLLER
adim("park_fren1",
 "PARK FRENİ: ÇEKİLİ\n\nYERİ: Sol dizinizin üzerindeki panel. İniş takımı kolunun solunda, PARKING BRAKE (park freni) yazan anahtar.\n\nİŞLEM: Gaz tamamen kısıkken anahtara SAĞ tıklayınız; YUKARI konuma gelmelidir. Ardından [W] tuşunu bırakabilirsiniz." + OTO,
 "Park freni. Sol dizinizin üzerindeki panelde, iniş takımı kolunun solundaki anahtarı yukarı alınız. Gaz tamamen kısık olmalıdır.",
 ["PTR-LGCP-TMB-PRKNG-357"], arg=[(357, 0.7, 1)], enaz=3,
 hata="Park freni çekili değil. Gazı tamamen kısınız, ardından PARKING BRAKE anahtarına SAĞ tıklayınız.")

adim("fren_kapat",
 "HIZ FRENİ: KAPALI\n\nİŞLEM: Joystick 8. düğme veya [LCtrl + B].\n\nTEYİT: Sol paneldeki küçük pencerede CLOSED (kapalı) yazmalıdır. Ders ilerlemezse [BOŞLUK ÇUBUĞU]'na basınız.",
 "Hız frenini kapatınız. Sekizinci düğme. Küçük pencerede kapalı yazısını teyit ediniz.",
 [HIZFREN], mandal=[c_uarg(U, 182, -1, 0.05)], enaz=3,
 hata="Hız freni açık görünüyor. Joystick 8. düğme veya [LCtrl + B]. Pencerede CLOSED yazıyorsa [BOŞLUK ÇUBUĞU] ile devam ediniz.")

adim("probe",
 "SENSÖR ISITICISI: KAPALI\n\nYERİ: Sol konsolun EN ARKASI. Sola ve iyice geriye bakınız. TEST panelindeki PROBE HEAT (sensör ısıtıcısı) anahtarı.\n\nİŞLEM: Anahtarın ORTADA, OFF konumunda olduğunu teyit ediniz.\n\nNEDEN: Isıtıcı, hız sensörlerinin buzlanmasını önler. Yerde hava akımı olmadığından açık kalırsa sensörler aşırı ısınır." + YAP,
 "Sensör ısıtıcısı. Sola ve iyice geriye bakınız. Sol konsolun en arkasındaki anahtarın ortada, yani kapalı olduğunu teyit ediniz.",
 ["PTR-TESTCP-TMB-PROBE-578"], bosluk=True, arg=[(578, *OFF)],
 hata="Sensör ısıtıcısı kapalı değil. Anahtar yukarıdaysa sol, aşağıdaysa sağ tıklayınız.", once=[a_group(6148), a_group(6296)])

adim("koltuk",
 "FIRLATMA KOLTUĞU: EMNİYETTE\n\nYERİ: Koltuğun sol ön tarafı, sol bacağınızın yanındaki emniyet kolu.\n\nİŞLEM: Kola tıklayınız; YUKARI konuma kalkmalıdır.\n\nNEDEN: Kol yukarıdayken koltuk ateşlenmez. Yerde yanlışlıkla fırlatma böyle önlenir." + YAP,
 "Fırlatma koltuğu. Koltuğun sol ön tarafındaki emniyet kolunu yukarı kaldırınız. Koltuk artık ateşlenmez. Ardından boşluk çubuğuna basınız.",
 ["PTR-SEAT-ARM-LOCK-785"], bosluk=True, arg=[(785, *OFF)],
 hata="Fırlatma koltuğu emniyette değil. Emniyet koluna sol tıklayınız; kol YUKARI kalkmalıdır.")

adim("master2",
 "SİLAH ANA EMNİYETİ: KAPALI, İKİNCİ TEYİT\n\nYERİ: Sol ekranın solundaki dar panel, MASTER ARM anahtarı.\n\nİŞLEM: ORTA konumda (OFF, silahlar kilitli) olduğunu yeniden teyit ediniz.\n\nNEDEN: Yer personeli, silahlar kilitli değilken uçağa yaklaşmaz." + YAP,
 "Silah ana emniyeti, ikinci teyit. Anahtarın orta konumda, silahların kilitli olduğunu teyit ediniz.",
 ["PTR-CLCP-TMB-MASTER-105"], bosluk=True, arg=[(105, *OFF)],
 hata="Silah ana emniyeti orta konumda değil. Anahtar yukarıdaysa sol, aşağıdaysa sağ tıklayınız.")

adim("laser2",
 "LAZER EMNİYETİ: KAPALI, İKİNCİ TEYİT\n\nYERİ: Silah ana emniyetinin biraz üstündeki LASER ARM anahtarı.\n\nİŞLEM: AŞAĞIDA (OFF, kapalı) olduğunu yeniden teyit ediniz." + YAP,
 "Lazer emniyeti, ikinci teyit. Anahtarın aşağıda, kapalı olduğunu teyit ediniz.",
 ["PTR-CLCP-TMB-LASER-103"], bosluk=True, arg=[(103, *OFF)],
 hata="Lazer emniyeti kapalı değil. Anahtarın üzerine gelip sol tıklayınız.")

adim("isik_taksi",
 "IŞIKLAR: TAKSİ\n\nYERİ: Sol dizinizin üzerindeki panel, LIGHTS (ışıklar) anahtarı.\n\nİŞLEM: Anahtarı en AŞAĞI, TAXI (yer hareketi) konumuna alınız. İki kez sol tıklamanız gerekir.\n\nNEDEN: İniş ışığı çok güçlüdür ve yer personelinin gözünü alır." + YAP,
 "Işık anahtarını en aşağı, taksi konumuna alınız. İki kez sol tıklayınız.",
 ["PTR-LGCP-TMB-LIGHTS-360"], bosluk=True, arg=[(360, -1, -0.7)],
 hata="Işık anahtarı TAXI konumunda değil. Anahtar en AŞAĞIDA olmalıdır; üzerine gelip sol tıklayınız.")

adim("parka_git",
 "PARK YERİNE TAKSİ\n\n1. Gazı bir miktar artırınız. Park freni kendiliğinden bırakır; bırakmazsa anahtara sol tıklayınız.\n2. Boş bir park yerine ilerleyiniz. Azami hız: düzde 30, dönüşte 10 knot.\n3. Park yerinde gazı kısınız ve [W] ile durunuz.\n\nDurduğunuzda [BOŞLUK ÇUBUĞU]'na basınız.",
 "Park yerine taksi yapınız. Gazı bir miktar artırdığınızda park freni kendiliğinden bırakır. Azami hız düzde otuz, dönüşte on knot. Durduğunuzda boşluk çubuğuna basınız.",
 ["PTR-LGCP-TMB-PRKNG-357"], bosluk=True, kosul=[[c_slow(U, 1)]], enaz=3,
 hata="Uçak hareket hâlinde. Gazı tamamen kısınız ve [W] tuşunu basılı tutunuz.")

adim("park_fren2",
 "PARK FRENİ: ÇEKİLİ\n\nYERİ: Sol dizinizin üzerindeki panel, PARKING BRAKE (park freni) anahtarı.\n\nİŞLEM: Gaz tamamen kısıkken SAĞ tıklayınız; YUKARI konuma gelmelidir." + OTO,
 "Park frenini çekiniz. Gaz tamamen kısık olmalıdır.",
 ["PTR-LGCP-TMB-PRKNG-357"], arg=[(357, 0.7, 1)], enaz=2,
 hata="Park freni çekili değil. Gazı tamamen kısınız, ardından PARKING BRAKE anahtarına SAĞ tıklayınız.")

adim("isik_kapat",
 "IŞIKLAR: KAPALI\n\nYERİ: Aynı paneldeki LIGHTS (ışıklar) anahtarı.\n\nİŞLEM: Anahtarı ORTAYA, OFF (kapalı) konumuna alınız. Bir kez sağ tıklayınız." + YAP,
 "Işık anahtarını orta konuma alarak kapatınız.",
 ["PTR-LGCP-TMB-LIGHTS-360"], bosluk=True, arg=[(360, *OFF)],
 hata="Işık anahtarı orta konumda değil. Aşağıdaysa sağ, yukarıdaysa sol tıklayınız.")

# ---------------------------------------------------------------- 5. SISTEMLERI KAPATMA
adim("ins",
 "SİSTEM KAPATMA 1/6: SEYRÜSEFER SİSTEMİ\n\nYERİ: Sağ konsol. Sağa ve aşağıya bakınız. AVIONICS POWER (elektronik sistemler) panelinde INS yazan döner düğme.\n\nİŞLEM: Düğmeyi en SOLA, OFF (kapalı) konumuna getiriniz. Fare tekerleğini kullanınız.\n\nNEDEN: INS, uçağın konumunu hesaplayan hassas sistemdir. Motor durmadan en az 10 saniye önce kapatılır." + OTO,
 "Sistemleri kapatıyoruz. Sağa ve aşağıya bakınız. Seyrüsefer sistemi düğmesini en sola, kapalı konuma getiriniz.",
 ["PTR-AVIPWR-LVR-INS-719"], arg=[(719, -0.05, 0.05)], enaz=3,
 hata="INS düğmesi OFF konumunda değil. Üzerinde fare tekerleğini çevirerek en sola getiriniz.")

adim("fcr",
 "SİSTEM KAPATMA 2/6: RADAR\n\nYERİ: Sağ konsolun ön tarafı, SNSR PWR (sensör gücü) paneli. FCR (atış kontrol radarı) yazan anahtar.\n\nİŞLEM: Anahtarı AŞAĞI, OFF konumuna alınız; sol tıklayınız." + OTO,
 "Radar. Sağ konsolun ön tarafındaki radar anahtarını aşağı, kapalı konuma alınız.",
 ["PTR-SNSR-TMB-FCR-672"], arg=[(672, *OFF)], enaz=2,
 hata="Radar anahtarı (FCR) açık. Üzerine gelip sol tıklayınız.")

adim("ralt",
 "SİSTEM KAPATMA 3/6: RADAR ALTİMETRE\n\nYERİ: Aynı panelde, radar anahtarının sağındaki RDR ALT anahtarı. Yere olan mesafeyi radarla ölçer.\n\nİŞLEM: En AŞAĞI, OFF konumuna alınız. Üç konumludur; iki kez sol tıklamanız gerekebilir." + OTO,
 "Radar altimetre. Hemen sağındaki anahtarı en aşağı konuma alınız. İki kez sol tıklamanız gerekebilir.",
 ["PTR-SNSR-TMB-RDR-673"], arg=[(673, -1, -0.7)], enaz=2,
 hata="Radar altimetre anahtarı (RDR ALT) en aşağıda değil. Bir kez daha sol tıklayınız.")

adim("avi4",
 "SİSTEM KAPATMA 4/6: GÖREV SİSTEMLERİ\n\nYERİ: Sağ konsol, AVIONICS POWER paneli. Yan yana dört anahtar kutuyla işaretlidir:\n- MMC: görev bilgisayarı\n- ST STA: silah istasyonları\n- MFD: iki ekran\n- UFC: ön tuş takımı\n\nİŞLEM: Dördünü de AŞAĞI, OFF konumuna alınız. Ekranların kararması normaldir." + OTO,
 "Görev sistemleri. Sağ konsolda işaretli dört anahtarı kapatınız. Ekranların kararması normaldir.",
 ["PTR-AVIPWR-TMB-MMC-715", "PTR-AVIPWR-TMB-STSTA-716", "PTR-AVIPWR-TMB-MFD-717", "PTR-AVIPWR-TMB-UFC-718"],
 arg=[(715, *OFF), (716, *OFF), (717, *OFF), (718, *OFF)], enaz=2,
 hata="Dört anahtardan en az biri açık. MMC, ST STA, MFD ve UFC anahtarlarının tümü aşağıda olmalıdır.")

adim("gps_dl",
 "SİSTEM KAPATMA 5/6: UYDU KONUMU VE VERİ BAĞI\n\nYERİ: Aynı panelde işaretli iki anahtar:\n- GPS: uydu ile konum belirleme\n- DL: diğer uçaklarla veri bağı\n\nİŞLEM: İkisini de AŞAĞI, OFF konumuna alınız." + OTO,
 "Uydu konumu ve veri bağı. Aynı panelde işaretli iki anahtarı kapatınız.",
 ["PTR-AVIPWR-TMB-GPS-720", "PTR-AVIPWR-TMB-DL-721"], arg=[(720, *OFF), (721, *OFF)], enaz=2,
 hata="GPS veya DL anahtarı açık. İkisinin de üzerine gelip sol tıklayınız.")

adim("mids",
 "SİSTEM KAPATMA 6/6: BİLGİ DAĞITIM TERMİNALİ\n\nYERİ: Aynı panelin arka ucundaki MIDS LVT döner düğmesi. Veri bağının telsiz birimidir.\n\nİŞLEM: Düğmeyi OFF konumuna getiriniz. OFF, üç konumun ORTADAKİDİR. ZERO konumuna geçmeyiniz; o konum kayıtlı şifreleri siler." + OTO,
 "Bilgi dağıtım terminali. Panelin arka ucundaki döner düğmeyi orta konuma getiriniz. Orta konumu geçmeyiniz.",
 ["PTR-AVIPWR-LVR-MIDS-723"], arg=[(723, 0.05, 0.15)], enaz=2,
 hata="MIDS LVT düğmesi OFF konumunda değil. OFF, üç konumun ORTADAKİDİR. Fare tekerleğini kullanınız.")

adim("motor",
 "MOTOR: KAPALI\n\nİŞLEM: Gaz tamamen kısıkken [RShift + End] tuşlarına basınız. Yakıt kesilir ve motor durur.\n\nTEYİT: Sağdaki işaretli göstergede motor devrinin (RPM) yüzde 20'nin altına indiğini izleyiniz.\n\nİkaz ışıklarının yanması bu aşamada normaldir." + OTO,
 "Motoru durdurunuz. Gaz tamamen kısıkken, sağ Shift ve End tuşlarına birlikte basınız. Motor devrinin yüzde yirminin altına indiğini teyit ediniz. İkaz ışıkları normaldir.",
 [(0.695, -0.315, 0.279, 0.07)], arg=[(95, -1, 0.114)], enaz=3,
 hata="Motor devri yüzde 20'nin üzerinde. Gazı tamamen geri çekiniz, [RShift + End] tuşlarına basınız ve bekleyiniz.")

adim("jfs",
 "ÇALIŞTIRMA MOTORU IŞIĞI: SÖNÜK\n\nYERİ: Sol konsolun önündeki motor çalıştırma paneli, JFS anahtarının solundaki RUN (çalışıyor) ışığı. JFS, ana motoru çalıştırmak için kullanılan küçük motordur.\n\nİŞLEM: Işığın SÖNÜK olduğunu gözle teyit ediniz. Yanıyorsa yer personeline bildirilir." + BOS,
 "Sol konsolun önündeki motor çalıştırma paneline bakınız. İşaretli ışığın sönük olduğunu teyit ediniz.",
 ["PTR-ENGSTART-BTN-RUN-445"], bosluk=True)

adim("epu",
 "ACİL GÜÇ ÜNİTESİ IŞIKLARI: SÖNÜK\n\nYERİ: Sol konsol, ELEC (elektrik) paneli. MAIN PWR anahtarının sağ arkasındaki EPU GEN ve EPU PMG ışıkları.\n\nİŞLEM: İkisinin de SÖNÜK olduğunu gözle teyit ediniz.\n\nNEDEN: Acil güç ünitesi zehirli yakıt (hidrazin) kullanır. Işık yanıyorsa yer personeli uçağa yaklaştırılmaz." + BOS,
 "Biraz arkadaki elektrik paneline bakınız. Acil güç ünitesinin iki ışığının da sönük olduğunu teyit ediniz.",
 [EPUISIK], bosluk=True)

adim("ana_guc",
 "ANA ELEKTRİK GÜCÜ: KAPALI\n\nYERİ: Sol konsol, ELEC (elektrik) paneli. MAIN PWR (ana güç) yazan anahtar.\n\nİŞLEM: Anahtarı en AŞAĞI, OFF konumuna alınız. Üç konumludur; iki kez sol tıklayınız." + OTO,
 "Ana elektrik gücünü kapatınız. Aynı paneldeki anahtarı en aşağı alınız. İki kez sol tıklayınız.",
 ["PTR-ELEC-TMB-MPWR-510"], arg=[(510, -1, -0.7)], enaz=2,
 hata="Ana güç anahtarı (MAIN PWR) kapalı değil. En aşağıda olmalıdır; bir kez daha sol tıklayınız.")

adim("kanopi_kilit",
 "KANOPİ KİLİDİ: AÇIK\n\nYERİ: Sol dizinizin üzerindeki panelin yanındaki sarı kanopi (kokpit camı) kolu.\n\nİŞLEM: Kola tıklayınız; YUKARI konuma kalkmalıdır." + OTO,
 "Kanopi kilidi. Solunuzdaki sarı kolu yukarı kaldırınız.",
 ["PTR-LARMS-CNPOPN-600"], arg=[(600, *OFF)], enaz=2,
 hata="Kanopi kilitli. Sarı kola tıklayınız; kol YUKARI kalkmalıdır.")

adim("kanopi_ac",
 "KANOPİ: AÇIK\n\nYERİ: Sarı kolun solunda, yan duvardaki küçük kanopi anahtarı.\n\nİŞLEM: Anahtarı YUKARI, OPEN (aç) konumuna alınız; sağ tıklayınız. Klavye: [LCtrl + C]." + OTO,
 "Kanopiyi açınız. Hemen solundaki küçük anahtarı yukarı alınız.",
 ["PTR-LARMS-TMB-OPN-606"], kosul=[[c_arg(606, 0.5, 1)], [c_arg(7, 0.2, 1)]], enaz=2,
 hata="Kanopi açılmıyor. Yan duvardaki anahtara SAĞ tıklayınız veya [LCtrl + C] tuşlarına basınız.")

adim("son",
 "GÖREV TAMAMLANDI\n\nKartal 1, uçağı emniyetle indirdiniz, park ettiniz ve kapatma kontrol listesini eksiksiz tamamladınız. Tebrik ederim.\n\nDersi bitirmek için [ESC] tuşuna basınız.",
 "Kartal Bir, görev tamamlandı. Uçağı emniyetle indirdiniz ve kontrol listesini eksiksiz uyguladınız. Tebrik ederim. Öğretmen pilot, tamam.", enaz=0)

SES_HATA = "Teyit edilemedi. Ekrandaki açıklamayı inceleyiniz."
