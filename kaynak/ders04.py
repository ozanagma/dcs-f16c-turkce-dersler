"""4. ders: duz yaklasma ile inis - kucuk adimli surum.
Her adim: kimlik, metin, ses (okunus), isaretler, gecis kosulu.
  bosluk=True        : [BOSLUK] beklenir
  arg=[(no,min,max)] : kokpit anahtari bu aralikta olmadan gecilmez
"""
from mizlib import *
AD = "4. Ders: Düz Yaklaşma ile İniş"
U = 7039                       # oyuncunun ucagi
OFF = (-0.3, 0.3)
BOS = "\n\n[BOŞLUK ÇUBUĞU] ile devam et."
YAP = "\n\nYaptıktan sonra [BOŞLUK ÇUBUĞU]'na bas. Kontrol edeceğim."
OTO = "\n\nDoğru yapınca kendiliğinden devam edeceğim."

YAKIT   = (0.65, -0.436, 0.364, 0.09)
ADI     = (0.683, -0.415, 0.0, 0.10)
SAI     = (0.785, -0.189, 0.147, 0.09)
ALTI    = (0.69, -0.32, 0.045, 0.09)
TEKER   = (0.59, -0.42, -0.316, 0.07)
HIZFREN = (0.507, -0.539, -0.432, 0.05)
EPUISIK = (0.082, -0.628, -0.442, 0.05)
HUD     = ("PTR-HUD-CENTER", 0.16)

S = []
def adim(id, metin, ses, isaret=(), bosluk=False, arg=(), kosul=None, enaz=1, hata=None, once=(), mandal=None):
    S.append(dict(id=id, metin=metin, ses=ses, isaret=list(isaret), bosluk=bosluk, arg=list(arg), kosul=kosul, enaz=enaz, hata=hata, once=list(once), mandal=mandal))

# ---------------------------------------------------------------- 1. HAZIRLIK (duraklatilmis)
adim("giris",
 "4. DERS: DÜZ YAKLAŞMA İLE İNİŞ\n\nUçak şu an havada duruyor, acelen yok. Her adımda TEK bir iş yapacaksın.\n\n- Yapacağın yer kokpitte işaret kutusuyla gösterilir.\n- Anahtarlarda konumu kontrol ederim. Yanlışsa ilerlemem ve ne yapman gerektiğini söylerim.\n- Fare: anahtarın üstüne gel; sağ tık yukarı, sol tık aşağı iter.\n- Bir adımda takılırsan: telsiz menüsünü aç ([\\], Türkçe klavyede Enter'ın solundaki virgül tuşu) > F10 > \"Bu adımı geç\"." + BOS,
 "Dördüncü derse hoş geldin. Bu derste düz yaklaşmayla iniş yapacağız. Uçak şu an havada duruyor, acelen yok. Her adımda tek bir iş yapacaksın. Yapacağın yeri kokpitte işaret kutusuyla göstereceğim, anahtarları da kontrol edeceğim. Hazır olunca boşluk çubuğuna bas.",
 bosluk=True, enaz=3)

adim("yakit_oku",
 "YAKIT 1/4: TOPLAM YAKITI OKU\n\nNEREDE: Sağ aşağıda. Sağ ekranın (MFD) sağ altında, sağ dizinin üstündeki yuvarlak FUEL göstergesi. Kutuyla işaretli.\n\nYAP: Göstergenin alt kısmındaki rakamlı pencereyi oku. Bu, toplam yakıttır (libre). Şu an 2800 civarında, yani iniş için yeterli." + BOS,
 "Önce yakıta bakalım. Sağ aşağıya bak. Sağ ekranın sağ altında, yuvarlak yakıt göstergesi var. Alt kısmındaki rakam toplam yakıtını gösterir. İki bin sekiz yüz libre civarında olmalı.",
 [YAKIT], bosluk=True)

adim("yakit_sec",
 "YAKIT 2/4: YAKIT SEÇİCİ DÜĞME\n\nNEREDE: Ortada, bacaklarının arasındaki panelin sağ tarafı. Üstünde FUEL QTY SEL yazan döner düğme.\n\nYAP: Düğme NORM konumunda olmalı. Değilse sağ veya sol tıkla ya da fare tekerleğiyle NORM'a çevir. Bu düğme, az önceki göstergenin hangi depoları göstereceğini seçer." + YAP,
 "Şimdi yakıt seçici düğme. Ortada, bacaklarının arasındaki panelin sağ tarafında. Düğme norm konumunda olmalı. Değilse norm konumuna çevir, sonra boşluk çubuğuna bas.",
 ["PTR-CDCP-TMB-FMODE-158"], bosluk=True, arg=[(158, 0.05, 0.15)],
 hata="FUEL QTY SEL düğmesi NORM'da değil. Düğmenin üstünde fare tekerleğini çevir, işaret çizgisi NORM yazısını göstersin.")

adim("yakit_igne",
 "YAKIT 3/4: DENGEYE BAK\n\nNEREDE: Yine sağdaki yuvarlak FUEL göstergesi.\n\nYAP: İki iğneye bak. AL arka ve sol depolar, FR ön ve sağ depolardır. İğnelerin dibinde KIRMIZI görünmüyorsa yakıt dengelidir. Yapacak bir şey yok, sadece bak." + BOS,
 "Tekrar sağdaki yakıt göstergesine bak. İki iğnenin dibinde kırmızı görünmüyorsa yakıt dengelidir.",
 [YAKIT], bosluk=True)

