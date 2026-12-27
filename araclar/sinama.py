"""4. dersi oyunsuz oynatir: tetikleyicileri DCS gibi saniyede bir degerlendirir.
  python3 araclar/sinama.py dersler/<ders>.miz"""
import sys, re, zipfile, os, json, ctypes, ctypes.util
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(KOK, 'araclar'), os.path.join(KOK, 'kaynak')]
from mizlib import parse
import ders04 as D
Sx = D.S; N = {s['id']: i for i, s in enumerate(Sx)}
z = zipfile.ZipFile(sys.argv[1]); assert z.testzip() is None
m = parse(z.read('mission').decode('utf8')); dic = z.read('l10n/DEFAULT/dictionary').decode('utf8')
dic = dict(re.findall(r'\["([^"]+)"\]\s*=\s*"((?:[^"\\]|\\.)*)"', dic, re.S)); res = z.read('l10n/DEFAULT/mapResource').decode()
T = m['"trig"']; un = lambda s: s[1:-1].replace('\\"', '"')
C = {int(k): compile(un(v)[len('return('):-1].strip(), k, 'eval') for k, v in T['"conditions"'].items()}
A = {int(k): [compile(a.strip(), k, 'eval') for a in re.findall(r'(?:[^;"]|"(?:[^"\\]|\\.)*")+', un(v)) if a.strip() and not a.strip().startswith('mission.trig')] for k, v in T['"actions"'].items()}
assert set(C) == set(A) == {int(k) for k in m['"trigrules"']}

class Oyun:
    def __init__(s, al, fr):
        s.t = 0; s.flag = {}; s.arg = {a: 0.9 for a in range(1000)}; s.zone = set(); s.v = 118; s.h = 1300; s.uarg = {}; s.dur = False
        s.hl = {}; s.txt = ''; s.bek = None; s.done = set(); s.uyari = []; s.cur = None; s.script = []; s.son = None
        s.arg.update({95: 0.6, 15: 0.05, 350: 0, 351: 0, 352: 0, 60: 0, 61: 0, 606: 0, 7: 0, 613: D.igne(al), 614: D.igne(fr)})
        s.env = dict(c_time_since_flag=lambda f, n: f in s.flag and s.t - s.flag[f] >= n, c_flag_is_true=lambda f: f in s.flag, c_flag_is_false=lambda f: f not in s.flag,
          c_argument_in_range=lambda a, lo, hi, _: lo <= s.arg[a] <= hi, c_unit_argument_in_range=lambda u, a, lo, hi: lo <= s.uarg.get(a, 0) <= hi, c_unit_in_zone=lambda u, zz: zz in s.zone,
          c_unit_speed_lower=lambda u, v: s.v < v, c_unit_altitude_lower_AGL=lambda u, h: s.h < h, true=True, false=False,
          getValueDictByKey=lambda k: dic[k], getValueResourceByKey=lambda k: re.search(r'\["%s"\] = "([^"]+)"' % k, res).group(1),
          a_out_text_delay=s.yaz, a_out_sound=s.cal, a_out_sound_stop=lambda: 0, a_set_flag=s.bayrak, a_clear_flag=lambda f: s.flag.pop(f, 0),
          c_start_wait_for_user=lambda f, b: setattr(s, 'bek', f), a_set_command=lambda c: setattr(s, 'dur', not s.dur), a_add_radio_item=lambda *a: 0, a_activate_group=lambda g: 0, a_show_route_gates_for_unit=lambda *a: 0,
          a_cockpit_highlight=lambda i, n, b, _: s.hl.__setitem__(i, n), a_cockpit_highlight_position=lambda i, *p: s.hl.__setitem__(i, p), a_cockpit_remove_highlight=lambda i: s.hl.pop(i), a_do_script=s.script.append)
        s.kos(1)
    def bayrak(s, f):
        s.flag[f] = s.t
        if 1000 <= f < 2000: s.cur = f - 1000
    def cal(s, f, d): z.getinfo('l10n/DEFAULT/' + f); s.son = f
    def yaz(s, t, sn, temiz, g):
        if temiz: s.txt = t
        else: s.uyari.append(t)
    def kos(s, n):
        for a in A[n]: eval(a, {}, s.env)
        s.done.add(n)
    def sn(s, n=1):
        for _ in range(n):
            s.t += 1
            for k in sorted(C):
                if k not in s.done and eval(C[k], {}, s.env): s.kos(k)
    def bosluk(s):
        if s.bek: s.flag[s.bek] = s.t; s.bek = None

