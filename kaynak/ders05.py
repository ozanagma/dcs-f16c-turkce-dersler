"""5. ders: tepe donusu (overhead break) ile inis.
Zor bolumlerden once ucak sabitlenir (komut 816) ve hareket anlatilir; ucus adimlarinda degerler canli okunur."""
import math
from ortak import *
AD = "5. Ders: Tepe Dönüşü ile İniş"
YAKIT_KG = 2000
DUR = a_cmd(816)                                   # ucagi sabitler / serbest birakir
DOGRUDAN = 951
RADYO = [(DOGRUDAN, "Doğrudan uçuşa geç (brifing ekranında)")]
AOA_OK, GAZ_AZ, YAKIT_AZ, RA_DUZ, DONUS_YERI = 3001, 3002, 5001, 5002, 5003   # bayraklar: hucum acisi, gaz kisildi, yakit yetersiz, ruzgar alti duz ucus, donus noktasi

# --- bolgeler: pist basina gore (ileri, sag) metre ---
_X, _Z, _C, _S = -197784.8, 517046.7, math.cos(math.radians(331)), math.sin(math.radians(331))
def _yer(ileri, sag): return round(_X + ileri * _C - sag * _S, 1), round(_Z + ileri * _S + sag * _C, 1)
PIST_BASI, PIST = 672, 669                         # gorevde var olan bolgeler: pist basi oncesi; pist basindan itibaren
DONUS_B, UZAK_B = 9101, 9102                       # esas donus siniri (pist basinin 2300 m gerisi) ve en uzak sinir (4500 m)
BOLGE = [(DONUS_B, "Esas Donus Siniri", *_yer(-5300, -2000), 3000), (UZAK_B, "Esas Donus En Uzak", *_yer(-7500, -2000), 3000)]
YARDIMCI = [('ra_aoa', AOA_OK, [[c_arg(15, 0.28, 0.41)]]), ('kir', GAZ_AZ, [[c_arg(95, 0, 0.65)]])]   # 95: motor devri, 0.65 yaklasik yuzde 86

S, adim = adimlar()
# ---------------------------------------------------------------- 1. KISA KONTROLLER (ucak sabit)
adim("giris",
 "5. DERS BRİFİNGİ: TEPE DÖNÜŞÜ İLE İNİŞ\n\nKartal 1, burası Öğretmen Pilot. Bugünkü göreviniz, Gudauta meydanına tepe dönüşü (overhead break) yaparak inmektir. Pistin üzerinden hızlı geçecek, keskin bir dönüşle yavaşlayacak, pistin yanından dolaşıp ineceksiniz.\n\n- Zor bölümlerden önce uçak havada sabitlenir; sıradaki hareket o sırada anlatılır.\n- Uçuş sırasında hız, yükseklik ve yatış bu ekranda canlı yazılır, gereken düzeltme bildirilir.\n- Bir adımı atlamak için: telsiz menüsü ([\\], Türkçe klavyede Enter'ın solundaki virgül tuşu) > F10 > \"Bu adımı geç\".\n- Tekrar uçuyorsanız: F10 > \"Doğrudan uçuşa geç\" seçiniz, ardından [BOŞLUK ÇUBUĞU]'na basınız." + BOS,
 "Kartal Bir, burası öğretmen pilot. Bugünkü göreviniz, Gudauta meydanına tepe dönüşü yaparak inmektir. Pistin üzerinden hızlı geçecek, keskin bir dönüşle yavaşlayacak ve pistin yanından dolaşıp ineceksiniz. Zor bölümlerden önce uçağı havada sabitleyip hareketi anlatacağım. Hazır olduğunuzda boşluk çubuğuna basınız.",
 bosluk=True, enaz=3, dal=[(DOGRUDAN, "ucus_hazir")])

adim("yakit_oku",
 "KONTROL 1/4: YAKIT\n\nYERİ: Sağ dizinizin üzerindeki yuvarlak yakıt göstergesi (FUEL). Alt kısımdaki rakam toplam yakıttır.\n\nİŞLEM: Göstergedeki değeri aşağıdakiyle karşılaştırınız.\n\nBu iniş için gereken en az miktar: 1500 libre. Değer kontrol edilecektir.\n\nNEDEN: Yaklaşma bozulursa pas geçip yeniden denemek için yedek yakıt gerekir." + BOS,
 "Dört kısa kontrol yapacağız. Birincisi yakıt. Sağ dizinizin üzerindeki yakıt göstergesine bakınız ve değeri ekrandakiyle karşılaştırınız.",
 [YAKIT], bosluk=True, kosul=[[c_off(YAKIT_AZ)]],
 hata="Yakıtınız 1500 librenin altında. Bu miktarla yeni bir deneme payı kalmaz. Görevi tam yakıtla yeniden başlatınız: [LShift + R].",
 ucus="""local c=d.u:getDesc() local lb=DERS.yu(d.u:getFuel()*((c and c.fuelMassMax) or 3249)*2.20462,50)
 if lb<1500 then DERS.bayrak('5001') end
 return 'ŞU ANKİ YAKITINIZ: '..tostring(lb)..' libre  >  '..((lb>=1500 and 'UYGUN') or 'YETERSİZ: görevi yeniden başlatınız, [LShift + R]')""")