adim("yakit_besleme",
 "YAKIT 4/4: MOTOR BESLEME DÜĞMESİ\n\nNEREDE: Sol konsol. Sola ve aşağıya bak: gaz kolunun arkasında, dış duvar tarafında, FUEL panelindeki ENGINE FEED düğmesi.\n\nYAP: Düğme NORM konumunda olmalı. NORM'da yakıt kendiliğinden dengelenir. Dengesizlik olsaydı bu düğmeyle düzeltirdin." + YAP,
 "Şimdi sola ve aşağıya bak. Gaz kolunun arkasında, motor besleme düğmesi var. Norm konumunda olmalı. Kontrol et ve boşluk çubuğuna bas.",
 ["PTR-FUELCP-TMB-ENGFEED-556"], bosluk=True, arg=[(556, 0.05, 0.15)],
 hata="ENGINE FEED düğmesi NORM'da değil. Düğmenin üstünde fare tekerleğini çevir ve NORM'a getir.")

adim("isik_inis",
 "İNİŞ IŞIĞINI AÇ\n\nNEREDE: Sol dizinin üstündeki panel. İniş takımı kolunun (ucu tekerlek biçimli kol) sol altında, LIGHTS yazan üç konumlu anahtar.\n\nYAP: Anahtarı en YUKARI, LANDING konumuna al. Üstüne gelip sağ tıkla.\n\nKule ve diğer pilotlar seni daha kolay görür." + YAP,
 "Sol dizinin üstündeki panele bak. İniş takımı kolunun sol altında ışık anahtarı var. Anahtarı en yukarı, iniş konumuna al ve boşluk çubuğuna bas.",
 ["PTR-LGCP-TMB-LIGHTS-360"], bosluk=True, arg=[(360, 0.7, 1)],
 hata="LIGHTS anahtarı LANDING'de değil. Anahtar en YUKARIDA olmalı: üstüne gel ve sağ tıkla.")

adim("master_arm",
 "MASTER ARM KAPALI MI?\n\nNEREDE: Sol ekranın (MFD) hemen solundaki dar panel. MASTER ARM yazan anahtar.\n\nYAP: Anahtar ORTADA, OFF konumunda olmalı. Yukarısı silahları açar, aşağısı SIMULATE'dir." + YAP,
 "Sol ekranın hemen solundaki dar panele bak. Master arm anahtarı ortada, yani kapalı olmalı. Kontrol et ve boşluk çubuğuna bas.",
 ["PTR-CLCP-TMB-MASTER-105"], bosluk=True, arg=[(105, *OFF)],
 hata="MASTER ARM ortada (OFF) değil. Yukarıdaysa sol tıkla, aşağıdaysa sağ tıkla.")

adim("laser_arm",
 "LASER ARM KAPALI MI?\n\nNEREDE: Aynı dar panel. MASTER ARM'ın biraz üstündeki LASER ARM anahtarı.\n\nYAP: Anahtar AŞAĞIDA, OFF konumunda olmalı." + YAP,
 "Aynı panelde, biraz yukarıda lazer anahtarı var. Aşağıda, yani kapalı olmalı. Kontrol et ve boşluk çubuğuna bas.",
 ["PTR-CLCP-TMB-LASER-103"], bosluk=True, arg=[(103, *OFF)],
 hata="LASER ARM kapalı değil. Anahtarın üstüne gel ve sol tıkla; aşağı insin.")

adim("ufuk_hud",
 "UFUK KONTROLÜ 1/3: HUD\n\nNEREDE: Tam karşında, ön camdaki yeşil gösterge (HUD).\n\nYAP: Uzun ufuk çizgisine bak. Burnun ne kadar yukarıda veya aşağıda, kanatların ne kadar yatık olduğunu aklında tut. Birazdan iki göstergeyle karşılaştıracaksın." + BOS,
 "Şimdi ufuk göstergelerini karşılaştıracağız. Önce tam karşındaki yeşil göstergeye bak. Burnun ve kanatların durumunu aklında tut.",
 [HUD], bosluk=True)

adim("ufuk_adi",
 "UFUK KONTROLÜ 2/3: ANA UFUK GÖSTERGESİ (ADI)\n\nNEREDE: Ortada, bacaklarının arasındaki panelde, üstü mavi altı koyu renkli büyük küre.\n\nYAP: Küredeki burun ve yatış durumu HUD ile aynı mı diye bak." + BOS,
 "Şimdi ortada, bacaklarının arasındaki paneldeki küreye bak. Bu ana ufuk göstergesi. Az önce gördüğünle aynı durumu göstermeli.",
 [ADI], bosluk=True)

adim("ufuk_sai",
 "UFUK KONTROLÜ 3/3: YEDEK UFUK GÖSTERGESİ\n\nNEREDE: Sağ ekranın (MFD) üstündeki küçük yuvarlak ufuk göstergesi. Kutulardan biri göstergeyi, diğeri sağ altındaki düğmesini gösterir.\n\nYAP: O da aynı durumu göstermeli. Farklıysa düğmesine sol tıklayıp basılı tut, sonra bırak; gösterge sıfırlanır." + BOS,
 "Son olarak sağ ekranın üstündeki küçük yedek göstergeye bak. O da aynı durumu göstermeli. Farklıysa düğmesine basılı tutup bırak.",
 [SAI, "PTR-SAI-LVR-CAGE-P-66"], bosluk=True)

