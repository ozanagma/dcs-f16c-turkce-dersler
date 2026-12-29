"""Dersi oyunsuz oynatan motor: tetikleyicileri DCS gibi saniyede bir degerlendirir, gorev betiklerini gercek Lua ile calistirir,
ucagi basit bir ucus modeliyle ucurur. sinama05.py ve sonrasi kullanir."""
import re, zipfile, math, ctypes, ctypes.util
from mizlib import parse

class Lua:
    """Gorev betigi ortami: world, trigger, timer, atmosphere, land taklitleri."""
    def __init__(s):
        yol = ctypes.util.find_library('lua5.4') or 'liblua5.4.so.0'; L = s.L = ctypes.CDLL(yol); vp = ctypes.c_void_p
        L.luaL_newstate.restype = vp; L.lua_tolstring.restype = ctypes.c_char_p; L.lua_tolstring.argtypes = [vp, ctypes.c_int, vp]; L.luaL_openlibs.argtypes = [vp]
        L.luaL_loadstring.argtypes = [vp, ctypes.c_char_p]; L.lua_pcallk.argtypes = [vp, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_ssize_t, vp]; L.lua_settop.argtypes = [vp, ctypes.c_int]; L.lua_close.argtypes = [vp]
        s.l = vp(L.luaL_newstate()); L.luaL_openlibs(s.l)
        s('''math.atan2=math.atan NOW=0 Q={} FL={} YENI={} OUT={} LOG={} ST=nil YAKIT=0.6
          timer={getTime=function() return NOW end,scheduleFunction=function(f,a,t) Q[#Q+1]={f,a,t} return #Q end}
          trigger={misc={getUserFlag=function(n) return FL[tostring(n)] or 0 end},action={setUserFlag=function(n,v) local a=(v==false or v==0) FL[tostring(n)]=(a and 0) or 1 YENI[#YENI+1]=((a and '-') or '')..tostring(n) end,outText=function(t,sn,c) assert(type(t)=='string' and c==true) OUT[#OUT+1]=t end}}
          env={info=function(t) LOG[#LOG+1]=t end}
          land={getHeight=function(p) return 21 end}
          atmosphere={getTemperatureAndPressure=function(p) local T=293.15-0.0065*p.y return T,101728*(T/293.15)^5.2559 end}
          local U={getPosition=function() return ST.pos end,getVelocity=function() return ST.v end,inAir=function() return ST.hava end,getDrawArgumentValue=function(_,n) return ST.arg[n] or 0 end,getFuel=function() return YAKIT end,getDesc=function() return {fuelMassMax=3249} end}
          world={getPlayer=function() return ST and U or nil end}
          function KOS(t) NOW=t local i=1 while i<=#Q do local e=Q[i] if e[3]<=t+1e-6 then local r=e[1](e[2],e[3]) if type(r)=='number' then assert(r>e[3]) e[3]=r else table.remove(Q,i) i=i-1 end end i=i+1 end end''')
    def __call__(s, k):
        if s.L.luaL_loadstring(s.l, k.encode()) or s.L.lua_pcallk(s.l, 0, 1, 0, 0, None): raise RuntimeError(s.L.lua_tolstring(s.l, -1, None).decode())
        r = (s.L.lua_tolstring(s.l, -1, None) or b'').decode(); s.L.lua_settop(s.l, 0); return r

