-- Ucus sirasinda canli deger okuma ve yonlendirme. uret.py bu dosyayi tek satira indirip gorevin basinda calistirir.
-- Kural: cift tirnak, ters bolu ve satir sonu aciklamasi kullanilmaz (yorumlar kendi satirinda durur).
DERS={k={}}
local D=DERS
local n=string.char(10)
-- 33 pisti (Gudauta): pist basi ve gercek yon. Arazi dosyasindan.
local X,Z,Y=-197784.8,517046.7,331.0
local C,S=math.cos(math.rad(Y)),math.sin(math.rad(Y))
function D.yu(v,b) return math.floor(v/b+0.5)*b end
function D.oku()
 local u=world.getPlayer() if not u then return nil end
 local p,v=u:getPosition(),u:getVelocity() if not p or not v then return nil end
 local q=p.p
 local T,P=292,101000
 local ok,t,b=pcall(function() return atmosphere.getTemperatureAndPressure({x=q.x,y=q.y,z=q.z}) end)
 if ok and type(t)=='number' and type(b)=='number' and t>200 and b>50000 then T=t P=b end
 local d={u=u,t=timer.getTime(),vs=v.y,V=math.sqrt(v.x*v.x+v.y*v.y+v.z*v.z)}
 d.hiz=d.V*math.sqrt(P/(287.05*T)/1.225)*1.94384
 d.msl=q.y*3.28084
 d.agl=q.y-land.getHeight({x=q.x,y=q.z})
 d.yatis=math.deg(math.atan2(-p.z.y,p.y.y))
 d.yon=math.deg(math.atan2(p.x.z,p.x.x))%360
 d.aoa=math.deg(math.atan2(-(v.x*p.y.x+v.y*p.y.y+v.z*p.y.z),v.x*p.x.x+v.y*p.x.y+v.z*p.x.z))
 local dx,dz=q.x-X,q.z-Z
 d.ileri=dx*C+dz*S
 d.yan=-dx*S+dz*C
 return d
end
function D.parca(d,no) local ok,v=pcall(function() return d.u:getDrawArgumentValue(no) end) if ok and type(v)=='number' then return v end return nil end
function D.bayrak(f) trigger.action.setUserFlag(f,true) end
function D.dur(f) for i=1,#f do local v=trigger.misc.getUserFlag(f[i]) if v==true or (type(v)=='number' and v~=0) then return true end end return false end
-- bir satir: AD: deger > duzeltme
function D.sat(ad,v,b,lo,hi,az,cok) local s='UYGUN' if v<lo then s=az elseif v>hi then s=cok end return ad..': '..tostring(v)..b..'  >  '..s..n end
function D.yuk(d,lo,hi,az,cok) return D.sat('YÜKSEKLİK',D.yu(d.msl,10),' feet',lo or 1450,hi or 1700,az or 'burnu hafifçe kaldırınız',cok or 'burnu hafifçe indiriniz') end
function D.aci(d) return 'HÜCUM AÇISI: '..string.format('%.1f',d.aoa)..' derece  >  '..((d.aoa<10 and 'hız fazla: gazı azaltınız, burnu yavaşça kaldırınız') or (d.aoa>13 and 'hız az: gazı artırınız, burnu hafifçe indiriniz') or 'UYGUN')..n end
function D.hat(d,tol) local y=D.yu(d.yan,10) local s='pist hattındasınız' if y>tol then s=tostring(y)..' metre SAĞDASINIZ, sola düzeltiniz' elseif y<-tol then s=tostring(-y)..' metre SOLDASINIZ, sağa düzeltiniz' end return 'PİST HATTI: '..s..n end
-- adim: metin + her saniye yenilenen satirlar; sonraki adimin bayragi acilinca durur
function D.adim(f,m,fn)
 local son,t0=nil,timer.getTime()
 local function don(_,t)
  if D.dur(f) then return nil end
  local ok,s=pcall(function() local d=D.oku() if not d then return nil end d.sure=t-t0 return fn(d) end)
  if not ok then env.info('DERS: '..tostring(s)) s=nil end
  if s and s~=son and not D.dur(f) then son=s trigger.action.outText(string.gsub(m,'|',n)..n..n..s,1000,true) end
  return t+1
 end
 timer.scheduleFunction(don,nil,timer.getTime()+1)