adim("altimetre_basinc",
 "ALTİMETRE 1/3: BASINÇ AYARI\n\nNEREDE: Orta panelin sağ üstündeki yuvarlak yükseklik saati (altimetre). Ayar düğmesi saatin sol alt köşesinde.\n\nYAP: Saatin içindeki küçük basınç penceresinde 29.92 yazmalı. Değilse ayar düğmesinin üstünde fare tekerleğini çevir." + YAP,
 "Şimdi yükseklik saatine bak. Orta panelin sağ üstünde. Küçük pencerede yirmi dokuz doksan iki yazmalı. Değilse sol alt köşedeki düğmeyi fare tekerleğiyle çevir ve boşluk çubuğuna bas.",
 [ALTI, "PTR-ALT-LVR-SET-62"], bosluk=True, arg=[(58, 0.85, 0.99), (57, 0.85, 0.99)],
 hata="Basınç 29.92 görünmüyor. Altimetrenin sol alt köşesindeki düğmenin üstünde fare tekerleğini çevir. Pencerede 29.92 yazıyorsa ve ilerlemiyorsa: telsiz menüsü > F10 > \"Bu adımı geç\".")

adim("altimetre_pneu",
 "ALTİMETRE 2/3: YEDEK MODU DENE\n\nNEREDE: Aynı saatin sağ alt köşesindeki küçük kol.\n\nYAP: Kola sağ tıkla (PNEU). Saatin üstünde PNEU yazan küçük bayrak çıkar. Yükseklik, HUD'daki yükseklikten en fazla 75 feet farklı olmalı." + OTO,
 "Aynı saatin sağ alt köşesinde küçük bir kol var. Sağ tıkla. Saatte pinömatik yazısı çıkacak. Yükseklik öndeki göstergeyle neredeyse aynı kalmalı.",
 ["PTR-ALT-TMB-MODE-60", ALTI], kosul=[[c_arg(61, 0.5, 1)], [c_arg(60, 0.5, 1)]], enaz=3,
 hata="Mod kolu henüz PNEU'ya geçmedi. Altimetrenin sağ alt köşesindeki kola SAĞ tıkla ve bir saniye basılı tut.")

adim("altimetre_elect",
 "ALTİMETRE 3/3: NORMAL MODA DÖN\n\nNEREDE: Aynı kol.\n\nYAP: Bu kez SOL tıkla (ELECT). PNEU bayrağı kaybolmalı." + OTO,
 "Şimdi aynı kola sol tıkla. Yazı kaybolsun, saat normal moda dönsün.",
 ["PTR-ALT-TMB-MODE-60", ALTI], kosul=[[c_arg(61, -1, 0.3), c_arg(60, -1, 0.3)]], enaz=4,
 hata="Saat hâlâ PNEU modunda. Aynı kola SOL tıkla ve bir saniye basılı tut.")

adim("pod",
 "HEDEFLEME PODU (SADECE BİLGİ)\n\nUçakta hedefleme podu olsaydı, inişten önce ekranlardan birinde podun sayfasını (TGP) açıp STBY seçerdin. Böylece kamera kapanır, pistten sıçrayan taşlardan korunurdu.\n\nBu derste pod yok, yapacak bir şey yok." + BOS,
 "Kısa bir bilgi. Uçakta hedefleme podu olsaydı, inişten önce kamerasını kapatırdın. Bu derste pod yok, devam et.",
 bosluk=True)

# ---------------------------------------------------------------- 2. UCMADAN ONCE YERLERI OGREN (hala duraklatilmis)
adim("on_giris",
 "UÇMADAN ÖNCE: 5 ŞEYİN YERİNİ ÖĞREN\n\nBirazdan uçak hareket edecek ve okumaya vaktin az olacak. O yüzden uçarken lazım olacak yerleri şimdi, uçak dururken tek tek göstereceğim." + BOS,
 "Birazdan uçak hareket edecek. Uçarken lazım olacak beş yeri şimdi, uçak dururken göstereceğim.",
 bosluk=True)

adim("on_kol",
 "1/5: İNİŞ TAKIMI KOLU\n\nNEREDE: Sol dizinin üstündeki panelin sağında, ucu tekerlek biçimli büyük kol.\n\nUÇARKEN: Kola tıkla ya da [G] tuşuna bas (joystick 9. düğme). ŞİMDİ İNDİRME, sadece yerini öğren." + BOS,
 "Bir. İniş takımı kolu. Sol dizinin üstünde, ucu tekerlek biçimli kol. Uçarken ge tuşuyla ya da joystickteki dokuzuncu düğmeyle indireceksin. Şimdi indirme.",
 ["PTR-LGCP-ARM-LG-362"], bosluk=True)

adim("on_teker",
 "2/5: TEKERLEK IŞIKLARI\n\nNEREDE: İniş takımı kolunun sol üstünde, uçak çiziminin içindeki üç küçük ışık.\n\nUÇARKEN: Üçü de YEŞİL yanınca tekerlekler inmiş ve kilitlenmiş demektir." + BOS,
 "İki. Kolun sol üstünde üç küçük ışık var. Üçü de yeşil yanınca tekerlekler inmiş ve kilitlenmiş demektir.",
 [TEKER], bosluk=True)