adim("altimetre_3004",
 "KONTROL 2/4: ALTİMETRE AYARI 30.04\n\nKULE BİLGİSİ: \"Kartal 1, altimetre 30.04.\"\n\nYERİ: Orta panelin sağ üstündeki yuvarlak yükseklik göstergesi. Ayar düğmesi göstergenin sol alt köşesindedir.\n\nİŞLEM: Ayar düğmesinin üzerinde fare tekerleğini çeviriniz. Göstergenin içindeki küçük pencerede 30.04 okunmalıdır.\n\nNEDEN: Bu iniş belirli bir yükseklikte uçulur. Yanlış basınç ayarında göstergeniz yaklaşık 100 feet hatalı okur." + YAP,
 "İkinci kontrol, altimetre. Kule, otuz sıfır dört değerini bildirdi. Orta panelin sağ üstündeki yükseklik göstergesinin sol alt köşesindeki düğmeyi çeviriniz. Küçük pencerede otuz sıfır dört okunmalıdır. Ardından boşluk çubuğuna basınız.",
 [ALTI, "PTR-ALT-LVR-SET-62"], bosluk=True,
 kosul=[[c_arg(56, 0.25, 0.35), c_arg(59, 0.15, 0.65), c_arg(57, *a), c_arg(58, *b)] for a in ((-0.05, 0.1), (0.95, 1.05)) for b in ((-0.05, 0.1), (0.95, 1.05))],
 hata="Basınç 30.04 olarak okunamadı. Altimetrenin sol alt köşesindeki düğmenin üzerinde fare tekerleğini çeviriniz. Pencerede 30.04 yazdığı hâlde ders ilerlemiyorsa: telsiz menüsü > F10 > \"Bu adımı geç\".")

adim("isik_inis",
 "KONTROL 3/4: İNİŞ IŞIĞI AÇIK\n\nYERİ: Sol dizinizin üzerindeki panel. İniş takımı kolunun (ucu tekerlek biçimli kol) sol altında, LIGHTS (ışıklar) yazan üç konumlu anahtar.\n- YUKARI (LANDING): iniş ışığı\n- ORTA (OFF): kapalı\n- AŞAĞI (TAXI): yer hareketi ışığı\n\nİŞLEM: Anahtarı YUKARI, LANDING konumuna alınız." + YAP,
 "İniş ışığı. Sol dizinizin üzerindeki panelde, iniş takımı kolunun sol altındaki ışık anahtarını en yukarı konuma alınız. Ardından boşluk çubuğuna basınız.",
 ["PTR-LGCP-TMB-LIGHTS-360"], bosluk=True, arg=[(360, 0.7, 1)],
 hata="Işık anahtarı LANDING konumunda değil. Anahtar en YUKARIDA olmalıdır; üzerine gelip sağ tıklayınız.")

adim("master_arm",
 "KONTROL 4/4: SİLAH ANA EMNİYETİ KAPALI\n\nYERİ: Sol ekranın hemen solundaki dar panel. Üzerinde MASTER ARM (silah ana emniyeti) yazan üç konumlu anahtar.\n- YUKARI (MASTER ARM): Silahlar ateşlenebilir.\n- ORTA (OFF): Silahlar kilitlidir.\n- AŞAĞI (SIMULATE): Eğitim konumu; silah bırakılmaz.\n\nİŞLEM: Anahtarın ORTA konumda olduğunu teyit ediniz." + YAP,
 "Silah ana emniyeti. Sol ekranın hemen solundaki dar panele bakınız. Anahtar yukarıdayken silahlar ateşlenebilir, ortadayken kilitlidir, aşağıdayken yalnızca eğitim amaçlı çalışır. İniş için orta konumda olduğunu teyit ediniz.",
 ["PTR-CLCP-TMB-MASTER-105"], bosluk=True, arg=[(105, *OFF)],
 hata="Silah ana emniyeti orta konumda değil. Anahtar yukarıdaysa sol, aşağıdaysa sağ tıklayınız.")

# ---------------------------------------------------------------- 2. PATERN BRIFINGI (ucak sabit, semali)
adim("patern",
 "İNİŞ PATERNİ: GENEL GÖRÜNÜŞ\n\nSoldaki şema, uçacağınız yolu yukarıdan gösterir. Beş bölümü vardır:\n1. İLK YAKLAŞMA: Pistle aynı hatta, hızlı ve alçalmadan.\n2. TEPE DÖNÜŞÜ: Pist başının üzerinde sola keskin dönüş.\n3. RÜZGÂR ALTI: Pistin yanında, ters yönde düz uçuş.\n4. ESAS DÖNÜŞ: Alçalarak piste dönüş.\n5. SON YAKLAŞMA: 4. derste uçtuğunuz düz yaklaşma.\n\nNEDEN: Uçaklar meydana hızlı gelir, dönüşte hızla yavaşlar ve kısa aralıklarla inebilir. Uçak, inişe kadar meydandan uzaklaşmaz." + BOS,
 "Kontroller tamamlandı. Şimdi uçacağınız yolu tanıyalım. Soldaki şemaya bakınız. Yol beş bölümden oluşur. İlk yaklaşma, tepe dönüşü, rüzgâr altı, esas dönüş ve son yaklaşma. Her bölümü sırayla anlatacağım.",
 bosluk=True, resim="05_patern.png")