end
-- teker temasini kaydeder
function D.temas()
 local vs=0
 local function don(_,t)
  local ok,bit=pcall(function()
   local d=D.oku() if not d then return true end
   if d.ileri>-4000 and not d.u:inAir() then D.k.temas={hiz=d.hiz,ileri=d.ileri,yan=d.yan,vs=vs} return true end
   vs=d.vs return false
  end)
  if not ok or bit then return nil end
  return t+0.1
 end
 timer.scheduleFunction(don,nil,timer.getTime()+0.1)
end
-- ucus sonu degerlendirmesi
function D.sonuc()
 local k,s=D.k,''
 local function ek(ad,var,metin,iyi,oneri) s=s..ad..': ' if var then s=s..metin()..'  >  '..((iyi() and 'UYGUN') or (type(oneri)=='function' and oneri()) or oneri)..n else s=s..'ölçülemedi'..n end end
 local i=tostring
 ek('1. İlk yaklaşma',k.hiz0,function() return i(D.yu(k.hiz0,5))..' knot, '..i(D.yu(k.msl0,10))..' feet' end,function() return k.hiz0>280 and k.hiz0<320 and k.msl0>1400 and k.msl0<1750 end,'hedef 300 knot ve 1550 feet')
 ek('2. Tepe dönüşü',k.yat,function() return 'en fazla '..i(D.yu(k.yat,1))..' derece yatış, yükseklik farkı '..i(D.yu(k.enc-k.ena,10))..' feet' end,function() return k.yat>=55 and k.yat<=80 and k.enc-k.ena<=300 end,'hedef 70 derece yatış ve sabit yükseklik')
 ek('3. Rüzgâr altı',k.yan1,function() return 'pistten uzaklık '..string.format('%.1f',math.abs(k.yan1)/1852)..' mil, '..i(D.yu(k.msl1,10))..' feet' end,function() local a=math.abs(k.yan1)/1852 return a>=0.8 and a<=1.5 and k.msl1>1350 and k.msl1<1800 end,function() local a=math.abs(k.yan1)/1852 return (a<0.8 and 'piste çok yakınsınız: tepe dönüşünde yatışı biraz azaltınız') or (a>1.5 and 'pistten çok uzaksınız: tepe dönüşünde yatışı artırınız') or 'hedef 1550 feet: yüksekliği gazla koruyunuz' end)
 ek('4. Son yaklaşma',k.an,function() return 'ortalama hücum açısı '..string.format('%.1f',k.at/k.an)..' derece' end,function() local a=k.at/k.an return a>=9.5 and a<=13.5 end,'hedef 11 ile 13 derece')
 ek('5. Teker teması',k.temas,function() return i(D.yu(k.temas.hiz,5))..' knot, pist başından '..i(D.yu(k.temas.ileri,10))..' metre, dakikada '..i(D.yu(math.max(0,-k.temas.vs)*196.85,10))..' feet alçalma' end,function() return k.temas.ileri>=0 and k.temas.ileri<=900 and k.temas.vs>-3.6 and math.abs(k.temas.yan)<20 end,function() local a=k.temas return (math.abs(a.yan)>=20 and 'pist ortasından '..i(D.yu(math.abs(a.yan),5))..' metre '..((a.yan>0 and 'sağda') or 'solda')..': son yaklaşmada hattı daha erken yakalayınız') or (a.ileri<0 and 'pist başından önce: süzülüşte daha yüksek kalınız') or (a.ileri>900 and 'çok ileride: hedef pistin ilk 900 metresi') or 'sert temas: palyeyi biraz daha erken başlatınız' end)
 return s
end