adim("on_fren",
 "3/5: HIZ FRENİ\n\nTUŞ: Açmak için [LShift + B] BASILI TUT (joystick 7). Kapatmak için [LCtrl + B] (joystick 8).\n\nGÖSTERGESİ: Sol panelin sol alt köşesindeki küçük pencere (kutuyla işaretli). Kapalıyken CLOSED yazar, açıkken noktalar görünür." + BOS,
 "Üç. Hız freni. Açmak için joystickteki yedinci düğmeyi basılı tutacaksın. Kapatmak için sekizinci düğme. Durumunu sol paneldeki küçük pencerede görürsün.",
 [HIZFREN], bosluk=True)

adim("on_aoa",
 "4/5: HÜCUM AÇISI (AoA) IŞIKLARI\n\nNEREDE: HUD'un hemen solundaki dikey üç ışık.\n- Üstteki kırmızı: çok yavaşsın.\n- Ortadaki yeşil halka: hız doğru.\n- Alttaki sarı: hızlısın.\n\nHEDEF: Yaklaşmada yaklaşık 11 derece. F-16'da 11 derecede alttaki sarı da yanabilir, bu normaldir." + BOS,
 "Dört. Öndeki göstergenin hemen solunda dikey üç ışık var. Üstteki kırmızı yanarsa yavaşsın. Ortadaki yeşil yanarsa hızın doğru. Alttaki sarı yanarsa hızlısın.",
 [("PTR-AOA-LVL-794", 0.07)], bosluk=True)

adim("on_fpm",
 "5/5: HUD'DA NEREYE BAKACAKSIN\n\nNEREDE: Karşındaki HUD.\n- Küçük daire ve kanatçıkları: uçuş yolu işareti (FPM). Uçağın gerçekte GİTTİĞİ yeri gösterir.\n- Tekerlekler inince kesik bir -2.5 derece çizgisi eklenir.\n\nHEDEF: Daireyi ve -2.5 çizgisini birlikte pistin başına koyarsan süzülüş açın doğrudur." + BOS,
 "Beş. Öndeki göstergede kanatlı küçük bir daire var. Uçağın gerçekte gittiği yeri gösterir. Bu daireyi ve eksi iki buçuk derece çizgisini birlikte pistin başına koyacaksın.",
 [HUD], bosluk=True)

adim("ucus_hazir",
 "UÇUŞA HAZIR MISIN?\n\nSırayla şunlar olacak:\n1. Gazı azalt.\n2. İniş takımını indir.\n3. Hız frenini aç.\n4. 11 dereceye yavaşla.\n5. Kapılardan geçerek piste in.\n\nHer birini sırası gelince söyleyeceğim. Elini joysticke ve gaza koy.\n\n[BOŞLUK ÇUBUĞU]'na basınca uçak HAREKET EDER.",
 "Uçuşa hazır mısın? Elini joysticke ve gaza koy. Boşluk çubuğuna basınca uçak hareket edecek. Öndeki kapılardan geçerek uç.",
 bosluk=True, once=[a_gates(U, 1)])

# ---------------------------------------------------------------- 3. YAKLASMA (ucak hareketli, kisa komutlar)
adim("takim",
 "GAZI AZALT VE TEKERLEKLERİ İNDİR\n\n1. Gazı azalt. HUD'un solundaki hız 300'ün altında olsun.\n2. İniş takımını indir: [G] ya da joystick 9.\n3. Üç yeşil ışığı bekle.\n\nKapılardan geçmeye devam et.",
 "Gazı azalt. Hızın üç yüzün altındaysa iniş takımını indir. Üç yeşil ışığı bekle.",
 ["PTR-LGCP-ARM-LG-362", TEKER], arg=[(350, 0.2, 1), (351, 0.2, 1), (352, 0.2, 1)], enaz=3, once=[a_cmd(816)],
 hata="Üç yeşil ışık henüz yanmadı. İniş takımı kolunu indir: [G] ya da joystick 9. Hız 300'ün altında olmalı.")

adim("fren_ac",
 "TEKERLEKLER İNDİ. HIZ FRENİNİ AÇ\n\n[LShift + B] tuşunu ya da joystick 7'yi yaklaşık 3 saniye BASILI TUT.\n\nHız çok düşerse gazı biraz artır. Kendiliğinden geçmezse [BOŞLUK ÇUBUĞU]'na bas.",
 "Tekerlekler indi, aferin. Şimdi hız frenini aç. Joystickteki yedinci düğmeyi üç saniye basılı tut.",
 [HIZFREN], mandal=[c_uarg(U, 182, 0.2, 1)], enaz=2,
 hata="Hız freni açılmadı. [LShift + B] tuşunu ya da joystick 7'yi BASILI TUT. Açıksa [BOŞLUK ÇUBUĞU] ile geç.")