adim("p1",
 "1. BÖLÜM: İLK YAKLAŞMA\n\nHEDEF: Pistle aynı hatta 300 knot hız ve 1550 feet yükseklik. Meydan denizden 70 feet yüksektedir; böylece yerden yaklaşık 1500 feet yüksekte uçarsınız.\n\nNEREDEN OKUNUR: Ön cam göstergesinde (HUD), iki kutuyla işaretlidir.\n- SOLDAKİ ölçek: HIZ (knot)\n- SAĞDAKİ ölçek: YÜKSEKLİK (feet)\n\nYÖN: Göstergedeki yön yaklaşık 325 olmalıdır. Dönüşten sonra bunun tam tersine, yaklaşık 145'e uçacaksınız." + BOS,
 "Birinci bölüm, ilk yaklaşma. Pistle aynı hatta, üç yüz knot hız ve bin beş yüz elli feet yükseklikle uçacaksınız. Ön cam göstergesinde soldaki ölçek hızınızı, sağdaki ölçek yüksekliğinizi gösterir.",
 [HUD_HIZ, HUD_YUK], bosluk=True, resim="05_bolum1.png")

adim("p2_yer",
 "2. BÖLÜM: TEPE DÖNÜŞÜ - NEREDE BAŞLAR\n\nPist başı burnunuzun altında kaybolduğunda pistin üzerindesiniz demektir. Teker koyma noktası tam altınızda kalır ve kokpitten görünmez.\n\nDÖNÜŞ KOMUTU: Yeri siz tahmin etmeyeceksiniz. Ekranda dönüşe kalan saniye sayılır ve pist başında \"Şimdi, sola\" komutu verilir.\n\nGERÇEK UÇUŞTA: Pistin yanındaki bir bina veya yol dönemeci önceden seçilir; bu nokta yanınıza geldiğinde dönülür." + BOS,
 "İkinci bölüm, tepe dönüşü. Dönüş, pist başının üzerinde başlar. Bu nokta tam altınızda kaldığı için kokpitten görünmez. Yeri tahmin etmenize gerek yok. Dönüş komutunu ben vereceğim.",
 bosluk=True, resim="05_bolum2.png")

adim("p2_gaz",
 "2. BÖLÜM: TEPE DÖNÜŞÜ - NASIL YAVAŞLANIR\n\nDönüşe girerken iki işlem yapılır:\n\n1. GAZ: Motor devrini yüzde 80 civarına azaltınız. Devir, orta panelin sağındaki yuvarlak RPM (motor devri) göstergesinden okunur; kutuyla işaretlidir.\n2. HIZ FRENİ: Joystick 7. düğmeyi veya [LShift + B] tuşlarını BASILI tutunuz. Göstergesi sol panelin sol alt köşesindeki küçük penceredir; açıkken noktalar görünür.\n\nHız freni inişe kadar açık kalır.\n\nŞu anda dokunmayınız. Yalnızca yerlerini belirleyiniz." + BOS,
 "Dönüşe girerken yavaşlayacaksınız. Gazı azaltıp motor devrini yüzde seksen civarına getiriniz ve hız frenini açınız. Hız freni yedinci düğmedir, basılı tutulur. Şu anda dokunmayınız, yalnızca göstergelerin yerini belirleyiniz.",
 [DEVIR, HIZFREN], bosluk=True)

adim("p2_yatis",
 "2. BÖLÜM: TEPE DÖNÜŞÜ - NASIL DÖNÜLÜR\n\n1. Joysticki sola yatırınız; kanatlar yaklaşık 70 derece yatınca ortalayınız.\n2. Joysticki geri çekiniz. Uçağı burnu çeker, yatış yalnızca yönü belirler. Çekiş yaklaşık 3 G olmalıdır: ağırlığınızı üç katı hissettiren kuvvet. Ön cam göstergesinin sol üst köşesindeki sayıdır.\n3. YÜKSEKLİĞİ KORUMA: Kanatlı daireyi (uçuş yolu işareti) UFUK ÇİZGİSİNİN üzerinde tutunuz.\n\n- Daire ufkun altına inerse alçalıyorsunuz: yatışı azaltınız.\n- Daire ufkun üstüne çıkarsa yükseliyorsunuz: yatışı artırınız.\n\nYatış açınız uçuş sırasında bu ekranda yazılır." + BOS,
 "Dönüş şöyle yapılır. Levyeyi sola yatırınız ve yetmiş derece yatışta ortalayınız. Ardından levyeyi geri çekiniz. Kanatlı daireyi ufuk çizgisinin üzerinde tutunuz. Daire ufkun altına inerse yatışı azaltınız. Üstüne çıkarsa yatışı artırınız.",
 [HUD], bosluk=True, resim="05_bolum2.png")