class Ucak:
    """Nokta kutle modeli. Dunya: x kuzey, z dogu, y yukari (metre). yatis: sag pozitif (derece)."""
    def __init__(s, x, z, y, yon, v): s.x, s.z, s.y, s.yon, s.v = x, z, y, yon, v; s.yatis = 0; s.alc = 0; s.takim = 0; s.takim_kol = 0; s.fren = 0; s.yerde = False; s.vs = 0
    @property
    def aoa(s): return 2.0 if s.yerde else 11.3 * (77 / max(s.v, 45)) ** 2 / max(math.cos(math.radians(s.yatis)), .3) ** (.9 if s.v > 100 else .5)
    def adim(s, dt):
        s.takim += max(-dt / 7, min(dt / 7, s.takim_kol - s.takim))
        w = 0 if s.yerde else 9.81 * math.tan(math.radians(max(-80, min(80, s.yatis)))) / max(s.v, 30)
        s.yon = (s.yon + math.degrees(w) * dt) % 360; g, h = math.radians(s.alc), math.radians(s.yon)
        s.x += s.v * math.cos(g) * math.cos(h) * dt; s.z += s.v * math.cos(g) * math.sin(h) * dt; s.vs = s.v * math.sin(g); s.y += s.vs * dt
        if s.y <= 23: s.y = 23; s.yerde = True; s.alc = 0; s.yatis = 0
    def lua(s):
        g, h, b, a = (math.radians(q) for q in (s.alc, s.yon, s.yatis, s.aoa))
        F = (math.cos(g) * math.cos(h), math.sin(g), math.cos(g) * math.sin(h)); R0 = (-math.sin(h), 0, math.cos(h)); U0 = (-math.sin(g) * math.cos(h), math.cos(g), -math.sin(g) * math.sin(h))
        U1 = [math.cos(b) * u + math.sin(b) * r for u, r in zip(U0, R0)]; R1 = [math.cos(b) * r - math.sin(b) * u for u, r in zip(U0, R0)]
        X = [math.cos(a) * f + math.sin(a) * u for f, u in zip(F, U1)]; Y = [math.cos(a) * u - math.sin(a) * f for f, u in zip(F, U1)]
        v = lambda p: '{x=%.6f,y=%.6f,z=%.6f}' % tuple(p); s.burun = math.degrees(math.atan2(X[2], X[0])) % 360
        return '{pos={p=%s,x=%s,y=%s,z=%s},v=%s,hava=%s,arg={[0]=%.3f,[3]=%.3f,[5]=%.3f,[182]=%.3f}}' % (v((s.x, s.y, s.z)), v(X), v(Y), v(R1), v([s.v * f for f in F]), 'false' if s.yerde else 'true', s.takim, s.takim, s.takim, s.fren)

class Gorev:
    def __init__(s, yol):
        s.z = zipfile.ZipFile(yol); assert s.z.testzip() is None
        m = s.m = parse(s.z.read('mission').decode('utf8')); t = s.z.read('l10n/DEFAULT/dictionary').decode('utf8')
        s.dic = {k: v.replace('\\\n', '\n').replace('\\"', '"').replace('\\\\', '\\') for k, v in re.findall(r'\["([^"]+)"\]\s*=\s*"((?:[^"\\]|\\.)*)"', t, re.S)}
        s.res = dict(re.findall(r'\["([^"]+)"\] = "([^"]*)"', s.z.read('l10n/DEFAULT/mapResource').decode()))
        T = m['"trig"']; un = lambda x: x[1:-1].replace('\\"', '"')
        s.C = {int(k): compile(un(v)[len('return('):-1].strip(), k, 'eval') for k, v in T['"conditions"'].items()}
        s.A = {int(k): [compile(a.strip(), k, 'eval') for a in re.findall(r'(?:[^;"]|"(?:[^"\\]|\\.)*")+', un(v)) if a.strip() and not a.strip().startswith('mission.trig')] for k, v in T['"actions"'].items()}
        s.surekli = {int(k) for k, v in m['"trigrules"'].items() if v['"predicate"'] == '"triggerFront"'}
        s.baslangic = [int(k) for k, v in m['"trigrules"'].items() if v['"predicate"'] == '"triggerStart"']
        assert set(s.C) == set(s.A) == {int(k) for k in m['"trigrules"']}
        f = lambda v: float(v.strip('"')); s.bolge = {int(b['"zoneId"']): (f(b['"x"']), f(b['"y"']), f(b['"radius"'])) for b in (m.get('"triggers"', {}).get('"zones"') or {}).values()}

