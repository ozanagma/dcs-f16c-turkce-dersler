"""Derslerin ortak parcalari (5. dersten itibaren). Dil: ogretmen pilotun resmi brifingi, siz hitabi.
adim() alanlari: id, metin (ekran), ses (okunus), isaret (kokpitteki kutular) ve
  bosluk=True        : [BOSLUK] beklenir
  arg=[(no,min,max)] : kokpit anahtari bu aralikta olmadan gecilmez
  kosul=[[..],[..]]  : gecis kosullari (ic liste: hepsi, dis liste: biri)
  enaz=sn            : adimin en kisa suresi
  hata='..'          : yanlis konumda gosterilen duzeltme
  hedef='id', dal=[(bayrak,id)] : siradaki adim yerine baska adim
  canli=True         : metindeki {YAKIT} oyundan okunur
  ucus='lua'         : metnin altina her saniye yazilan canli degerler (araclar/ucus.lua)
  resim='ad.png'     : kaynak/resim altindaki sema, ekranin solunda gosterilir
  sure=sn            : yazi bu kadar kalir (verilmezse sonraki adima kadar)
  tus=[(cihaz, komut, min, max, arg, argmin, argmax)] : tusa basilinca 6000+10*adim+i bayragi acilir"""
from mizlib import *
U = 7039                       # oyuncunun ucagi
OFF = (-0.3, 0.3)
BOS = "\n\nHazır olduğunuzda [BOŞLUK ÇUBUĞU]'na basınız."
YAP = "\n\nTamamladığınızda [BOŞLUK ÇUBUĞU]'na basınız. Konum kontrol edilecektir."
OTO = "\n\nKonum doğrulandığında ders kendiliğinden ilerler."
HATA = "TEYİT EDİLEMEDİ: "
SES_HATA = "Teyit edilemedi. Ekrandaki açıklamayı inceleyiniz."

# kokpitte adi olmayan yerler: (ileri, yukari, sag, kutu)
YAKIT   = (0.65, -0.436, 0.364, 0.09)
ADI     = (0.683, -0.415, 0.0, 0.10)
ALTI    = (0.69, -0.32, 0.045, 0.09)
TEKER   = (0.59, -0.42, -0.316, 0.07)
HIZFREN = (0.507, -0.539, -0.432, 0.05)
DEVIR   = (0.695, -0.315, 0.279, 0.07)
HUD     = ("PTR-HUD-CENTER", 0.16)
HUD_HIZ = (0.742, 0.035, -0.055, 0.075)   # on cam gostergesi, sol olcek
HUD_YUK = (0.742, 0.035, 0.055, 0.075)    # on cam gostergesi, sag olcek
AOA     = ("PTR-AOA-LVL-794", 0.07)

def adimlar():
    S = []
    def adim(id, metin, ses, isaret=(), bosluk=False, arg=(), kosul=None, enaz=1, hata=None, once=(), mandal=None, hedef=None, dal=(), canli=False, ucus=None, resim=None, tus=(), sure=1000):
        S.append(dict(id=id, metin=metin, ses=ses, isaret=list(isaret), bosluk=bosluk, arg=list(arg), kosul=kosul, enaz=enaz, hata=hata, once=list(once), mandal=mandal, hedef=hedef, dal=list(dal), canli=canli, ucus=ucus, resim=resim, tus=list(tus), sure=sure))
    return S, adim