adim("p345",
 "3, 4 VE 5. BÖLÜMLER\n\n3. RÜZGÂR ALTI: Pist solunuzda kalır. İniş takımını indirir, 11 derece hücum açısına yavaşlarsınız.\n4. ESAS DÖNÜŞ: Alçalarak sola döner, pistin karşısına gelirsiniz.\n5. SON YAKLAŞMA: Pist başına yaklaşık 1 mil kala 300-400 feet yükseklikte, pistle aynı hatta olursunuz.\n\nBu bölümleri şimdi ezberlemenize gerek yok. Rüzgâr altında ve esas dönüşten önce uçak sabitlenecek, her hareket sırası geldiğinde anlatılacaktır." + BOS,
 "Üçüncü, dördüncü ve beşinci bölümlerde iniş takımını indirecek, alçalarak piste dönecek ve ineceksiniz. Bunları şimdi ezberlemenize gerek yok. Sırası geldiğinde uçağı yeniden sabitleyip anlatacağım.",
 bosluk=True, resim="05_bolum345.png")

adim("ucus_hazir",
 "UÇUŞA HAZIRLIK\n\nİLK GÖREVİNİZ: 300 knot hızı, 1550 feet yüksekliği ve pist hattını korumak. Önünüzde görünen kapılar yolu gösterir. Kapılar yalnızca kılavuzdur; birini kaçırırsanız ders bozulmaz.\n\nSağ elinizi joysticke, sol elinizi gaza alınız.\n\nİlk denemede kusursuz bir dönüş beklenmez. Baştan denemek için: [LShift + R].\n\nDİKKAT: [BOŞLUK ÇUBUĞU]'na bastığınızda uçak HAREKETE GEÇER.",
 "Kartal Bir, uçuşa hazırlanınız. Sağ elinizi levyeye, sol elinizi gaza alınız. İlk göreviniz, hızı, yüksekliği ve pist hattını korumaktır. İlk denemede kusursuz bir dönüş beklemiyorum. Boşluk çubuğuna bastığınızda uçak harekete geçecektir.",
 bosluk=True, once=[a_gates(U, 1)])

# ---------------------------------------------------------------- 3. ILK YAKLASMA VE TEPE DONUSU (ucus)
adim("ilk",
 "1. İLK YAKLAŞMA: 300 KNOT, 1550 FEET, PİST HATTI\n\nKüçük düzeltmeler yapınız. Sol eliniz gazda, dönüşe hazır olunuz.",
 "İlk yaklaşmadasınız. Hızı üç yüz knot, yüksekliği bin beş yüz elli feet tutunuz. Dönüşe hazır olunuz.",
 [HUD_HIZ, HUD_YUK], kosul=[[c_zone(U, PIST)]], enaz=3, once=[DUR],
 ucus="""local k=DERS.k k.hiz0=d.hiz k.msl0=d.msl
 local s=DERS.sat('HIZ',DERS.yu(d.hiz,5),' knot',290,310,'gazı bir miktar artırınız','gazı bir miktar azaltınız')..DERS.yuk(d)..DERS.hat(d,100)
 local c=math.max(0,math.floor(-d.ileri/math.max(d.V,30)))
 if d.ileri>2500 then return s..'DÖNÜŞ NOKTASI KAÇIRILDI. Baştan denemek için: [LShift + R]' end
 if c<=5 then return s..'DÖNÜŞE KALAN: '..tostring(c)..' saniye. HAZIR OLUNUZ' end
 return s..'DÖNÜŞE KALAN: '..tostring(c)..' saniye'""")

adim("kir",
 "2. TEPE DÖNÜŞÜ: ŞİMDİ, SOLA\n\n1. Sola 70 derece yatınız, joysticki geri çekiniz.\n2. Gaz yüzde 80. Hız freni AÇIK: joystick 7, basılı.\n3. Kanatlı daireyi UFUK ÇİZGİSİNDE tutunuz.",
 "Şimdi, sola. Yetmiş derece yatınız ve çekiniz. Gazı azaltınız, hız frenini açınız.",
 [HUD, DEVIR, HIZFREN], kosul=[[c_head(U, 130, 188)]], enaz=4,
 ucus="""local k=DERS.k local b=DERS.yu(-d.yatis,1)
 k.yat=math.max(k.yat or 0,b) k.ena=math.min(k.ena or d.msl,d.msl) k.enc=math.max(k.enc or d.msl,d.msl)
 if b<-30 then return 'YANLIŞ YÖN: SOLA dönünüz. Baştan denemek için: [LShift + R]' end
 local s=DERS.sat('SOLA YATIŞ',b,' derece',60,76,'daha fazla yatınız','yatışı azaltınız')
 s=s..DERS.yuk(d,1400,1700,'alçalıyorsunuz: yatışı azaltınız','yükseliyorsunuz: yatışı artırınız')
 local f=DERS.parca(d,182)
 if f then s=s..'HIZ FRENİ: '..((f>0.2 and 'AÇIK') or 'KAPALI  >  joystick 7, basılı tutunuz')..string.char(10) end
 local r=(d.yon-151)%360 if r>270 then r=0 end
 s=s..'GAZ: '..((DERS.dur({'3002'}) and 'kısıldı') or 'motor devri yüksek  >  gazı azaltınız, hedef yüzde 80')..string.char(10)
 return s..'HIZ: '..tostring(DERS.yu(d.hiz,5))..' knot'..string.char(10)..'KALAN DÖNÜŞ: '..tostring(DERS.yu(r,5))..' derece'""")

