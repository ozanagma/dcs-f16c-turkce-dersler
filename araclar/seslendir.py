"""Ders adimlarini Turkce seslendirir: metin -> wav -> ogg (48 kHz mono). Degismeyen metin yeniden uretilmez.
  python3 araclar/seslendir.py <dersNN> <ses klasoru>
Gerekenler: pip install piper-tts==1.9.2, gst-launch-1.0 ve rhasspy/piper-voices deposundan tr_TR-dfki-medium.onnx + .onnx.json.
Modelin yolu PIPER_MODEL ortam degiskeninden okunur."""
import sys, os, json, wave, hashlib, subprocess, warnings, importlib
from concurrent.futures import ProcessPoolExecutor
warnings.simplefilter('ignore')
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(S, 'kaynak'))
AYAR = dict(length_scale=1.08, sentence_silence=0.35)
OKUNUS = [('oysticki ', 'oystiği '), ('oystick', 'oystik'), ('Joy', 'Coy'), ('joy', 'coy'), ('aster arm', 'astır arm')]
def oku(m):
    for a, b in OKUNUS: m = m.replace(a, b)
    return m
_v = None
def yukle():
    global _v
    os.environ['OMP_NUM_THREADS'] = '2'
    from piper_tts import PiperVoice
    _v = PiperVoice.load(os.environ['PIPER_MODEL'])
def uret(x):
    ad, metin, hedef = x
    from piper_tts import SynthesisConfig
    wav = hedef[:-4] + '.wav'
    with wave.open(wav, 'wb') as w: _v.synthesize_wav(metin, w, syn_config=SynthesisConfig(**AYAR))
    with wave.open(wav) as w: sn = w.getnframes() / w.getframerate()
    subprocess.run(['gst-launch-1.0', '-q', 'filesrc', 'location=' + wav, '!', 'wavparse', '!', 'audioconvert', '!', 'audioresample', 'quality=10', '!',
                    'audio/x-raw,rate=48000,channels=1', '!', 'vorbisenc', 'quality=0.5', '!', 'oggmux', '!', 'filesink', 'location=' + hedef], check=True)
    os.remove(wav)
    return ad, round(sn, 1)
if __name__ == '__main__':
    D = importlib.import_module(sys.argv[1]); cikis = sys.argv[2]; os.makedirs(cikis, exist_ok=True)
    kayit = os.path.join(cikis, 'ozet.json'); eski = json.load(open(kayit)) if os.path.exists(kayit) else {}
    isler = []; yeni = {}
    for ad, metin in [(s['id'], oku(s['ses'])) for s in D.S] + [('hata', oku(D.SES_HATA))]:
        h = hashlib.sha256((metin + json.dumps(AYAR)).encode()).hexdigest(); hedef = os.path.join(cikis, ad + '.ogg')
        yeni[ad] = [h, eski.get(ad, [0, 0])[1]]
        if eski.get(ad, [0])[0] != h or not os.path.exists(hedef): isler.append((ad, metin, hedef))
    with ProcessPoolExecutor(6, initializer=yukle) as p:
        for ad, sn in p.map(uret, isler): yeni[ad][1] = sn
    json.dump(yeni, open(kayit, 'w')); print('uretilen', len(isler), 'toplam sure', round(sum(v[1] for v in yeni.values())), 'sn')