adim("aoa",
 "11 DERECEYE YAVAŞLA\n\nGazı azalt, burnu yavaşça kaldır. HUD'un solundaki ışıklarda YEŞİL halka yansın.\n\nJoystick'i sürekli çekmek yorarsa trim yap: joystick 5 basılıyken 12 burnu yukarı ayarlar. 2-3 kez kısa bas.",
 "Şimdi yavaşla. Gazı azalt, burnu yavaşça kaldır. Soldaki ışıklarda yeşil halka yansın. Kapılardan geçmeye devam et.",
 [("PTR-AOA-LVL-794", 0.07)],
 kosul=[[c_on(3001), c_tsf(3001, 3), c_arg(15, 0.28, 0.41)], [c_zone(U, 166)]], enaz=5)

adim("tut",
 "GÜZEL. BÖYLE TUT\n\n- Yükseklik azalıyorsa: gazı biraz ARTIR.\n- Yükseklik fazlaysa: gazı biraz AZALT.\n- Burnu küçük hareketlerle yönet, yeşil halkayı koru.\n\nKapılardan geçmeye devam et.",
 "Güzel, böyle tut. Yüksekliği gazla, burnu küçük hareketlerle ayarla.",
 [HUD], kosul=[[c_zone(U, 166)]], enaz=8)

adim("suzulus",
 "PİSTE NİŞAN AL\n\nHUD'daki kanatlı daireyi ve -2.5 derece çizgisini birlikte PİSTİN BAŞINA koy.\n\n- Daire pistin gerisinde kalıyorsa: gazı biraz artır.\n- Pist başının ilerisine kaçıyorsa: gazı biraz azalt.\n\nOlmazsa sorun değil: [ESC] ile çıkıp tekrar deneyebilirsin.",
 "Piste nişan al. Kanatlı daireyi ve eksi iki buçuk derece çizgisini pistin başına koy. Küçük düzeltmeler yap.",
 [], kosul=[[c_zone(U, 167), c_low(U, 75)]], enaz=5)

adim("flare",
 "PİSTİN ÜSTÜNDESİN: YUMUŞAK İN\n\n1. Daireyi pistin biraz ilerisine kaydır.\n2. Joystick'i YAVAŞÇA geri çek, alçalmayı yumuşat. Düz uçuşa geçme.\n3. Gazı tamamen kıs.",
 "Joysticki yavaşça geri çek. Gazı tamamen kıs. Yumuşak in.",
 [], kosul=[[c_slow(U, 72), c_low(U, 4)]], enaz=2)

adim("burun_havada",
 "TEKER KOYDUN. BURNU HAVADA TUT\n\nJoystick'i hafif geride tut, burun havada kalsın. Bu, uçağı havayla frenler. Burnu 13 dereceden fazla kaldırma, kuyruk yere değer.\n\nHız 100'e düşene kadar bekle. Henüz fren yapma.",
 "Teker koydun. Burnu hafifçe havada tut. Hız yüze düşene kadar bekle.",
 [], kosul=[[c_slow(U, 51.5), c_low(U, 4)]], enaz=1)

adim("fren",
 "BURNU İNDİR VE FREN YAP\n\n1. Burnu yavaşça piste indir.\n2. Hız frenini tam aç: joystick 7 ya da [LShift + B] basılı.\n3. Joystick'i tamamen geri çek.\n4. Tekerlek freni: [W] basılı tut.\n\nPistin ortasında kalmak için dümeni kullan (joystick'i sağa sola çevir).",
 "Burnu yavaşça indir. Hız frenini tam aç. Joysticki geri çek ve çift ve tuşuyla fren yap. Pistin ortasında kal.",
 [], kosul=[[c_slow(U, 15.4), c_low(U, 4)]], enaz=1)

adim("pist_cik",
 "TEBRİKLER, İNDİN! PİSTTEN ÇIK\n\n1. Burun tekerleği yönlendirmesini aç: [S] ya da joystick 3.\n2. Yavaşça ilerle, ilk SOL taksi yoluna dön. Dönüşte hız 10 civarı olsun.\n3. Pistten tamamen çıkınca [W] ile DUR.\n\nDurduktan sonra [BOŞLUK ÇUBUĞU]'na bas. Durup durmadığını kontrol edeceğim.",
 "Tebrikler, indin. Şimdi burun tekerleği yönlendirmesini aç. Joystickte üçüncü düğme. İlk sol taksi yoluna dön ve pistten çıkınca dur. Durunca boşluk çubuğuna bas.",
 [], bosluk=True, kosul=[[c_slow(U, 1)]], enaz=3,
 hata="Uçak hâlâ hareket ediyor. Gazı tamamen kıs ve [W] tuşunu basılı tut.")

# ---------------------------------------------------------------- 4. INIS SONRASI
adim("park_fren1",
 "PARK FRENİNİ ÇEK\n\nNEREDE: Sol dizinin üstündeki panel. İniş takımı kolunun solunda, PARKING BRAKE yazan anahtar.\n\nYAP: Gaz tamamen kısıkken anahtara SAĞ tıkla; YUKARI, PARKING BRAKE konumuna gelsin. Artık [W] tuşunu bırakabilirsin." + OTO,
 "Sol dizinin üstündeki panelde, iniş takımı kolunun solunda park freni anahtarı var. Gaz tamamen kısıkken sağ tıkla, yukarı gelsin.",
 ["PTR-LGCP-TMB-PRKNG-357"], arg=[(357, 0.7, 1)], enaz=3,
 hata="Park freni çekili değil. Gazı tamamen kıs, sonra PARKING BRAKE anahtarına SAĞ tıkla.")