adim("dogrult",
 "TEPE DÖNÜŞÜ TAMAMLANIYOR: KANATLARI DÜZELTİNİZ\n\nJoysticki sağa vererek kanatları düzeltiniz, ardından çekişi bırakınız.\nÖn cam göstergesindeki yön yaklaşık 145 olmalıdır. Pist solunuzda kalır.",
 "Kanatları düzeltiniz. Yön, yüz kırk beş.",
 [HUD], kosul=[[c_head(U, 137, 165), c_bank(U, -12, 12)], [c_on(RA_DUZ)]], enaz=2,
 ucus="""local r=(d.yon-151+180)%360-180
 if math.abs(r)<=14 and math.abs(d.yatis)<12 and d.sure>=2 then DERS.bayrak('5002') end
 local s='YÖN: ' local a=DERS.yu(math.abs(r),1)
 if a<=8 then s=s..'UYGUN' elseif r>0 then s=s..tostring(a)..' derece daha SOLA' else s=s..tostring(a)..' derece SAĞA' end
 s=s..string.char(10)..'YATIŞ: '..tostring(DERS.yu(math.abs(d.yatis),1))..' derece'
 if math.abs(d.yatis)>=12 then s=s..((d.yatis<0 and '  >  joysticki sağa veriniz') or '  >  joysticki sola veriniz') else s=s..'  >  UYGUN' end
 return s..string.char(10)..DERS.yuk(d)""")

# ---------------------------------------------------------------- 4. RUZGAR ALTI (once ucak sabitlenir)
adim("ra_brif1",
 "UÇAK SABİTLENDİ. 3. BÖLÜM: RÜZGÂR ALTI 1/2\n\nTepe dönüşü tamamlandı. Şimdi pistin yanında, iniş yönünün tersine uçuyorsunuz. Pist solunuzdadır.\n\nUçak serbest kalınca iki işlem yapacaksınız:\n\n1. İNİŞ TAKIMI: Hız 300'ün altındadır. [G] veya joystick 9. düğme. Üç YEŞİL ışığı teyit ediniz. Kol ve ışıklar sol dizinizin üzerinde, kutuyla işaretlidir.\n2. YAVAŞLAMA: Gazı azaltınız, burnu yavaşça kaldırınız. Hedef 11 derece hücum açısıdır; ön cam göstergesinin solundaki YEŞİL halka yanar. (Hücum açısı: kanadın havayı karşılama açısı. Uçak yavaşladıkça büyür.)\n\nYükseklik 1550 feet civarında kalmalıdır." + BOS,
 "Tepe dönüşü tamamlandı, uçağı sabitledim. Pist şu anda solunuzda. Uçak serbest kalınca iki işlem yapacaksınız. Önce iniş takımını indirip üç yeşil ışığı teyit ediniz. Ardından gazı azaltınız ve burnu yavaşça kaldırarak on bir derece hücum açısına yavaşlayınız. Yüksekliği koruyunuz.",
 ["PTR-LGCP-ARM-LG-362", TEKER, AOA], bosluk=True, enaz=2, once=[DUR])

adim("ra_brif2",
 "3. BÖLÜM: RÜZGÂR ALTI 2/2 - NEREDE DÖNÜLÜR\n\nSOLA BAKINIZ: Sol kanat ucunuzu ve pisti bulunuz. Pist başı kanat ucunun gerisine kaydığında esas dönüş noktasındasınız.\n\nBu noktaya kadar DÜZ uçunuz. Ekranda kalan saniye yazılır; noktada uçak yeniden sabitlenecektir.\n\nTRİM (ince ayar): Joysticki sürekli çekmek gerekiyorsa joystick 5 basılıyken 12. düğmeye 2-3 kez kısa basınız.\n\nYetişemezseniz telaşlanmayınız. Düz uçmaya devam ediniz; önce takım ve hız, sonra dönüş.\n\nDİKKAT: [BOŞLUK ÇUBUĞU]'na bastığınızda uçak HAREKETE GEÇER.",
 "Şimdi sola bakınız. Sol kanat ucunu ve pisti bulunuz. Pist başı kanat ucunun gerisine kaydığında, dönüş noktasındasınız. O noktaya kadar düz uçunuz. Yetişemezseniz telaşlanmayınız, düz uçmaya devam ediniz. Boşluk çubuğuna bastığınızda uçak harekete geçecektir.",
 bosluk=True, resim="05_bolum3.png")

