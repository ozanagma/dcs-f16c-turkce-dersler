"""Ders metinlerini VoxCPM2 ile Turkce erkek sesiyle okutur (yapay ses; tariften uretildi, gercek bir kisinin sesi degildir).
  ~/.cache/dcs-ders-ses/venv/bin/python araclar/seslendir.py ders04            degisen metinleri okutur: ses/04/*.ogg
  ~/.cache/dcs-ders-ses/venv/bin/python araclar/seslendir.py ders04 motor epu  yalnizca verilen adimlari yeniden okutur
Model: ~/.cache/dcs-ders-ses/model (openbmb/VoxCPM2, Apache-2.0). DCS kapaliyken calistirilir, 8 GB ekran karti ister.
Butun derslerde ayni ses icin referans kaynak/ogretmen_sesi.flac kullanilir."""
import sys, os, json, wave, time, warnings, importlib
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore'); os.environ.setdefault('HF_HUB_OFFLINE', '1'); os.environ.setdefault('PYTORCH_ALLOC_CONF', 'expandable_segments:True')
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(KOK, 'araclar'), os.path.join(KOK, 'kaynak')]
from kaydet import isle, HIZ
MODEL = os.path.expanduser('~/.cache/dcs-ders-ses/model')
REFERANS = os.path.join(KOK, 'kaynak', 'ogretmen_sesi.flac')      # "olgun, sakin, tok sesli ogretmen pilot" tarifiyle uretildi
REFERANS_METIN = ('Kartal Bir, burası öğretmen pilot. Bugünkü göreviniz, uçağı düz yaklaşma ile Gudauta meydanına indirmektir. '
                  'Gazı azaltınız ve iniş takımını indiriniz. Üç yeşil ışığı teyit ediniz.')

def yukle():
    import torch
    if not hasattr(torch.jit, 'script'): torch.jit.script = lambda f: f   # yeni PyTorch'ta kaldirildi; voxcpm yalnizca hizlandirma icin kullaniyor
    from voxcpm import VoxCPM
    return VoxCPM.from_pretrained(MODEL, load_denoiser=False, optimize=False)

def olc(x, metin):
    """Konusma hizi (harf/sn, duraklamalar haric), ses perdesi ve cumle sayisina gore duraklama; uygunsuzsa nedeni.
    Model bazen son heceyi bitirmeden durur: konusma kaydin son 40 ms'sine kadar suruyorsa sonu kesiktir."""
    import librosa
    n = HIZ // 50; r = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); dolu = r > 0.08 * np.percentile(r, 90)
    ses = np.where(dolu)[0]; ic = dolu[ses[0]:ses[-1] + 1]; hiz = sum(c.isalpha() for c in metin) / (ic.sum() * 0.02)
    bos, uzun, k = 0, 0.0, 0
    for v in ic:
        k = 0 if v else k + 1
        if k == 10: bos += 1
        uzun = max(uzun, k * 0.02)
    f0 = float(np.nanmedian(librosa.pyin(librosa.resample(x, orig_sr=HIZ, target_sr=16000), fmin=60, fmax=300, sr=16000, frame_length=1024)[0]))
    cumle = sum(metin.count(c) for c in '.?!')
    neden = ('hiz ' if not 10 <= hiz <= 24 else '') + ('perde ' if not 95 <= f0 <= 165 else '') + ('uzun-bosluk ' if uzun > 1.6 else '') + ('cumle-eksik ' if bos < cumle - 1 else '') + ('sonu-kesik ' if ses[-1] >= len(r) - 2 else '')
    return dict(sn=round(len(x) / HIZ, 1), hiz=round(float(hiz), 1), perde=round(f0), bosluk=round(uzun, 2), duraklama=bos, cumle=cumle, neden=neden.strip())

def ana():
    if len(sys.argv) < 2: sys.exit(__doc__)
    modul = sys.argv[1]; no = modul[-2:]; D = importlib.import_module(modul); dizin = os.path.join(KOK, 'ses', no); os.makedirs(dizin, exist_ok=True)
    metinler = [(s['id'], s['ses']) for s in D.S] + [('hata', D.SES_HATA)]
    kayitli = os.path.join(dizin, 'metinler.json'); eski = json.load(open(kayitli)) if os.path.exists(kayitli) else {}
    isler = [x for x in metinler if (x[0] in sys.argv[2:] if sys.argv[2:] else eski.get(x[0]) != x[1] or not os.path.exists(os.path.join(dizin, x[0] + '.ogg')))]
    if not isler: print('Okunacak yeni metin yok.'); return
    import torch
    model = yukle(); sr = model.tts_model.sample_rate; assert sr == HIZ, sr
    havuz = ThreadPoolExecutor(4); t0 = time.time(); olcum_yolu = os.path.join(dizin, 'olcum.json'); olcum = json.load(open(olcum_yolu)) if os.path.exists(olcum_yolu) else {}
    def uret(ad, metin, tohum):
        torch.manual_seed(tohum)
        x = np.asarray(model.generate(text=metin, reference_wav_path=REFERANS, prompt_wav_path=REFERANS, prompt_text=REFERANS_METIN, cfg_value=2.0, inference_timesteps=10), dtype=np.float32)
        x = x / max(1.0, abs(x).max() / 0.95); return x, havuz.submit(olc, x, metin)
    def yaz(ad, m, x, o):
        wav = os.path.join(dizin, ad + '.wav')
        with wave.open(wav, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(HIZ); w.writeframes((x * 32767).astype('<i2').tobytes())
        s = isle(wav, wav[:-4] + '.ogg'); assert s.endswith('sn'), (ad, s); os.remove(wav); eski[ad] = m; olcum[ad] = o
        json.dump({a: eski[a] for a, _ in metinler if a in eski}, open(kayitli, 'w'), ensure_ascii=False, indent=1)
        json.dump(olcum, open(olcum_yolu, 'w'), indent=1)
    kalan = [(ad, m, 7 if not sys.argv[2:] else int(time.time()) % 10000) for ad, m in isler]; en_iyi = {}
    for tur in range(4):
        sonuc = kalan; kalan = []
        for ad, m, t in sonuc:
            x, f = uret(ad, m, t); o = f.result(); puan = len(o['neden'].split())
            if ad not in en_iyi or puan < en_iyi[ad][0]: en_iyi[ad] = (puan, x, o); yaz(ad, m, x, o)      # biten kayit hemen yazilir
            if en_iyi[ad][0]: kalan.append((ad, m, t + 1))
        print(f'tur {tur + 1}: {len(sonuc)} okundu, {len(kalan)} yeniden denenecek ({time.time() - t0:.0f} sn)', flush=True)
        if not kalan: break
    for ad, m, t in kalan: print('dinlenmeli:', ad, en_iyi[ad][2])
    print('bitti:', len(isler), 'metin; toplam', round(sum(o['sn'] for o in olcum.values())), 'sn ses')

if __name__ == '__main__': ana()
