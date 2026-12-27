# DCS F-16C Türkçe Dersler

DCS World F-16C eğitim görevlerinin adım adım, Türkçe sürümleri. Uçağı yeni öğrenenler için, öğretmen pilotun verdiği bir brifing diliyle hazırlanıyor:

- Her adımda tek bir iş var.
- Yapılacak yer kokpitte işaret kutusuyla gösterilir, metin de nerede olduğunu anlatır.
- Anahtarın konumu okunabiliyorsa kontrol edilir. Yanlışsa ders ilerlemez ve ne yapılacağını yazar.
- Yakıt gibi değişen değerler oyundan canlı okunur. Yakıt dengesizse ders bunu fark eder ve düzelttirir.
- Uçak, oyunun kendi Türk Hava Kuvvetleri 191. Filo kaplamasıyla başlar.
- Takılan adım telsiz menüsü > F10 > "Bu adımı geç" ile geçilir.

## Dersler

| Ders | Dosya | Durum |
|---|---|---|
| 4. Düz Yaklaşma ile İniş | `dersler/04 - Düz Yaklaşma ile İniş.miz` | Yazılı sürüm hazır, seslendirme bekleniyor. Oyun dışında simüle edildi, bu sürüm oyunda henüz denenmedi |

## Kurulum

`dersler/` içindeki `.miz` dosyasını `Saved Games/DCS/Missions/` altına kopyala ve oyunda Görev (Mission) menüsünden aç. F-16C modülü ve Kafkasya haritası gerekir.

Metinlerdeki joystick düğme numaraları Logitech Extreme 3D Pro'daki kişisel atamalara göredir. Klavye tuşları DCS'in varsayılanlarıdır.

## Dersi değiştirmek

Adımların metni, okunuşu, işaretleri ve kontrolleri `kaynak/ders04.py` içindedir. Değiştirdikten sonra görevi yeniden üret ve sına:

```bash
python3 araclar/uret.py "dersler/04 - Düz Yaklaşma ile İniş.miz" /tmp/yeni.miz ders04
python3 araclar/sinama.py /tmp/yeni.miz
```

## Seslendirmek

Okunacak metinler `kaynak/ders04.py` içindeki adımların ikinci metnidir. Kayıt aracı metinleri sırayla gösterir, kaydeder, dinletir ve ses düzeyini eşitler:

```bash
python3 araclar/kaydet.py ders04
```

İstenen yerde `q` ile çıkılır, sonra kaldığı yerden sürer. Kayıtlar `ses/04` klasörüne yazılır ve derse şöyle eklenir:

```bash
python3 araclar/uret.py "dersler/04 - Düz Yaklaşma ile İniş.miz" /tmp/yeni.miz ders04 ses/04
```

Kaydı olmayan adımlar sessiz kalır. Araçlar Linux içindir: Python, numpy, PipeWire (`pw-record`) ve GStreamer gerekir.

## Kaynak ve lisans

Görevler Eagle Dynamics'in DCS World ile gelen F-16C eğitim görevlerinden türetildi; görevin kendisi, resimleri ve orijinal içeriği Eagle Dynamics'e aittir.