adim("fren_kapat",
 "HIZ FRENİNİ KAPAT\n\nTUŞ: [LCtrl + B] ya da joystick 8.\n\nKONTROL: Sol paneldeki küçük pencerede CLOSED yazmalı. Kendiliğinden geçmezse [BOŞLUK ÇUBUĞU]'na bas.",
 "Hız frenini kapat. Joystickte sekizinci düğme. Küçük pencerede kapalı yazısını göreceksin.",
 [HIZFREN], mandal=[c_uarg(U, 182, -1, 0.05)], enaz=3,
 hata="Hız freni hâlâ açık. [LCtrl + B] ya da joystick 8. CLOSED yazıyorsa [BOŞLUK ÇUBUĞU] ile geç.")

adim("probe",
 "PROBE HEAT KAPALI MI?\n\nNEREDE: Sol konsolun EN ARKASI. Sola ve iyice geriye bak: TEST panelindeki PROBE HEAT anahtarı.\n\nYAP: Anahtar ORTADA, OFF konumunda olmalı. Yerde açık kalırsa hava akışı olmadığı için sensörler aşırı ısınır." + YAP,
 "Şimdi sola ve iyice geriye bak. Sol konsolun en arkasında sensör ısıtma anahtarı var. Ortada, yani kapalı olmalı. Boşluk çubuğuna bas.",
 ["PTR-TESTCP-TMB-PROBE-578"], bosluk=True, arg=[(578, *OFF)],
 hata="PROBE HEAT ortada (OFF) değil. Anahtar yukarıdaysa üstüne gel ve sol tıkla.", once=[a_group(6148), a_group(6296)])

adim("koltuk",
 "FIRLATMA KOLTUĞUNU EMNİYETE AL\n\nNEREDE: Koltuğun sol ön tarafında, sol bacağının yanındaki emniyet kolu.\n\nYAP: Kola tıkla, YUKARI kalksın. Artık koltuk yanlışlıkla ateşlenmez." + YAP,
 "Koltuğun sol ön tarafında, bacağının yanında emniyet kolu var. Tıkla, yukarı kalksın. Sonra boşluk çubuğuna bas.",
 ["PTR-SEAT-ARM-LOCK-785"], bosluk=True, arg=[(785, *OFF)],
 hata="Koltuk hâlâ ateşlemeye hazır. Emniyet kolunun üstüne gel ve sol tıkla; kol YUKARI kalkmalı.")

adim("master2",
 "MASTER ARM'I TEKRAR KONTROL ET\n\nNEREDE: Sol ekranın solundaki dar panel, MASTER ARM anahtarı.\n\nYAP: Ortada, OFF olmalı. Yer personeli uçağa yaklaşmadan önce her zaman yeniden bakılır." + YAP,
 "Sol ekranın solundaki master arm anahtarına tekrar bak. Ortada, yani kapalı olmalı.",
 ["PTR-CLCP-TMB-MASTER-105"], bosluk=True, arg=[(105, *OFF)],
 hata="MASTER ARM ortada (OFF) değil. Yukarıdaysa sol tıkla, aşağıdaysa sağ tıkla.")

adim("laser2",
 "LASER ARM'I TEKRAR KONTROL ET\n\nNEREDE: MASTER ARM'ın biraz üstündeki LASER ARM anahtarı.\n\nYAP: Aşağıda, OFF olmalı." + YAP,
 "Onun üstündeki lazer anahtarı da aşağıda, yani kapalı olmalı.",
 ["PTR-CLCP-TMB-LASER-103"], bosluk=True, arg=[(103, *OFF)],
 hata="LASER ARM kapalı değil. Üstüne gel ve sol tıkla.")

adim("isik_taksi",
 "İNİŞ IŞIĞINI TAKSİ IŞIĞINA ÇEVİR\n\nNEREDE: Sol dizinin üstündeki panel, LIGHTS anahtarı.\n\nYAP: Anahtarı en AŞAĞI, TAXI konumuna al. İki kez sol tıkla. İniş ışığı çok güçlüdür, yerdekilerin gözünü alır." + YAP,
 "Sol dizinin üstündeki ışık anahtarını en aşağı, taksi konumuna al. İki kez sol tıkla.",
 ["PTR-LGCP-TMB-LIGHTS-360"], bosluk=True, arg=[(360, -1, -0.7)],
 hata="LIGHTS anahtarı TAXI'de değil. Anahtar en AŞAĞIDA olmalı: üstüne gel ve sol tıkla.")

adim("parka_git",
 "PARK YERİNE GİT\n\n1. Gazı biraz artır; park freni kendiliğinden bırakır. Bırakmazsa anahtara sol tıkla.\n2. Boş bir park yerine yavaşça ilerle: düzde en fazla 30, dönüşte 10 knot.\n3. Park yerinde gazı kıs ve [W] ile dur.\n\nDurunca [BOŞLUK ÇUBUĞU]'na bas.",
 "Şimdi park yerine git. Gazı biraz artır, park freni kendiliğinden bırakır. Yavaş git. Park yerinde dur ve boşluk çubuğuna bas.",
 ["PTR-LGCP-TMB-PRKNG-357"], bosluk=True, kosul=[[c_slow(U, 1)]], enaz=3,
 hata="Uçak hâlâ hareket ediyor. Gazı tamamen kıs ve [W] tuşunu basılı tut.")

