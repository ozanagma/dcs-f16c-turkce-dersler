# DCS F-16C Türkçe Dersler

DCS World F-16C eğitim görevlerinin adım adım, Türkçe sürümleri. Uçağı yeni öğrenenler için, öğretmen pilotun verdiği bir brifing diliyle hazırlanıyor:

- Her adımda tek bir iş var.
- Yapılacak yer kokpitte işaret kutusuyla gösterilir, metin de nerede olduğunu anlatır.
- Anahtarın konumu okunabiliyorsa kontrol edilir. Yanlışsa ders ilerlemez ve ne yapılacağını yazar.
- Yakıt gibi değişen değerler oyundan canlı okunur. Yakıt dengesizse ders bunu fark eder ve düzelttirir.
- Uçuş sırasında hız, yükseklik, yatış ve pist hattından sapma ekranda canlı yazılır, gereken düzeltme söylenir. Zor hareketlerden önce uçak havada sabitlenir ve hareket şemayla anlatılır (5. dersten itibaren).
- Uçak, oyunun kendi Türk Hava Kuvvetleri 191. Filo kaplamasıyla başlar.
- Her adımı öğretmen pilot Türkçe okur. Ses yapaydır, gerçek bir kişiye ait değildir.
- Takılan adım telsiz menüsü > F10 > "Bu adımı geç" ile geçilir.

## Dersler

| Ders | Dosya | Durum |
|---|---|---|
| 4. Düz Yaklaşma ile İniş | `dersler/04 - Düz Yaklaşma ile İniş.miz` | Sesli sürüm hazır. Oyun dışında simüle edildi, bu sürüm oyunda henüz denenmedi |
| 5. Tepe Dönüşü ile İniş | `dersler/05 - Tepe Dönüşü ile İniş.miz` | Sesli sürüm hazır. Oyunda inişe kadar uçuldu |
| 6. Ön Panel Kontrolleri | `dersler/06 - Ön Panel Kontrolleri.miz` | Sesli sürüm hazır. Oyunda görev sonuna kadar tamamlandı; sondaki isteğe bağlı serbest uçuş yalnızca simüle edildi |

## Kurulum

`dersler/` içindeki `.miz` dosyasını `Saved Games/DCS/Missions/` altına kopyala ve oyunda Görev (Mission) menüsünden aç. F-16C modülü ve Kafkasya haritası gerekir.

Metinlerdeki joystick düğme numaraları Logitech Extreme 3D Pro'daki kişisel atamalara göredir. Klavye tuşları DCS'in varsayılanlarıdır.

## Dersi değiştirmek

Adımların metni, okunuşu, işaretleri ve kontrolleri `kaynak/ders04.py` içindedir. Değiştirdikten sonra görevi yeniden üret ve sına:

```bash
python3 araclar/uret.py "dersler/04 - Düz Yaklaşma ile İniş.miz" /tmp/yeni.miz ders04
python3 araclar/sinama.py /tmp/yeni.miz
```

5. ders için modül adı `ders05`, sınama `araclar/sinama05.py`'dir. Bu sınama paterni basit bir uçuş modeliyle uçurur ve canlı yönlendirme betiklerini gerçek Lua ile çalıştırır (`liblua5.4` gerekir). Şemaları `araclar/resim05.py` çizer (Pillow gerekir), canlı yönlendirmenin kodu `araclar/ucus.lua` içindedir.

6. ders için modül adı `ders06`, sınama `araclar/sinama06.py`'dir. Bu ders düğmeye basılıp basılmadığına değil, küçük ekranda (DED) doğru sayfanın veya değerin görünüp görünmediğine bakar (`c_yazi`, DCS'in `c_indication_txt_equal_to` koşulu). Oyun ekran yazısını vermezse düğme basışı kontrol edilir. Ders bitince hangi yolun çalıştığı `dcs.log` dosyasına `DERS06` satırıyla yazılır. Şemaları `araclar/resim06.py` çizer.

## Seslendirmek

Okunacak metinler `kaynak/ders04.py` içindeki adımların ikinci metnidir. Öğretmen pilotun sesi [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) (Apache-2.0) ile bir tariften üretilmiş yapay sestir. Her derste aynı ses çıksın diye `kaynak/ogretmen_sesi.flac` referans alınır:

```bash
python araclar/seslendir.py ders04
```

Yalnızca metni değişen adımlar yeniden okunur. Beğenilmeyen bir adım adıyla yeniden okutulur, örneğin `python araclar/seslendir.py ders04 motor`. Model `~/.cache/dcs-ders-ses/model` klasöründe aranır, `voxcpm` paketi ve 8 GB bellekli bir NVIDIA ekran kartı gerekir.

Kendi sesinle okumak istersen kayıt aracı metinleri sırayla gösterir, kaydeder ve dinletir:

```bash
python3 araclar/kaydet.py ders04
```

İki araç da sesleri `ses/04` klasörüne yazar. Derse şöyle eklenir:

```bash
python3 araclar/uret.py "dersler/04 - Düz Yaklaşma ile İniş.miz" /tmp/yeni.miz ders04 ses/04
```

Sesi olmayan adımlar sessiz kalır. Araçlar Linux içindir: Python, numpy ve GStreamer, kayıt için ayrıca PipeWire (`pw-record`) gerekir.

## Kaynak ve lisans

Görevler Eagle Dynamics'in DCS World ile gelen F-16C eğitim görevlerinden türetildi; görevin kendisi, resimleri ve orijinal içeriği Eagle Dynamics'e aittir.