con = json.load(open(KOK + '/araclar/pos.json'))['conn']
for s in Sx:
    for h in s['isaret']:
        n = h if isinstance(h, str) else h[0]
        assert not isinstance(n, str) or n in con, n
assert len(N) == len(Sx)
sesli = lambda a: f'l10n/DEFAULT/{a}.ogg' in z.namelist()   # kaydi olmayan adim sessizdir

def oyna(al, fr):
    """Dogru oynanis; anahtarli her adimda once YANLIS konum denenir. Gecilen adimlari dondurur."""
    o = Oyun(al, fr); yol = []; assert o.dur
    def yanlis(s):
        for a, lo, hi in s['arg']: o.arg[a] = 0.6 if hi < 0.6 else 0.0
    def dogru(s):
        for a, lo, hi in s['arg']: o.arg[a] = (max(lo, -1) + hi) / 2
    yap = {'altimetre_pneu': lambda: o.arg.update({61: 1}), 'altimetre_elect': lambda: o.arg.update({61: 0}), 'fren_ac': lambda: o.uarg.update({182: .7}), 'fren_kapat': lambda: o.uarg.update({182: 0}),
      'aoa': lambda: o.arg.update({15: .33}), 'tut': lambda: o.zone.add(166), 'suzulus': lambda: (o.zone.add(167), setattr(o, 'h', 60)), 'flare': lambda: (setattr(o, 'h', 2), setattr(o, 'v', 68)), 'burun_havada': lambda: setattr(o, 'v', 50),
      'fren': lambda: setattr(o, 'v', 12), 'pist_cik': lambda: setattr(o, 'v', 0), 'parka_git': lambda: o.arg.update({357: 0}), 'kanopi_ac': lambda: o.arg.update({606: 1})}
    for s in Sx:
        if not s['bosluk']: yanlis(s)
    while True:
        i = o.cur; s = Sx[i]; yol.append(s['id'])
        assert o.txt == dic[f'DictKey_ActionText_{20000 + i}'], i; assert len(o.hl) == len(s['isaret']), (s['id'], o.hl)
        assert not sesli(s['id']) or o.son == s['id'] + '.ogg', (s['id'], o.son)
        if N['takim'] > i: assert o.dur, s['id']
        elif s['id'] == 'takim': assert not o.dur
        if s['id'] == 'son': return o, yol
        u = len(o.uyari)
        if s['bosluk'] and s['arg']:
            yanlis(s); o.sn(5); o.bosluk(); o.sn(6); assert o.cur == i, ('yanlis konumda gecti', s['id']); assert len(o.uyari) == u + 1, ('uyari yok', s['id']); dogru(s); o.sn(3)
        elif s['arg'] or s['kosul'] or s['mandal']:
            if not s['bosluk']: o.sn(12); assert o.cur == i, ('yapmadan gecti', s['id']); o.sn(35); assert (len(o.uyari) == u + 1) == bool(s['hata']), s['id']
            dogru(s); yap.get(s['id'], lambda: 0)()
            if s['bosluk']: o.sn(4); assert o.cur == i; o.bosluk()
            o.sn(5)
        else: o.sn(20); assert o.cur == i, ('beklemeden gecti', s['id']); o.bosluk(); o.sn(2)
        assert o.cur != i, ('takildi', s['id'])

BES = {'bes_aft', 'bes_fwd', 'bes_norm', 'bes_geri'}
for ad, al, fr, bek in (('dengeli', 1500, 1600, {'bes_norm'}), ('arka agir', 1700, 1200, {'bes_aft', 'bes_geri'}), ('on agir', 1100, 1600, {'bes_fwd', 'bes_geri'}), ('gosterge sifir', 0, 0, {'bes_norm'})):
    o, yol = oyna(al, fr); assert set(yol) & BES == bek, (ad, set(yol) & BES)
    print(f'{ad}: {len(yol)} adim sonuna kadar oynandi, motor besleme adimlari {sorted(bek)}')