adim("park_fren2",
 "PARK FRENİNİ YİNE ÇEK\n\nNEREDE: Sol dizinin üstündeki panel, PARKING BRAKE anahtarı.\n\nYAP: Gaz tamamen kısıkken SAĞ tıkla, YUKARI gelsin." + OTO,
 "Park frenini yine çek. Gaz tamamen kısıkken anahtara sağ tıkla.",
 ["PTR-LGCP-TMB-PRKNG-357"], arg=[(357, 0.7, 1)], enaz=2,
 hata="Park freni çekili değil. Gazı tamamen kıs, sonra PARKING BRAKE anahtarına SAĞ tıkla.")

adim("isik_kapat",
 "IŞIĞI KAPAT\n\nNEREDE: Aynı paneldeki LIGHTS anahtarı.\n\nYAP: Anahtarı ORTAYA, OFF konumuna al. Bir kez sağ tıkla." + YAP,
 "Aynı paneldeki ışık anahtarını ortaya, kapalı konuma al.",
 ["PTR-LGCP-TMB-LIGHTS-360"], bosluk=True, arg=[(360, *OFF)],
 hata="LIGHTS anahtarı ortada (OFF) değil. Aşağıdaysa sağ tıkla, yukarıdaysa sol tıkla.")

# ---------------------------------------------------------------- 5. SISTEMLERI KAPAT
adim("ins",
 "SİSTEMLERİ KAPAT 1/6: INS\n\nNEREDE: Sağ konsol. Sağa ve aşağıya bak: AVIONICS POWER panelindeki INS yazan döner düğme.\n\nYAP: Düğmeyi en SOLA, OFF konumuna çevir (fare tekerleği ya da sol tık). Motoru kapatmadan en az 10 saniye önce yapılır." + OTO,
 "Şimdi sistemleri kapatacağız. Sağa ve aşağıya bak. Sağ konsoldaki döner düğmeyi en sola, kapalı konuma çevir.",
 ["PTR-AVIPWR-LVR-INS-719"], arg=[(719, -0.05, 0.05)], enaz=3,
 hata="INS düğmesi OFF'ta değil. Üstünde fare tekerleğini çevir, en sola kadar gitsin.")

adim("fcr",
 "SİSTEMLERİ KAPAT 2/6: RADAR\n\nNEREDE: Sağ konsolun ön tarafı, SNSR PWR paneli. FCR yazan anahtar.\n\nYAP: Anahtarı AŞAĞI, OFF konumuna al (sol tık)." + OTO,
 "Sağ konsolun ön tarafında radar anahtarı var. Aşağı, kapalı konuma al.",
 ["PTR-SNSR-TMB-FCR-672"], arg=[(672, *OFF)], enaz=2,
 hata="FCR anahtarı hâlâ açık. Üstüne gel ve sol tıkla.")

adim("ralt",
 "SİSTEMLERİ KAPAT 3/6: RADAR ALTİMETRE\n\nNEREDE: Aynı panel, FCR'nin sağındaki RDR ALT anahtarı.\n\nYAP: En AŞAĞI, OFF konumuna al. Üç konumludur, iki kez sol tıklaman gerekebilir." + OTO,
 "Hemen sağındaki radar altimetre anahtarını en aşağı al. İki kez sol tıklaman gerekebilir.",
 ["PTR-SNSR-TMB-RDR-673"], arg=[(673, -1, -0.7)], enaz=2,
 hata="RDR ALT anahtarı en aşağıda değil. Üstüne gel ve bir kez daha sol tıkla.")

adim("avi4",
 "SİSTEMLERİ KAPAT 4/6: DÖRT ANAHTAR\n\nNEREDE: Sağ konsol, AVIONICS POWER paneli. INS düğmesinin sağındaki sıra: MMC, ST STA, MFD, UFC. Dördü de kutuyla işaretli.\n\nYAP: Dördünü de AŞAĞI, OFF konumuna al (sol tık). Ekranlar kapanacak, bu normal." + OTO,
 "Sağ konsolda, yan yana dört anahtar işaretli. Dördünü de kapat. Ekranlar sönecek, bu normal.",
 ["PTR-AVIPWR-TMB-MMC-715", "PTR-AVIPWR-TMB-STSTA-716", "PTR-AVIPWR-TMB-MFD-717", "PTR-AVIPWR-TMB-UFC-718"],
 arg=[(715, *OFF), (716, *OFF), (717, *OFF), (718, *OFF)], enaz=2,
 hata="Dört anahtardan en az biri hâlâ açık. MMC, ST STA, MFD ve UFC'nin hepsi aşağıda olmalı.")

adim("gps_dl",
 "SİSTEMLERİ KAPAT 5/6: GPS VE DL\n\nNEREDE: Aynı panel, dörtlü sıranın solunda GPS ve DL anahtarları. İkisi de işaretli.\n\nYAP: İkisini de AŞAĞI, OFF konumuna al." + OTO,
 "Aynı panelde, işaretli iki anahtarı da kapat.",
 ["PTR-AVIPWR-TMB-GPS-720", "PTR-AVIPWR-TMB-DL-721"], arg=[(720, *OFF), (721, *OFF)], enaz=2,
 hata="GPS veya DL hâlâ açık. İkisinin de üstüne gelip sol tıkla.")

