"""DCS .miz gorevine kucuk adimli ders tetikleyicileri yazar."""
import re, zipfile

SKIP = 950
def q(s): return '\\"' + s + '\\"'
def num(v):
    v = float(v); return str(int(v)) if v == int(v) else repr(round(v, 6))

# ---- kosullar: (derlenmis metin, kural tablosu) ----
def c_tsf(f, s):  return f'c_time_since_flag({f}, {num(s)})', dict(predicate='c_time_since_flag', flag=f, seconds=s, coalitionlist='red', zone='')
def c_on(f):      return f'c_flag_is_true({f})', dict(predicate='c_flag_is_true', flag=f, coalitionlist='red', zone='')
def c_off(f):     return f'c_flag_is_false({f})', dict(predicate='c_flag_is_false', flag=f, coalitionlist='red', zone='')
def c_arg(a, lo, hi):  return f'c_argument_in_range({a}, {num(lo)}, {num(hi)}, {q("")})', {'predicate':'c_argument_in_range','argument':a,'_min':lo,'_max':hi,'COCKPIT_ADDITIONAL_PLUGIN':'','coalitionlist':'red','zone':''}
def c_parg(a, lo, hi): return f'c_player_unit_argument_in_range({a}, {num(lo)}, {num(hi)})', {'predicate':'c_player_unit_argument_in_range','argument':a,'_min':lo,'_max':hi,'coalitionlist':'red','zone':''}
def c_zone(u, z): return f'c_unit_in_zone({u}, {z})', dict(predicate='c_unit_in_zone', unit=u, zone=z, coalitionlist='red')
def c_slow(u, v): return f'c_unit_speed_lower({u}, {num(v)})', dict(predicate='c_unit_speed_lower', unit=u, speedU=v, coalitionlist='red', zone='')
def c_low(u, h):  return f'c_unit_altitude_lower_AGL({u}, {num(h)})', dict(predicate='c_unit_altitude_lower_AGL', unit=u, altitude=h, coalitionlist='red', zone='')

# ---- eylemler ----
def a_text(key, secs=1000, clear=True, delay=0):
    return f'a_out_text_delay(getValueDictByKey({q(key)}), {num(secs)}, {"true" if clear else "false"}, {num(delay)})', dict(predicate='a_out_text_delay', text=key, KeyDict_text=key, seconds=secs, clearview=clear, start_delay=delay, zone='')
def a_sound(key, delay=0): return f'a_out_sound(getValueResourceByKey({q(key)}), {num(delay)})', dict(predicate='a_out_sound', file=key, start_delay=delay, zone='')
def a_stop():  return 'a_out_sound_stop()', dict(predicate='a_out_sound_stop')
def a_set(f):  return f'a_set_flag({f})', dict(predicate='a_set_flag', flag=f, zone='')
def a_clr(f):  return f'a_clear_flag({f})', dict(predicate='a_clear_flag', flag=f, zone='')
def a_wait(f): return f'c_start_wait_for_user({f}, 999)', dict(predicate='c_start_wait_for_user', flag=f, flag_back=999, zone='')
def a_cmd(c):  return f'a_set_command({c})', dict(predicate='a_set_command', command=c, zone='')
def a_group(g): return f'a_activate_group({g})', dict(predicate='a_activate_group', group=g, zone='')
def a_gates(u, v): return f'a_show_route_gates_for_unit({u}, {v})', dict(predicate='a_show_route_gates_for_unit', unit=u, flag=v, zone='')
def a_radio(key, f, v=1): return f'a_add_radio_item(getValueDictByKey({q(key)}), {f}, {v})', dict(predicate='a_add_radio_item', radiotext=key, KeyDict_radiotext=key, flag=f, value=v, zone='')
def a_unhl(i): return f'a_cockpit_remove_highlight({i})', dict(predicate='a_cockpit_remove_highlight', highlight_id=i, zone='')
def a_hl(i, h):
    if isinstance(h, str): h = (h, 0)
    if len(h) == 2:
        return f'a_cockpit_highlight({i}, {q(h[0])}, {num(h[1])}, {q("")})', dict(predicate='a_cockpit_highlight', highlight_id=i, element_name=h[0], size_of_box=h[1], COCKPIT_ADDITIONAL_PLUGIN='', zone='')
    x, y, z, s = h
    return (f'a_cockpit_highlight_position({i}, {num(x)}, {num(y)}, {num(z)}, {num(s)}, {num(s)}, {num(s)})',
            dict(predicate='a_cockpit_highlight_position', highlight_id=i, in_cockpit_position_x=x, in_cockpit_position_y=y, in_cockpit_position_z=z, size_of_box_x=s, size_of_box_y=s, size_of_box_z=s, zone=''))