adim("takim",
 "3. RÜZGÂR ALTI: İNİŞ TAKIMI AŞAĞI\n\n[G] veya joystick 9. Üç YEŞİL ışığı teyit ediniz.\nDüz uçunuz, yüksekliği koruyunuz.",
 "İniş takımını indiriniz. Üç yeşili teyit ediniz.",
 ["PTR-LGCP-ARM-LG-362", TEKER], arg=[(350, 0.2, 1), (351, 0.2, 1), (352, 0.2, 1)], enaz=2, once=[DUR],
 ucus="""local a,b,c=DERS.parca(d,0),DERS.parca(d,3),DERS.parca(d,5) local s='İNİŞ TAKIMI: '
 if a and b and c then local e,g=math.min(a,b,c),math.max(a,b,c) if e>0.95 then s=s..'İNDİ, üç yeşili teyit ediniz' elseif g>0.03 then s=s..'iniyor, bekleyiniz' else s=s..'YUKARIDA  >  [G] veya joystick 9' end else s=s..'[G] veya joystick 9' end
 return s..string.char(10)..DERS.sat('HIZ',DERS.yu(d.hiz,5),' knot',0,295,'','300 altına inmelidir: gazı azaltınız')..DERS.yuk(d)""")

adim("ra_aoa",
 "ÜÇ YEŞİL TEYİT EDİLDİ. HÜCUM AÇISI: 11 DERECE\n\nGazı azaltınız, burnu yavaşça kaldırınız. Soldaki ışıklarda YEŞİL halka.\nAçı uygun olunca yüksekliği korumak için gazı yeniden artırınız.",
 "Üç yeşil teyit edildi. On bir derece hücum açısına yavaşlayınız. Yüksekliği koruyunuz.",
 [AOA], kosul=[[c_on(AOA_OK), c_arg(15, 0.26, 0.45), c_on(DONUS_YERI)], [c_on(AOA_OK), c_arg(15, 0.26, 0.45), c_zone(U, DONUS_B)], [c_zone(U, UZAK_B)]], enaz=3,
 ucus="""local k=DERS.k local y=math.min(2600,math.max(1600,math.abs(d.yan))) k.yan1=d.yan k.msl1=d.msl
 if d.ileri<=-y then DERS.bayrak('5003') end
 local s=DERS.aci(d)..DERS.yuk(d,1400,1750,'alçalıyorsunuz: gazı artırınız','yükseliyorsunuz: gazı azaltınız')
 local c=math.floor((d.ileri+y)/math.max(d.V,30))
 if c>0 then return s..'DÖNÜŞ NOKTASINA KALAN: '..tostring(c)..' saniye' end
 return s..'DÖNÜŞ NOKTASI GEÇİLDİ. Düz uçunuz, önce 11 dereceyi yakalayınız'""")

# ---------------------------------------------------------------- 5. ESAS DONUS (once ucak sabitlenir)
adim("ed_brif1",
 "UÇAK SABİTLENDİ. 4. BÖLÜM: ESAS DÖNÜŞ 1/2\n\nDönüş noktasındasınız. SOLA ve GERİYE bakınız: pist başı kanat ucunuzun gerisinde görünür.\n\nHAREKET:\n1. Sola 30-45 derece yatınız.\n2. Burnu indiriniz: kanatlı daire, ön cam göstergesindeki -5 çizgisinin hemen altında olsun.\n3. Hücum açısını 11-13 derecede tutunuz.\n\nTepe dönüşünden farkı: Bu dönüş daha yavaş, daha az yatışlı ve ALÇALARAK yapılır." + BOS,
 "Esas dönüş noktasındasınız, uçağı sabitledim. Sola ve geriye bakınız. Pist başı, kanat ucunuzun gerisinde görünür. Sola otuz ile kırk beş derece arasında yatınız ve burnu ufkun altına indiriniz. Bu dönüş, tepe dönüşünden daha yavaş ve alçalarak yapılır.",
 [HUD], bosluk=True, enaz=2, once=[DUR])

adim("ed_brif2",
 "4. BÖLÜM: ESAS DÖNÜŞ 2/2 - DÜZELTMELER\n\n- Hız azalıyor, açı 13'ü geçiyorsa: GAZI ARTIRINIZ.\n- Çok alçalıyorsanız: gazı artırınız, burnu hafifçe kaldırınız.\n- Yüksek kaldıysanız: gazı azaltınız.\n- Pist hattını geçecekseniz: yatışı 45 dereceye kadar artırınız, daha fazlasını DENEMEYİNİZ. Alçakta ve yavaşken fazla yatış uçağı düşürür.\n\nDönüş biterken pist tam karşınızda, yükseklik 300-400 feet olmalıdır. Ekranda olmanız gereken yükseklik de yazılır.\n\nDİKKAT: [BOŞLUK ÇUBUĞU]'na bastığınızda uçak HAREKETE GEÇER. Hemen dönmeye başlayınız.",
 "Dönüş sırasında hız azalırsa gazı artırınız. Yatış kırk beş dereceyi geçmesin. Alçakta ve yavaşken fazla yatış tehlikelidir. Dönüş bittiğinde pist tam karşınızda, yükseklik üç yüz ile dört yüz feet arasında olmalıdır. Boşluk çubuğuna bastığınızda uçak harekete geçecektir. Hemen dönmeye başlayınız.",
 [HUD, AOA], bosluk=True, resim="05_bolum4.png")