class Oyun:
    """Bir oynanis. Ucak dondurulmusken (dur) hareket etmez. pilot(o, dt) her 0.1 sn cagrilir."""
    def __init__(s, g, ucak, arg, betik=True):
        s.g = g; s.u = ucak; s.t = 0; s.flag = {}; s.arg = {a: 0.0 for a in range(1000)}; s.arg.update(arg); s.dur = False; s.resim = None; s.pilot = lambda o, dt: 0
        s.hl = {}; s.txt = ''; s.bek = None; s.done = set(); s.uyari = []; s.cur = None; s.son = None; s.gunluk = []; s.betik = betik; s.lua = Lua(); s.nout = 0; s.ekran = {}; s.dinle = {}; s.dogru = set(); s.radyo = {}
        def bolgede(u, b): x, z, r = g.bolge[b]; return math.hypot(s.u.x - x, s.u.z - z) <= r
        def yon(u, lo, hi): return lo <= s.u.burun <= hi
        s.env = dict(c_time_since_flag=lambda f, n: f in s.flag and s.t - s.flag[f] >= n, c_flag_is_true=lambda f: f in s.flag, c_flag_is_false=lambda f: f not in s.flag,
          c_argument_in_range=lambda a, lo, hi, _: lo <= s.arg[a] <= hi, c_unit_in_zone=bolgede, c_unit_heading=yon, c_unit_bank=lambda u, lo, hi: lo <= s.u.yatis <= hi,
          c_indication_txt_equal_to=lambda e, ad, y: s.ekran.get(ad) == y, a_set_flag_value=s.deger, a_start_listen_command=lambda k, f, n, lo, hi, c: s.dinle.__setitem__(f, (c, k, lo, hi)),
          c_unit_speed_lower=lambda u, v: s.u.v < v, c_unit_altitude_lower_AGL=lambda u, h: s.u.y - 21 < h, true=True, false=False,
          getValueDictByKey=lambda k: g.dic[k], getValueResourceByKey=lambda k: g.res[k],
          a_out_text_delay=s.yaz, a_out_sound=s.cal, a_out_sound_stop=lambda: 0, a_set_flag=s.bayrak, a_clear_flag=lambda f: s.flag.pop(f, 0),
          a_out_picture=lambda f, n, c, d, h, v, b, u: (g.z.getinfo('l10n/DEFAULT/' + f), setattr(s, 'resim', f)), a_out_picture_stop=lambda: setattr(s, 'resim', None),
          c_start_wait_for_user=lambda f, b: setattr(s, 'bek', f), a_set_command=lambda c: setattr(s, 'dur', not s.dur), a_add_radio_item=lambda ad, f, v: s.radyo.__setitem__(ad, f), a_activate_group=lambda gr: 0, a_show_route_gates_for_unit=lambda *a: 0,
          a_cockpit_highlight=lambda i, n, b, _: s.hl.__setitem__(i, n), a_cockpit_highlight_position=lambda i, *p: s.hl.__setitem__(i, p), a_cockpit_remove_highlight=lambda i: s.hl.pop(i), a_do_script=s.calistir)
        s.durum(); [s.kos(k) for k in g.baslangic]
    def durum(s):
        s.lua('ST=' + s.u.lua()); s.arg[15] = s.u.aoa / 35
        for a in (350, 351, 352): s.arg[a] = 1.0 if s.u.takim > .99 else 0.0
    def calistir(s, k):
        if s.betik: s.lua(k)
    def bayrak(s, f):
        s.flag[f] = s.t; s.lua(f"FL['{f}']=1")
        if 1000 <= f < 2000: s.cur = f - 1000
    def deger(s, f, v): s.flag[f] = s.t; s.lua(f"FL['{f}']={v}")
    def komut(s, cihaz, k, v):
        """Kokpit komutu: dinleyen bayraklar acilir (bir kez)."""
        for f, (c, kk, lo, hi) in list(s.dinle.items()):
            if (c, kk) == (cihaz, k) and lo <= v <= hi: del s.dinle[f]; s.bayrak(f)
    def cal(s, f, d): s.g.z.getinfo('l10n/DEFAULT/' + f); s.son = f
    def yaz(s, t, sn, temiz, g):
        if temiz: s.txt = t
        else: s.uyari.append(t)
    def kos(s, n):
        for a in s.g.A[n]: eval(a, {}, s.env)
        s.done.add(n)
    def sn(s, n=1):
        for _ in range(n):
            for i in range(10):
                if not s.dur: s.pilot(s, .1); s.u.adim(.1)
                if i % 5 == 4: s.durum(); s.lua(f'KOS({s.t + (i + 1) / 10})')
            s.t += 1
            for f in s.lua("local r=table.concat(YENI,' ') YENI={} return r").split():
                if f[0] == '-': s.flag.pop(int(f[1:]), 0)
                elif int(f) not in s.flag: s.flag[int(f)] = s.t
            y = s.lua("local r=OUT[#OUT] or '' OUT={} return r")
            if y: s.txt = y; s.gunluk.append((s.t, s.cur, y))
            h = s.lua("return table.concat(LOG,'; ')"); assert 'DERS06' in h or not h, ('betik hatasi', h)
            for k in sorted(s.g.C):
                if k in s.done and k not in s.g.surekli: continue
                e = eval(s.g.C[k], {}, s.env)
                if e and k not in s.dogru: s.kos(k)
                if k in s.g.surekli: (s.dogru.add if e else s.dogru.discard)(k)
    def bosluk(s):
        if s.bek: s.flag[s.bek] = s.t; s.bek = None