def compile_trig(triggers):
    """triggers: [(tur, yorum, [[kosul,...], ...(veya)], [eylem,...])]"""
    A, C, F, FS, FL = {}, {}, {}, {}, {}
    for n, (kind, _, alts, acts) in enumerate(triggers, 1):
        body = ';'.join(a[0] for a in acts) + ';'
        if kind == 'triggerOnce': body += f' mission.trig.func[{n}]=nil;'
        A[n] = body
        C[n] = 'return(' + ' or '.join(' and '.join(c[0] for c in alt) for alt in alts) + ' )' if alts else 'return(true)'
        (FS if kind == 'triggerStart' else F)[n] = f'if mission.trig.conditions[{n}]() then mission.trig.actions[{n}]() end'
        FL[n] = True
    return dict(actions=A, events={}, custom={}, func=F, flag=FL, conditions=C, customStartup={}, funcStartup=FS)

def rules(triggers):
    R = {}
    for n, (kind, com, alts, acts) in enumerate(triggers, 1):
        r = []
        for i, alt in enumerate(alts):
            if i: r.append({'predicate': 'or'})
            r += [c[1] for c in alt]
        R[n] = dict(rules=dict(enumerate(r, 1)), eventlist='', comment=com, predicate=kind, actions=dict(enumerate((a[1] for a in acts), 1)))
    return R

def lua(v, ind, raw=False):
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, (int, float)): return num(v)
    if isinstance(v, str): return '"' + (v if raw else v.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\\n')) + '"'
    if not v: return '{}'
    t = '\t' * ind; o = '\n' + t + '{\n'
    for k, x in v.items():
        kk = f'[{k}]' if isinstance(k, int) else f'["{k}"]'
        s = lua(x, ind + 1, raw); end = f', -- end of {kk}\n' if isinstance(x, dict) and x else ',\n'
        o += f'{t}\t{kk} = {s}{end}'
    return o + t + '}'

def replace_section(m, name, new):
    i = m.index(f'\t["{name}"] = \n\t{{'); e = f'\t}}, -- end of ["{name}"]\n'; j = m.index(e, i) + len(e)
    return m[:i] + f'\t["{name}"] = ' + new + f', -- end of ["{name}"]\n' + m[j:]

def c_uarg(u, a, lo, hi): return f'c_unit_argument_in_range({u}, {a}, {num(lo)}, {num(hi)})', {'predicate':'c_unit_argument_in_range','unit':u,'argument':a,'_min':lo,'_max':hi,'coalitionlist':'red','zone':''}

def a_script(k): return f'a_do_script({q(k)})', dict(predicate='a_do_script', text=k)

CANLI_LUA = """local T=[[%s]] local son=nil
local function dur(n) local v=trigger.misc.getUserFlag(n) return v==true or (type(v)=='number' and v~=0) end
local function f(_,t)
%s
local u=world.getPlayer() if not u then return t+1 end
local d=u:getDesc() local lb=math.floor(u:getFuel()*((d and d.fuelMassMax) or 3249)*2.20462/50+0.5)*50
if lb~=son then son=lb trigger.action.outText((string.gsub(string.gsub(T,'|',string.char(10)),'{YAKIT}',tostring(lb)..' libre')),1000,true) end
return t+1 end
timer.scheduleFunction(f,nil,timer.getTime()+1)"""
def canli_script(metin, bayraklar):
    """Metindeki {YAKIT} yerine ucaktaki yakiti yazar; deger degistikce yeniler, bayraklardan biri acilinca durur.
    Tetik metninde kacis gerekmesin diye cift tirnak, ters bolu ve satir sonu kullanilmaz."""
    s = CANLI_LUA % (metin.replace('\n', '|'), ' '.join(f"if dur('{b}') then return nil end" for b in bayraklar))
    s = s.replace('\n', ' ')
    assert not set(s) & set('"\\\n') and metin.count('|') == 0 and ']]' not in metin
    return s

def oyuncu_ayarla(m, kaplama, yakit_kg=None):
    """Oyuncunun ucagina kaplama ve (istenirse) baslangic yakiti verir."""
    assert m.count('["skill"] = "Player"') == 1
    p = m.index('["skill"] = "Player"')
    b = [x for x in re.finditer(r'\n(\t+)\[\d+\] = \n\1\{\n', m[:p])][-1]; t = b.group(1)
    son = m.index('\n' + t + '}, -- end of', p); blok = m[b.end():son]
    blok = re.sub(r'\t+\["livery_id"\] = "[^"]*",\n', '', blok)
    blok = f'{t}\t["livery_id"] = "{kaplama}",\n' + blok
    if yakit_kg:
        blok, n = re.subn(r'\["fuel"\] = [\d.]+,', f'["fuel"] = {yakit_kg},', blok); assert n == 1
    return m[:b.end()] + blok + m[son:]

# ---- mission dosyasini (Lua tablosu) okuma ----
tok=re.compile(r'\s*(?:--\s*end of[^\n]*\n?)*\s*("(?:[^"\\]|\\.)*"|[{}\[\]=,]|[^\s{}\[\]=,]+)',re.S)
def parse(t):
    T=tok.findall(t); p=[0]
    def val():
        x=T[p[0]]; p[0]+=1
        if x=='{':
            d={}
            while T[p[0]]!='}':
                p[0]+=1; k=T[p[0]]; p[0]+=3   # [ key ] =
                d[k]=val()
                if T[p[0]]==',': p[0]+=1
            p[0]+=1; return d
        return x
    p[0]=2; return val()
