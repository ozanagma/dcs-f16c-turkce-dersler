"""4. dersi oyunsuz oynatir: tetikleyicileri DCS gibi saniyede bir degerlendirir.
  python3 araclar/sinama.py dersler/<ders>.miz"""
import sys, re, zipfile, os, json
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(KOK, 'araclar'), os.path.join(KOK, 'kaynak')]
from mizlib import parse
import ders04 as D
Sx=D.S; z=zipfile.ZipFile(sys.argv[1]); assert z.testzip() is None
raw=z.read('mission').decode('utf8'); m=parse(raw); dic=z.read('l10n/DEFAULT/dictionary').decode('utf8')
dic=dict(re.findall(r'\["([^"]+)"\]\s*=\s*"((?:[^"\\]|\\.)*)"',dic,re.S)); res=z.read('l10n/DEFAULT/mapResource').decode()
T=m['"trig"']; un=lambda s:s[1:-1].replace('\\"','"')
C={int(k):un(v)[len('return('):-1].strip() for k,v in T['"conditions"'].items()}; A={int(k):un(v) for k,v in T['"actions"'].items()}
assert set(C)==set(A)=={int(k) for k in m['"trigrules"']}
class Oyun:
    def __init__(s):
        s.t=0; s.flag={}; s.arg={}; s.zone=set(); s.v=118; s.h=1300; s.uarg={}; s.dur=False; s.hl={}; s.txt=''; s.bek=None; s.done=set(); s.log=[]; s.uyari=[]
        s.env=dict(c_time_since_flag=lambda f,n:f in s.flag and s.t-s.flag[f]>=n,c_flag_is_true=lambda f:f in s.flag,c_flag_is_false=lambda f:f not in s.flag,
          c_argument_in_range=lambda a,lo,hi,_:lo<=s.arg.get(a,0)<=hi,c_unit_argument_in_range=lambda u,a,lo,hi:lo<=s.uarg.get(a,0)<=hi,c_unit_in_zone=lambda u,zz:zz in s.zone,
          c_unit_speed_lower=lambda u,v:s.v<v,c_unit_altitude_lower_AGL=lambda u,h:s.h<h,true=True,false=False,
          getValueDictByKey=lambda k:dic[k],getValueResourceByKey=lambda k:re.search(r'\["%s"\] = "([^"]+)"'%k,res).group(1),
          a_out_text_delay=s.yaz,a_out_sound=s.cal,a_out_sound_stop=lambda:0,a_set_flag=lambda f:s.flag.__setitem__(f,s.t),a_clear_flag=lambda f:s.flag.pop(f,0),
          c_start_wait_for_user=lambda f,b:setattr(s,'bek',f),a_set_command=lambda c:setattr(s,'dur',not s.dur),a_add_radio_item=lambda *a:0,a_activate_group=lambda g:0,a_show_route_gates_for_unit=lambda *a:0,
          a_cockpit_highlight=lambda i,n,b,_:s.hl.__setitem__(i,n),a_cockpit_highlight_position=lambda i,*p:s.hl.__setitem__(i,p),a_cockpit_remove_highlight=lambda i:s.hl.pop(i))
        s.kos(1)
    def cal(s,f,d): z.getinfo('l10n/DEFAULT/'+f); s.son=f
    def yaz(s,t,sn,temiz,g):
        if temiz: s.txt=t
        else: s.uyari.append(t)
    def kos(s,n):
        for a in A[n].split(';'):
            a=a.strip()
            if a and not a.startswith('mission.trig'): eval(a,{},s.env)
        s.done.add(n)
    def sn(s,n=1):
        for _ in range(n):
            s.t+=1
            for k in sorted(C):
                if k not in s.done and eval(C[k],{},s.env): s.kos(k)
    def bosluk(s):
        if s.bek: s.flag[s.bek]=s.t; s.bek=None
    def adim(s): return max(f-1000 for f in s.flag if 1000<=f<2000)
