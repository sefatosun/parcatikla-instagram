"""Görselli günler: takvim.json → gorseller kaydından gönderi (1080x1350) ve hikaye (1080x1920) JPEG üretir.
    python3 gorsel.py uret <slug>      -> gonderiler/<tarih>/<tarih>_<slug>_gonderi.jpg ve _hikaye.jpg
    python3 gorsel.py hepsi            -> durum 'hazir' olmayan tüm kayıtlar
kayıt: {tarih, slug, tur: kategori|ipucu|kontrol|mesaj, kicker, baslik, ikon, maddeler[], tema}"""
import json, sys, os
from cizgi import *
from cizgi import _KOK
TEMA={'koyu':(0.055,0.067,0.086),'lacivert':(0.047,0.082,0.149),'antrasit':(0.086,0.086,0.098),'yesil':(0.043,0.094,0.086)}

def _kart(c,x0,y0,x1,y1,r,fill=None,line=None,w=5):
    c.new_path(); c.arc(x1-r,y0+r,r,-pi/2,0); c.arc(x1-r,y1-r,r,0,pi/2); c.arc(x0+r,y1-r,r,pi/2,pi); c.arc(x0+r,y0+r,r,pi,1.5*pi); c.close_path()
    if fill: c.set_source_rgba(*fill); c.fill_preserve()
    if line: c.set_source_rgba(*line); c.set_line_width(w); c.stroke()
    c.new_path()

def ciz(g,Wd,Hd):
    hik=Hd>1500
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,Wd,Hd); c=cairo.Context(s)
    c.set_source_rgb(*TEMA.get(g.get('tema','koyu'),BG)); c.paint()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    L=dict(logo=150,kicker=390,baslik=500,bs=104,icy=850,ib=430,liste=1150,adim=118,ms=58,kart=(1560,1730),url=1800) if hik else \
      dict(logo=64,kicker=215,baslik=310,bs=92,icy=560,ib=280,liste=775,adim=92,ms=50,kart=(1150,1280),url=1322)
    sc=330/LOGO_W.get_width(); c.save(); c.translate(540-165,L['logo']); c.scale(sc,sc); c.set_source_surface(LOGO_W,0,0); c.paint_with_alpha(0.92); c.restore()
    if g.get('kicker'): text(c,g['kicker'],540,L['kicker'],46 if hik else 40,ACC)
    bas=g['baslik']; satir=bas.count('\n')+1
    text(c,bas,540,L['baslik']+(0 if satir==1 else -20),L['bs'] if satir==1 else L['bs']*0.86,LINE,maxw=940)
    uy=L['baslik']+ (38 if satir==1 else 38+L['bs']*0.86*1.2*(satir-1)-20)
    stroke(c,[(330,uy),(750,uy)],1,ACC,6,seed=1.3)
    kay=(satir-1)*(L['bs']*0.5)
    liste_tur=g['tur'] in ('ipucu','kontrol')
    if liste_tur: L.update(dict(icy=780,ib=330,liste=985) if hik else dict(icy=500,ib=205,liste=640))
    ikon(c,g['ikon'],540,L['icy']+kay,L['ib'],1.0,w=8 if hik else 7)
    M=g.get('maddeler',[]); n=len(M); y0=L['liste']+kay; alan=L['kart'][0]-40-y0
    if g['tur']=='kategori':
        sat=(n+1)//2; adim=min(L['adim'],alan/max(1,sat)); h=adim*0.72
        for i,m in enumerate(M):
            col=i%2; r=i//2; x0=70+col*480; y=y0+r*adim
            if n%2 and i==n-1: x0=310
            _kart(c,x0,y,x0+460,y+h,h/2,line=(*ACC,0.9),w=4)
            text(c,m,x0+230,y+h*0.68,L['ms']*0.86,LINE,maxw=410)
    elif g['tur']=='mesaj':
        for i,m in enumerate(M): text(c,m,540,y0+40+i*L['adim']*0.9,L['ms']*1.25,LINE if i%2==0 else ACC,maxw=900)
    else:
        satirlar=sum(m.count('\n')+1 for m in M); fs=min(L['ms'],alan/(satirlar*1.2+n*0.6))
        bosluk=min(fs*0.95,(alan-satirlar*fs*1.2)/max(1,n)); y=y0+fs
        for i,m in enumerate(M):
            if g['tur']=='kontrol':
                b=fs*0.9; stroke(c,rect(100,y-b*0.85,100+b,y+b*0.15),1,LINE,5,seed=i)
                stroke(c,[(108,y-b*0.42),(100+b*0.42,y-b*0.05),(100+b*1.2,y-b*1.15)],1,ACC,8,wb=0)
            else:
                c.arc(120,y-fs*0.3,12,0,2*pi); c.set_source_rgb(*ACC); c.fill()
            text(c,m,100+fs*1.6,y,fs,LINE,align='l',maxw=1080-100-fs*1.6-60)
            y+=(m.count('\n')+1)*fs*1.2+bosluk
    k0,k1=L['kart']; _kart(c,230,k0,850,k1,34,fill=(1,1,1,1))
    sc=540/LOGO_C.get_width(); c.save(); c.translate(270,k0+((k1-k0)-LOGO_C.get_height()*sc)/2); c.scale(sc,sc); c.set_source_surface(LOGO_C,0,0); c.paint(); c.restore()
    text(c,"parcatikla.com",540,L['url'],44 if hik else 38,DIM)
    return s

def uret(g):
    from PIL import Image
    kl=_KOK/'gonderiler'/g['tarih']; os.makedirs(kl,exist_ok=True); out={}
    for ad,(w,h) in (('gonderi',(1080,1350)),('hikaye',(1080,1920))):
        p=f"/tmp/{g['slug']}_{ad}.png"; ciz(g,w,h).write_to_png(p)
        j=str(kl/f"{g['tarih']}_{g['slug']}_{ad}.jpg"); Image.open(p).convert('RGB').save(j,quality=92); out[ad]=j
    print(out['gonderi'],out['hikaye']); return out

if __name__=='__main__':
    T=json.load(open(_KOK/'takvim.json',encoding='utf-8'))
    if sys.argv[1]=='uret': uret([x for x in T['gorseller'] if x['slug']==sys.argv[2]][0])
    elif sys.argv[1]=='hepsi':
        for x in T['gorseller']:
            if x.get('durum')!='yayinlandi': uret(x)