adim("esas",
 "4. ESAS DÖNÜŞ: SOLA, ALÇALARAK\n\nYatış 30-45 derece. Daire -5 çizgisinin hemen altında.\nHücum açısını gazla ve burunla koruyunuz.",
 "Esas dönüşe başlayınız. Sola yatınız, burnu indiriniz. Hücum açısını koruyunuz.",
 [HUD, AOA], kosul=[[c_head(U, 313, 349)]], enaz=6, once=[DUR],
 ucus="""local b=DERS.yu(-d.yatis,1) local r=(d.yon-331)%360 if r>270 then r=0 end
 local i=DERS.yu(350+1200*math.min(r,180)/180,50)
 if d.agl<60 and r>30 then return 'ÇOK ALÇAKSINIZ! Kanatları düzeltiniz, gazı sonuna kadar artırınız, burnu kaldırınız' end
 local s=DERS.sat('SOLA YATIŞ',b,' derece',28,46,'daha fazla yatınız','YATIŞI AZALTINIZ')
 s=s..DERS.sat('YÜKSEKLİK',DERS.yu(d.msl,10),' feet (olması gereken '..tostring(i)..')',i-200,i+200,'alçaksınız: gazı artırınız, burnu hafifçe kaldırınız','yüksektesiniz: gazı azaltınız, burnu indiriniz')..DERS.aci(d)
 if r<=35 then return s..'PİST KARŞINIZDA: kanatları düzeltmeye başlayınız' end
 return s..'KALAN DÖNÜŞ: '..tostring(DERS.yu(r,5))..' derece'""")

# ---------------------------------------------------------------- 6. SON YAKLASMA VE INIS
adim("son_yak",
 "5. SON YAKLAŞMA: KARTAL 1, İNİŞ SERBEST\n\nKanatları düzeltiniz. Kanatlı daireyi ve -2.5 derece çizgisini PİSTİN BAŞINA yerleştiriniz.\nBuradan sonrası 4. dersteki düz yaklaşmadır.",
 "Kartal Bir, iniş serbest. Kanatları düzeltiniz. Kanatlı daireyi pistin başına yerleştiriniz.",
 [AOA], kosul=[[c_zone(U, PIST_BASI), c_low(U, 15)], [c_zone(U, PIST), c_low(U, 30)]], enaz=4, once=[a_script("DERS.temas()")],
 ucus="""local k=DERS.k local m=150-d.ileri local e=math.deg(math.atan2(d.agl-2,math.max(m,50)))
 if m>300 and m<2500 then k.at=(k.at or 0)+d.aoa k.an=(k.an or 0)+1 end
 if (m>250 and m<900 and (math.abs(d.yan)>40+0.15*m or e>6.5)) or d.ileri>600 then return 'YAKLAŞMA UYGUN DEĞİL: PAS GEÇİNİZ'..string.char(10)..'Gaz sonuna kadar ileri, burnu kaldırınız. Baştan denemek için: [LShift + R]' end
 local s=DERS.hat(d,20)..'SÜZÜLÜŞ: '..string.format('%.1f',e)..' derece  >  '..((e<2 and 'alçaksınız: gazı artırınız') or (e>4 and 'yüksektesiniz: gazı azaltınız, daireyi pist başında tutunuz') or 'UYGUN')..string.char(10)..DERS.aci(d)
 return s..'PİST BAŞINA: '..string.format('%.1f',math.max(0,-d.ileri)/1852)..' mil'""")

adim("flare",
 "PİST ÜZERİNDESİNİZ. PALYE\n\n1. Daireyi pistin biraz ilerisine kaydırınız.\n2. Joysticki YAVAŞÇA geri çekerek alçalmayı yumuşatınız (palye). Düz uçuşa geçmeyiniz.\n3. Gazı tamamen kısınız.",
 "Palye. Levyeyi yavaşça geri çekiniz. Gazı tamamen kısınız.",
 [HUD], kosul=[[c_slow(U, 72), c_low(U, 4)]], enaz=2,
 ucus="""local h=DERS.yu(math.max(0,d.agl-2)*3.28,5)
 return 'PİSTTEN YÜKSEKLİK: '..tostring(h)..' feet  >  '..((h>40 and 'daireyi pistin biraz ilerisine kaydırınız') or (h>5 and 'joysticki yavaşça geri çekiniz, gazı kısınız') or 'teker temasını bekleyiniz')""")