for al in range(0, 4001, 50):          # ayrimin siniri: 350 libre ve ustu her zaman, 250'nin alti hic
    for fr in range(0, 4001, 50):
        o = type('o', (), dict(arg={613: D.igne(al), 614: D.igne(fr)}))
        g = lambda K: any(all(lo <= o.arg[c[1]['argument']] <= hi for c in x for lo, hi in [(c[1]['_min'], c[1]['_max'])]) for x in K)
        a, f = g(D.YARDIMCI[0][2]), g(D.YARDIMCI[1][2]); assert not (a and f)
        if max(al, fr) >= 350: assert (a or al - fr < 350) and (f or fr - al < 350), (al, fr)
        assert not (a and al - fr < 250) and not (f and fr - al < 250), (al, fr)
print('denge ayrimi: 250 libreden az fark dengeli, 350 ve uzeri dengesiz')

o = Oyun(1500, 1600); gec = 0
while Sx[o.cur]['id'] != 'son':
    i = o.cur; o.sn(2)
    if o.cur != i: continue            # anahtar zaten dogru konumda, adim kendiliginden gecti
    o.flag[950] = o.t; o.sn(1); assert o.cur != i, ('F10 gecmedi', Sx[i]['id']); assert 950 not in o.flag; gec += 1
print('F10 ile gecis tamam,', gec, 'adim')

# canli yakit betigi: gercek Lua ile
yol = ctypes.util.find_library('lua5.4') or ctypes.util.find_library('lua5.1')
if not yol: print('Lua kitapligi yok, canli yakit betigi calistirilmadi')
else:
    L = ctypes.CDLL(yol); vp = ctypes.c_void_p; L.luaL_newstate.restype = vp; L.lua_tolstring.restype = ctypes.c_char_p; L.lua_tolstring.argtypes = [vp, ctypes.c_int, vp]
    l = vp(L.luaL_newstate()); L.luaL_openlibs(l); L.luaL_loadstring.argtypes = [vp, ctypes.c_char_p]; L.lua_pcallk.argtypes = [vp, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_ssize_t, vp]
    def lua(k):
        assert L.luaL_loadstring(l, k.encode()) == 0 and L.lua_pcallk(l, 0, 1, 0, 0, None) == 0, L.lua_tolstring(l, -1, None)
        return (L.lua_tolstring(l, -1, None) or b'').decode()
    o = Oyun(1500, 1600); o.sn(5); o.bosluk(); o.sn(1); assert Sx[o.cur]['id'] == 'yakit_oku' and len(o.script) == 1
    lua("""flags={} yakit=0.6157 cikti={} FN=nil
      trigger={misc={getUserFlag=function(n) return flags[n] or 0 end},action={outText=function(t,s,c) assert(c==true) cikti[#cikti+1]=t end}}
      world={getPlayer=function() return {getFuel=function() return yakit end,getDesc=function() return {fuelMassMax=3249} end} end}
      timer={getTime=function() return 10 end,scheduleFunction=function(f,a,t) FN=f end}""")
    lua(o.script[0])
    ilk = lua("assert(FN(nil,11)==12) assert(FN(nil,12)==13) assert(#cikti==1) return cikti[1]"); iki = lua("yakit=0.3211 FN(nil,13) assert(#cikti==2) return cikti[2]")
    lua(f"flags['{1000 + N['yakit_sec']}']=1 assert(FN(nil,14)==nil) assert(#cikti==2)")
    satir = lambda t: next(x for x in t.split('\n') if 'YAKITINIZ' in x); print('canli yakit:', satir(ilk), '->', satir(iki)); assert '{' not in ilk and '|' not in ilk
g = max((len(v), k) for k, v in dic.items() if k.startswith('DictKey_ActionText_2')); print('sesli adim', sum(sesli(s['id']) for s in Sx), '/', len(Sx), '; en uzun metin', g[0], 'karakter; en uzun ses metni', max(len(s['ses'].split()) for s in Sx), 'kelime')
