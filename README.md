# DCS F-16C Türkçe Dersler

DCS World F-16C eğitim görevlerinin adım adım, Türkçe yazılı ve Türkçe sesli sürümleri. Uçağı yeni öğrenenler için hazırlanıyor:

- Her adımda tek bir iş var.
- Yapılacak yer kokpitte işaret kutusuyla gösterilir, metin de nerede olduğunu anlatır.
- Anahtarın konumu okunabiliyorsa kontrol edilir. Yanlışsa ders ilerlemez ve ne yapılacağını yazar.
- Takılan adım telsiz menüsü > F10 > "Bu adımı geç" ile geçilir.

## Dersler

| Ders | Dosya | Durum |
|---|---|---|
| 4. Düz Yaklaşma ile İniş | `dersler/04 - Düz Yaklaşma ile İniş.miz` | Oyun dışında simüle edildi, oyunda henüz denenmedi |

## Kurulum

`dersler/` içindeki `.miz` dosyasını `Saved Games/DCS/Missions/` altına kopyala ve oyunda Görev (Mission) menüsünden aç. F-16C modülü ve Kafkasya haritası gerekir.

Metinlerdeki joystick düğme numaraları Logitech Extreme 3D Pro'daki kişisel atamalara göredir. Klavye tuşları DCS'in varsayılanlarıdır.

## Dersi değiştirmek

Adımların metni, okunuşu, işaretleri ve kontrolleri `kaynak/ders04.py` içindedir. Değiştirdikten sonra görevi yeniden üret ve sına:

```bash
python3 araclar/uret.py "dersler/04 - Düz Yaklaşma ile İniş.miz" /tmp/yeni.miz ders04
python3 araclar/sinama.py /tmp/yeni.miz
```

Okunan metin değiştiyse önce `araclar/seslendir.py` ile sesler üretilir ve ses klasörü `uret.py`'ye dördüncü değer olarak verilir.

## Kaynak ve lisans

Görevler Eagle Dynamics'in DCS World ile gelen F-16C eğitim görevlerinden türetildi; görevin kendisi, resimleri ve orijinal içeriği Eagle Dynamics'e aittir. Türkçe ses, [Piper](https://github.com/OHF-voice/piper1-gpl) ve `tr_TR-dfki-medium` modeliyle üretildi; model [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) lisanslıdır ve ticari kullanıma izin vermez.