adim("burun_havada",
 "TEKER TEMASI. BURNU HAVADA TUTUNUZ\n\nJoysticki hafif geride tutunuz. Havada kalan burun uçağı frenler. 13 dereceyi aşmayınız; kuyruk piste değebilir.\n\nHız 100'ün altına inene kadar tekerlek freni kullanmayınız.",
 "Teker teması. Burnu havada tutunuz. Hız yüze inene kadar bekleyiniz.",
 [AOA, HUD_HIZ], kosul=[[c_slow(U, 51.5), c_low(U, 4)]], enaz=1,
 ucus="""local a=DERS.yu(d.aoa,1)
 return 'BURUN AÇISI: '..tostring(a)..' derece  >  '..((a>13 and 'burnu hafifçe indiriniz, kuyruk piste değebilir') or (a<6 and 'joysticki hafif geride tutunuz') or 'UYGUN')..string.char(10)..'HIZ: '..tostring(DERS.yu(d.hiz,5))..' knot  >  100 olana kadar tekerlek freni yok'""")

adim("fren",
 "BURUN AŞAĞI. FREN\n\n1. Burnu yavaşça piste indiriniz.\n2. Hız frenini tam açınız: joystick 7 veya [LShift + B], basılı.\n3. Joysticki tamamen geri çekiniz.\n4. Tekerlek freni: [W], basılı.\n\nPist ortasını dümenle koruyunuz (joysticki sağa sola çeviriniz).",
 "Burnu yavaşça indiriniz. Hız frenini tam açınız. Levyeyi geri çekiniz ve tekerlek frenini uygulayınız. Pist ortasını koruyunuz.",
 [HIZFREN], kosul=[[c_slow(U, 15.4), c_low(U, 4)]], enaz=1,
 ucus="""local f=DERS.parca(d,182) local s='HIZ: '..tostring(DERS.yu(d.V*1.94384,5))..' knot'..string.char(10)
 if f then s=s..'HIZ FRENİ: '..((f>0.2 and 'AÇIK') or 'KAPALI  >  joystick 7, basılı tutunuz')..string.char(10) end
 local y=DERS.yu(d.yan,5) return s..'PİST ORTASI: '..((y>=10 and tostring(y)..' metre SAĞDASINIZ, hafifçe sola yönlendiriniz') or (y<=-10 and tostring(-y)..' metre SOLDASINIZ, hafifçe sağa yönlendiriniz') or 'UYGUN')""")

adim("pist_cik",
 "İNİŞ TAMAMLANDI. PİSTİ BOŞALTINIZ\n\n1. Burun tekerleği yönlendirmesini açınız: joystick 3 veya [S]. Ön cam göstergesinin sağındaki AR/NWS ışığı yeşil yanar; kutuyla işaretlidir.\n2. İlk SOL taksi yoluna dönünüz. Dönüş hızı yaklaşık 10 knot olmalıdır.\n3. Pisti tamamen terk edince [W] ile DURUNUZ.\n\nDurduğunuzda [BOŞLUK ÇUBUĞU]'na basınız. Uçağın durduğu kontrol edilecektir.",
 "Kartal Bir, başarılı bir iniş. Burun tekerleği yönlendirmesini açınız, üçüncü düğme. İlk sol taksi yolundan pisti boşaltınız ve durunuz. Durduğunuzda boşluk çubuğuna basınız.",
 [("PTR-AR-LVL-795", 0.07)], bosluk=True, kosul=[[c_slow(U, 1)]], enaz=3,
 hata="Uçak hareket hâlinde. Gazı tamamen kısınız ve [W] tuşunu basılı tutunuz.")

adim("degerlendirme",
 "UÇUŞ DEĞERLENDİRMESİ\n\nUçuşunuzda ölçülen değerler aşağıdadır. UYGUN yazmayan satır, bir sonraki denemenizde üzerinde duracağınız konudur." + BOS,
 "Uçuş değerlendirmeniz ekrandadır. Uygun yazmayan satırlar, bir sonraki denemede üzerinde duracağınız konulardır. İnceledikten sonra boşluk çubuğuna basınız.",
 bosluk=True, enaz=3, once=[a_group(6148), a_group(6294)],
 ucus="return DERS.sonuc()")

adim("son",
 "GÖREV TAMAMLANDI\n\nKartal 1, tepe dönüşü ile inişi tamamladınız. Tebrik ederim.\n\nBu hareket tekrarla öğrenilir. Yeniden uçmak için [LShift + R] tuşlarına basınız; brifing ekranında F10 > \"Doğrudan uçuşa geç\" seçeneği sizi doğrudan uçuşa götürür.\n\nPark etme ve motor kapatma adımları 4. derstedir. Dersi bitirmek için [ESC] tuşuna basınız.",
 "Kartal Bir, görev tamamlandı. Tepe dönüşü ile inişi başarıyla uyguladınız. Bu hareket tekrarla öğrenilir. Tebrik ederim. Öğretmen pilot, tamam.", enaz=0)