def yazi(i): return dic[f'DictKey_ActionText_{20000+i}']
con=json.load(open(KOK+'/araclar/pos.json'))['conn']
for s in Sx:
    for h in s['isaret']:
        n=h if isinstance(h,str) else h[0]
        if isinstance(n,str): assert n in con,n
ids=[s['id'] for s in Sx]; assert len(set(ids))==len(ids)
# 1) dogru oynanis; her anahtarli adimda once YANLIS konumda dene
o=Oyun(); o.arg={a:0.9 for a in range(1000)}; o.arg.update({95:0.6,15:0.05,350:0,351:0,352:0,60:0,61:0,606:0,7:0}); assert o.dur
for s in Sx:
    if not s['bosluk']:
        for a,lo,hi in s['arg']: o.arg[a]=0.6 if hi<0.6 else 0.0
yan=0
def ayar(i):
    s=Sx[i]
    for a,lo,hi in s['arg']: o.arg[a]=(max(lo,-1)+hi)/2
hareket={'altimetre_pneu':lambda:o.arg.update({61:1}),'altimetre_elect':lambda:o.arg.update({61:0}),'fren_ac':lambda:o.uarg.update({182:.7}),'fren_kapat':lambda:o.uarg.update({182:0}),
 'aoa':lambda:o.arg.update({15:.33}),'tut':lambda:o.zone.add(166),'suzulus':lambda:(o.zone.add(167),setattr(o,'h',60)),'flare':lambda:(setattr(o,'h',2),setattr(o,'v',68)),'burun_havada':lambda:setattr(o,'v',50),
 'fren':lambda:setattr(o,'v',12),'pist_cik':lambda:setattr(o,'v',0),'parka_git':lambda:o.arg.update({357:0}),'kanopi_ac':lambda:o.arg.update({606:1})}
for i,s in enumerate(Sx[:-1]):
    assert o.adim()==i,(i,o.adim()); assert o.txt==yazi(i),i; assert o.son==s['id']+'.ogg',(s['id'],o.son); assert len(o.hl)==len(s['isaret']),(s['id'],o.hl)
    if s['id']=='takim': assert not o.dur
    elif i<ids.index('takim'): assert o.dur,s['id']
    for a,lo,hi in s['arg']: o.arg[a]=0.6 if hi<0.6 else 0.0   # yanlis konum
    if s['bosluk'] and s['arg']:
        o.sn(5); o.bosluk(); u=len(o.uyari); o.sn(6); assert o.adim()==i,('yanlis konumda gecti',s['id']); assert len(o.uyari)==u+1,('uyari yok',s['id']); yan+=1; ayar(i); o.sn(3)
    elif s['arg'] or s['kosul'] or s['mandal']:
        if not s['bosluk']: o.sn(12); assert o.adim()==i,('yapmadan gecti',s['id']); u=len(o.uyari); o.sn(35); assert (len(o.uyari)==u+1)==bool(s['hata']),s['id']
        ayar(i); hareket.get(s['id'],lambda:0)()
        if s['bosluk']: o.sn(4); assert o.adim()==i; o.bosluk()
        o.sn(5)
    else: o.sn(20); assert o.adim()==i,('beklemeden gecti',s['id']); o.bosluk(); o.sn(2)
    assert o.adim()==i+1,('takildi',s['id'],o.adim())
print('dogru oynanis tamam:',len(Sx),'adim;',yan,'anahtar adimi yanlis konumda durdu ve uyardi')
# 2) her adim F10 ile gecilebiliyor mu
o=Oyun()
for i in range(len(Sx)-1):
    assert o.adim()==i; o.sn(2); 
    if o.adim()!=i: continue   # anahtar zaten dogru konumda, adim kendiliginden gecti
    o.flag[950]=o.t; o.sn(1); assert o.adim()==i+1,('F10 gecmedi',ids[i]); assert 950 not in o.flag
print('F10 ile gecis tamam')
g=max(len(v) for k,v in dic.items() if k.startswith('DictKey_ActionText_2')); print('en uzun metin',g,'karakter; en uzun ses metni',max(len(s['ses'].split()) for s in Sx),'kelime')