adim("mids",
 "SİSTEMLERİ KAPAT 6/6: MIDS\n\nNEREDE: Aynı panelin arka ucundaki MIDS LVT döner düğmesi.\n\nYAP: Düğmeyi OFF konumuna çevir. OFF ortadaki konumdur; ZERO'ya kadar gitme." + OTO,
 "Panelin arka ucundaki döner düğmeyi ortaya, kapalı konuma getir.",
 ["PTR-AVIPWR-LVR-MIDS-723"], arg=[(723, 0.05, 0.15)], enaz=2,
 hata="MIDS LVT düğmesi OFF'ta değil. OFF, üç konumun ORTADAKİDİR. Fare tekerleğiyle çevir.")

adim("motor",
 "MOTORU KAPAT\n\nTUŞ: Gaz tamamen kısıkken [RShift + End].\n\nNE OLACAK: Yakıt kesilir, motor yavaşlar. İkaz ışıkları yanar, bu normaldir.\n\nKONTROL: Sağdaki motor göstergelerinden RPM'in 20'nin altına düşmesini bekle (kutuyla işaretli)." + OTO,
 "Şimdi motoru kapat. Gaz tamamen kısıkken sağ şift ve end tuşlarına birlikte bas. Motor devri yüzde yirminin altına düşene kadar bekle. İkaz ışıkları normal.",
 [(0.695, -0.315, 0.279, 0.07)], arg=[(95, -1, 0.114)], enaz=3,
 hata="Motor devri hâlâ yüzde 20'nin üstünde. Gazı tamamen geri çek, sonra [RShift + End] tuşlarına bas ve bekle.")

adim("jfs",
 "JFS IŞIĞI SÖNÜK MÜ?\n\nNEREDE: Sol konsolun önü, motor çalıştırma paneli. JFS anahtarının solundaki RUN ışığı.\n\nYAP: Işık SÖNÜK olmalı. Yanıyorsa yer personeline bildirilir. Sadece bak." + BOS,
 "Sol konsolun önünde, motor çalıştırma panelindeki ışığa bak. Sönük olmalı.",
 ["PTR-ENGSTART-BTN-RUN-445"], bosluk=True)

adim("epu",
 "EPU IŞIKLARI SÖNÜK MÜ?\n\nNEREDE: Sol konsol, ELEC paneli. MAIN PWR anahtarının sağ arkasındaki EPU GEN ve EPU PMG ışıkları.\n\nYAP: İkisi de SÖNÜK olmalı. Yanıyorlarsa acil güç ünitesi çalışmak üzere olabilir, bu tehlikelidir. Sadece bak." + BOS,
 "Biraz arkadaki elektrik panelinde iki küçük ışık var. İkisi de sönük olmalı.",
 [EPUISIK], bosluk=True)

adim("ana_guc",
 "ANA GÜCÜ KAPAT\n\nNEREDE: Sol konsol, ELEC paneli. MAIN PWR yazan anahtar.\n\nYAP: Anahtarı en AŞAĞI, OFF konumuna al. Üç konumludur: iki kez sol tıkla." + OTO,
 "Aynı paneldeki ana güç anahtarını en aşağı al. İki kez sol tıkla.",
 ["PTR-ELEC-TMB-MPWR-510"], arg=[(510, -1, -0.7)], enaz=2,
 hata="MAIN PWR OFF'ta değil. En aşağıda olmalı: üstüne gel ve bir kez daha sol tıkla.")

adim("kanopi_kilit",
 "KANOPİNİN KİLİDİNİ AÇ\n\nNEREDE: Solda, sol dizinin üstündeki panelin yanında, sarı kanopi kolu.\n\nYAP: Kola tıkla, YUKARI kalksın." + OTO,
 "Solda sarı kanopi kolu var. Tıkla, kilidi açılsın.",
 ["PTR-LARMS-CNPOPN-600"], arg=[(600, *OFF)], enaz=2,
 hata="Kanopi hâlâ kilitli. Sarı kola tıkla; kol YUKARI kalkmalı.")

adim("kanopi_ac",
 "KANOPİYİ AÇ\n\nNEREDE: Sarı kolun solunda, yan duvardaki küçük kanopi anahtarı.\n\nYAP: Anahtarı YUKARI (OPEN) al: sağ tıkla. Ya da [LCtrl + C]." + OTO,
 "Son iş. Hemen solunda, yan duvardaki anahtarı yukarı al. Kanopi açılacak.",
 ["PTR-LARMS-TMB-OPN-606"], kosul=[[c_arg(606, 0.5, 1)], [c_arg(7, 0.2, 1)]], enaz=2,
 hata="Kanopi açılmıyor. Yan duvardaki anahtara SAĞ tıkla ya da [LCtrl + C] tuşlarına bas.")

adim("son",
 "TEBRİKLER! DERS BİTTİ\n\nUçağı piste indirdin, park ettin ve bütün sistemleri kendin kapattın.\n\nEtrafa bakmaya devam edebilir ya da [ESC] ile dersi bitirebilirsin.",
 "Tebrikler, ders bitti. Uçağı indirdin, park ettin ve kapattın. Eskeyp tuşuyla dersi bitirebilirsin.", enaz=0)

SES_HATA = "Henüz olmadı. Ekrandaki açıklamaya tekrar bak."
