"""Dersi kendi sesinle okumak icin kayit araci.
  python3 araclar/kaydet.py ders04           okunmamis metinleri sirayla kaydeder (kaldigi yerden surer)
  python3 araclar/kaydet.py ders04 motor     yalnizca verilen adimi yeniden kaydeder
  python3 araclar/kaydet.py ders04 --liste   okunacak metinleri ve kayit durumunu gosterir
Ham kayit kayit/<no>/<adim>.wav, derse giren ses ses/<no>/<adim>.ogg dosyasina yazilir."""
import sys, os, json, wave, signal, subprocess, tempfile, importlib, time
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(KOK, 'araclar'), os.path.join(KOK, 'kaynak')]
HIZ = 48000

def isle(wav, ogg):
    """Bas-son sessizligi keser, ugultuyu suzer, ses duzeyini oyunun sesleriyle esitler (-16 dB) ve ogg yazar."""
    with wave.open(wav) as w:
        assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (HIZ, 1, 2), 'beklenmeyen kayit bicimi'
        x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768
    if len(x) < HIZ // 2: return 'Kayıt çok kısa.'
    f = np.fft.rfftfreq(len(x), 1 / HIZ); x = np.fft.irfft(np.fft.rfft(x) * np.clip((f - 60) / 40, 0, 1), len(x))   # 60-100 Hz alti
    n = HIZ // 50; r = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); taban = np.percentile(r, 10)
    ses = np.where(r > min(max(taban * 4, 10 ** (-55 / 20)), max(np.percentile(r, 90) / 4, 10 ** (-55 / 20))))[0]
    if len(ses) < 15: return 'Ses duyulmadı. Mikrofonu ve ses düzeyini kontrol et.'
    ham = 20 * np.log10(np.sqrt((r[ses] ** 2).mean())); tepe = abs(x).max()
    x = x[max(0, ses[0] * n - HIZ // 6): (ses[-1] + 1) * n + HIZ // 4]
    x = x * 10 ** ((-16 - ham) / 20); x = np.where(abs(x) > 0.7, np.sign(x) * (0.7 + 0.28 * np.tanh((abs(x) - 0.7) / 0.28)), x)   # tepeleri yumusat
    g = HIZ // 100; x[:g] *= np.linspace(0, 1, g); x[-g:] *= np.linspace(1, 0, g)
    os.makedirs(os.path.dirname(ogg), exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        t = os.path.join(d, 'x.wav')
        with wave.open(t, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(HIZ); w.writeframes((x * 32767).astype('<i2').tobytes())
        subprocess.run(['gst-launch-1.0', '-q', 'filesrc', 'location=' + t, '!', 'wavparse', '!', 'audioconvert', '!', 'vorbisenc', 'quality=0.5', '!', 'oggmux', '!', 'filesink', 'location=' + ogg], check=True)
    return ('Uyarı: kayıtta patlama var, mikrofondan biraz uzaklaş. ' if tepe > 0.99 else 'Uyarı: kayıt çok kısık, mikrofona yaklaş. ' if ham < -45 else '') + f'{len(x) / HIZ:.1f} sn'

def kaydet(wav):
    os.makedirs(os.path.dirname(wav), exist_ok=True)
    p = subprocess.Popen(['pw-record', '--rate', str(HIZ), '--channels', '1', '--format', 's16', wav], start_new_session=True)
    try:
        time.sleep(0.3)
        if p.poll() is not None: return False
        input('   ● KAYIT SÜRÜYOR. Bitince Enter: ')
    finally:
        if p.poll() is None: p.send_signal(signal.SIGINT)
        p.wait(5)
    return True

def ana():
    if len(sys.argv) < 2: sys.exit(__doc__)
    modul = sys.argv[1]; no = modul[-2:]; D = importlib.import_module(modul)
    metinler = [(s['id'], s['metin'].split('\n')[0], s['ses']) for s in D.S] + [('hata', 'Yanlış konum uyarısı (birçok adımda çalar)', D.SES_HATA)]
    wav = lambda a: os.path.join(KOK, 'kayit', no, a + '.wav'); ogg = lambda a: os.path.join(KOK, 'ses', no, a + '.ogg')
    kayitli = os.path.join(KOK, 'ses', no, 'metinler.json'); eski = json.load(open(kayitli)) if os.path.exists(kayitli) else {}
    tamam = lambda a, m: os.path.exists(ogg(a)) and eski.get(a) == m           # metin degistiyse yeniden okunur
    if '--liste' in sys.argv:
        for i, (a, b, m) in enumerate(metinler, 1): print(f'{"✓" if tamam(a, m) else "·"} {i:2d}. {a}: {m}')
        return
    adlar = [a for a in sys.argv[2:] if not a.startswith('--')]
    secilen = [x for x in metinler if x[0] in adlar] if adlar else [x for x in metinler if not tamam(x[0], x[2])]
    if not secilen: print('Okunacak metin kalmadı.' if not adlar else 'Bu adla bir adım yok; --liste ile adlara bak.'); return
    print(f'{len(secilen)} metin okunacak. İstediğin yerde q ile çık, sonra kaldığın yerden sürer.')
    for a, b, m in secilen:
        print('\n' + '─' * 70 + f'\n{[x[0] for x in metinler].index(a) + 1}/{len(metinler)}  {b}\n\n   {m}\n')
        c = input('   Enter: kaydı başlat   a: atla   q: çık  > ').strip().lower()
        while True:
            if c == 'q': return
            if c == 'a': break
            if not kaydet(wav(a)): sys.exit('Kayıt başlamadı: mikrofon bulunamadı.')
            sonuc = isle(wav(a), ogg(a)); print('   ' + sonuc)
            if os.path.exists(ogg(a)) and (sonuc.endswith('sn')):
                subprocess.run(['pw-play', ogg(a)] if '--dinletme' not in sys.argv else ['true'])
                c = input('   Enter: kabul et   t: yeniden kaydet   q: kabul et ve çık  > ').strip().lower()
                if c != 't':
                    eski[a] = m; json.dump(eski, open(kayitli, 'w'), ensure_ascii=False, indent=1)
                    if c == 'q': return
                    break
            else: c = input('   Enter: yeniden kaydet   a: atla   q: çık  > ').strip().lower()
    print('\nBitti. Kaydedilen:', sum(tamam(a, m) for a, _, m in metinler), '/', len(metinler))

if __name__ == '__main__':
    try: ana()
    except (KeyboardInterrupt, EOFError): print('\nÇıkıldı. Kabul edilen kayıtlar duruyor.')
