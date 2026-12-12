"""ParçaTıkla çizgi video motoru (1080x1920, 30 fps, koyu zemin + elle çizilmiş çizgi).

Bir video = videolar/<slug>.py modülü:
    from cizgi import *
    def s0(c,t,d): ...      # c: cairo context, t: sahne içi saniye, d: sahne süresi
    SAHNELER=[s0,s1,...]    # sırayla; son sahne kapanıştır (kapanis() çağırır)
    KAPAK_SN=3.5            # kapak karesinin videodaki saniyesi
Sahne süreleri seslendirmeden gelir: sesler/<slug>.mp3 içindeki [pause] sessizlikleri sahne sınırıdır.
    python3 cizgi.py kontrol <slug>   -> /tmp/kontrol/<slug>.jpg (her sahnenin son hali)
    python3 cizgi.py uret <slug> <cikti_klasoru> <dosya_adi>  -> .mp4 + _kapak.jpg
"""
import cairo, math, subprocess, sys, os, re, shutil, pathlib, importlib
W,H,FPS=1080,1920,30
BG=(0.055,0.067,0.086); LINE=(0.95,0.94,0.90); ACC=(0.96,0.50,0.14); RED=(1.0,0.27,0.30); GRN=(0.37,0.83,0.55); DIM=(0.55,0.57,0.61)
FONT="Patrick Hand"
pi=math.pi
def cl(x): return max(0.0,min(1.0,x))
def ease(x): x=cl(x); return 1-(1-x)**3
def pr(t,t0,d): return ease((t-t0)/d)
def lin(t,t0,d): return cl((t-t0)/d)
def circ(cx,cy,r,a0=0,a1=2*pi,n=None):
    n=n or max(12,int(abs(a1-a0)*r/9))
    return [(cx+r*math.cos(a0+(a1-a0)*i/n),cy+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
def dense(pts,step=14):
    out=[pts[0]]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        d=math.hypot(x1-x0,y1-y0); n=max(1,int(d/step))
        for i in range(1,n+1): out.append((x0+(x1-x0)*i/n,y0+(y1-y0)*i/n))
    return out
def wob(pts,a=1.5,seed=0.0):
    out=[]
    for i,(x,y) in enumerate(pts):
        out.append((x+a*math.sin(x*0.031+y*0.017+seed),y+a*math.sin(y*0.029-x*0.019+seed*1.7)))
    return out
def stroke(c,pts,p=1.0,col=LINE,w=7,alpha=1.0,fill=None,wb=1.5,seed=0.0):
    if p<=0 or len(pts)<2: return
    pts=wob(dense(pts),wb,seed) if wb else pts
    if p<1:
        L=[0]
        for a,b in zip(pts,pts[1:]): L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
        tgt=L[-1]*p; out=[pts[0]]
        for i in range(1,len(pts)):
            if L[i]<=tgt: out.append(pts[i])
            else:
                f=(tgt-L[i-1])/max(1e-6,L[i]-L[i-1]); a,b=pts[i-1],pts[i]
                out.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)); break
        pts=out
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]: c.line_to(*q)
    if fill and p>=1:
        c.set_source_rgba(*fill); c.fill_preserve()
    c.set_source_rgba(*col,alpha); c.set_line_width(w); c.stroke()
def text(c,s,x,y,size,col=LINE,alpha=1.0,align='c',maxw=960,rise=0):
    if alpha<=0: return
    c.select_font_face(FONT); lines=s.split("\n")
    c.set_font_size(size)
    mw=max(c.text_extents(l).x_advance for l in lines)
    if mw>maxw: size*=maxw/mw; c.set_font_size(size)
    c.set_source_rgba(*col,alpha)
    for i,l in enumerate(lines):
        w=c.text_extents(l).x_advance
        xx=x-w/2 if align=='c' else x
        c.move_to(xx,y+i*size*1.2+rise*(1-alpha)); c.show_text(l)
def fadetext(c,t,t0,s,x,y,size,col=LINE,align='c',d=0.45,**k):
    text(c,s,x,y,size,col,pr(t,t0,d),align,rise=24,**k)
def header(c,t,num,title):
    p=pr(t,0.05,0.5)
    stroke(c,circ(540,270,50,-pi/2,1.5*pi),p,ACC,6)
    fadetext(c,t,0.2,str(num),540,292,70,ACC)
    fadetext(c,t,0.35,title,540,420,88)
def caption(c,t,t0,s,col=LINE): fadetext(c,t,t0,s,540,1400,56,col)
BOLT=[(0,-60),(-30,8),(2,8),(-12,62),(32,-14),(0,-14),(0,-60)]
def bolt(c,x,y,s,p,col=ACC): stroke(c,[(x+a*s,y+b*s) for a,b in BOLT],p,col,6)
def spokes(c,cx,cy,r0,r1,rot,n,p,col=LINE,w=6):
    for i in range(n):
        a=rot+i*2*pi/n
        stroke(c,[(cx+r0*math.cos(a),cy+r0*math.sin(a)),(cx+r1*math.cos(a),cy+r1*math.sin(a))],p,col,w,wb=0)


def disli(cx,cy,r,n,rot=0.0,dis=0.16):
    """Dişli çark çizgisi (nokta listesi): r yarıçap, n diş."""
    pts=[]
    for i in range(n):
        a=rot+i*2*pi/n; da=2*pi/n
        for f,rr in ((0.0,r),(0.25,r),(0.32,r*(1+dis)),(0.68,r*(1+dis)),(0.75,r)):
            pts.append((cx+rr*math.cos(a+f*da),cy+rr*math.sin(a+f*da)))
    return pts+[pts[0]]
def aku(c,t,x,y,w=370,h=250,t0=0.5,dolu=1,kirmizi=True):
    """Akü çizimi: sol üst (x,y). dolu: yanan hücre sayısı (4 üzerinden)."""
    stroke(c,rect(x,y,x+w,y+h),pr(t,t0,0.8))
    stroke(c,rect(x+60,y-38,x+130,y),pr(t,t0+0.4,0.4),w=6); stroke(c,rect(x+w-130,y-38,x+w-60,y),pr(t,t0+0.5,0.4),w=6)
    fadetext(c,t,t0+0.7,"+",x+95,y-50,60,DIM); fadetext(c,t,t0+0.75,"–",x+w-95,y-50,60,DIM)
    for i in range(4):
        xx=x+35+i*80; on=i<dolu; col=(RED if kirmizi else GRN)
        blink=0.35+0.65*(0.5+0.5*math.sin(t*7)) if (on and kirmizi) else 1
        stroke(c,rect(xx,y+50,xx+60,y+h-50),pr(t,t0+0.7+i*0.08,0.4),col if on else DIM,5,fill=(*col,0.55*blink) if on else None,wb=0)
def ses_dalgasi(c,t,cx,cy,t0,col=None,n=3,r0=60,adim=45,yon=0.0):
    col=col or ACC
    for j in range(n):
        a=cl(0.5+0.5*math.sin(t*8-j*1.2))*pr(t,t0,0.4)
        stroke(c,circ(cx,cy,r0+j*adim,yon-0.45,yon+0.45),1,col,6,alpha=a,wb=0)

_KOK=pathlib.Path(__file__).resolve().parent
def _font_kur():
    hedef=pathlib.Path.home()/'.fonts'/'PatrickHand-Regular.ttf'
    if not hedef.exists():
        hedef.parent.mkdir(parents=True,exist_ok=True); shutil.copy(_KOK/'assets'/'PatrickHand-Regular.ttf',hedef)
        subprocess.run(['fc-cache','-f'],capture_output=True)
_font_kur()
LOGO_C=cairo.ImageSurface.create_from_png(str(_KOK/'assets'/'logo-renkli.png'))
LOGO_W=cairo.ImageSurface.create_from_png(str(_KOK/'assets'/'logo-beyaz.png'))

def kapanis(c,t,baslik,maddeler,cagri,t_logo=None):
    """Standart kapanış: başlık, tik'li maddeler (<=4), turuncu çağrı cümlesi, renkli logo, parcatikla.com."""
    fadetext(c,t,0.05,baslik,540,400,96)
    stroke(c,[(250,435),(830,435)],pr(t,0.3,0.5),ACC,6)
    for i,s_ in enumerate(maddeler[:4]):
        y=600+i*130; t0=0.3+i*0.5
        stroke(c,rect(130,y-52,198,y+16),pr(t,t0,0.4),w=6)
        stroke(c,[(142,y-22),(162,y+2),(214,y-66)],pr(t,t0+0.3,0.3),ACC,9,wb=0)
        fadetext(c,t,t0+0.1,s_,240,y,62,align='l',maxw=760)
    tl=t_logo if t_logo is not None else 0.6+len(maddeler[:4])*0.5+0.6
    fadetext(c,t,tl-0.6,cagri,540,1150,72,ACC)
    a=pr(t,tl,0.6)
    if a>0:
        x0,y0,x1,y1=150,1235,930,1455; r=36; y0+=30*(1-a); y1+=30*(1-a)
        c.new_path(); c.arc(x1-r,y0+r,r,-pi/2,0); c.arc(x1-r,y1-r,r,0,pi/2); c.arc(x0+r,y1-r,r,pi/2,pi); c.arc(x0+r,y0+r,r,pi,1.5*pi); c.close_path()
        c.set_source_rgba(1,1,1,a); c.fill()
        sc=700/LOGO_C.get_width(); c.save(); c.translate(190,y0+(220-LOGO_C.get_height()*sc)/2); c.scale(sc,sc); c.set_source_surface(LOGO_C,0,0); c.paint_with_alpha(a); c.restore()
    fadetext(c,t,tl+0.7,"parcatikla.com",540,1545,64)

def sure(dosya):
    o=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(dosya)],capture_output=True,text=True,check=True)
    return float(o.stdout.strip())

def kesimler(ses,adet):
    """Sesteki en uzun adet-1 sessizliğin ortasından sahne sınırları: [0, k1, ..., toplam] saniye."""
    T=sure(ses); toplam=T+1.0
    if adet==1: return [0,toplam]
    o=subprocess.run(['ffmpeg','-i',str(ses),'-af','silencedetect=noise=-38dB:d=0.25','-f','null','-'],capture_output=True,text=True)
    bas=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o.stderr)]
    son=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o.stderr)]
    ic=[(a,b) for a,b in zip(bas,son) if a>0.3 and b<T-0.3]
    if len(ic)<adet-1: raise SystemExit(f'Seste {adet-1} sessizlik bulunamadı ({len(ic)} var): KESIM_SN ver ya da sahne sayısını değiştir.')
    sec=sorted(sorted(ic,key=lambda x:x[1]-x[0],reverse=True)[:adet-1])
    return [0]+[round(b-0.12,2) for a,b in sec]+[toplam]

def _plan(slug):
    m=importlib.import_module('videolar.'+slug)
    ses=_KOK/'sesler'/(slug+'.mp3'); ses=ses if ses.exists() else None
    n=len(m.SAHNELER)
    if getattr(m,'KESIM_SN',None): K=list(m.KESIM_SN)
    elif ses: K=kesimler(ses,n)
    else: K=[i*6.0 for i in range(n+1)]   # sessiz: sahne başına 6 sn
    FR=[round(x*FPS) for x in K]
    return m,ses,[(f,(FR[i+1]-FR[i])/FPS) for i,f in enumerate(m.SAHNELER)],K

def frame(fn,t,dur,son=False):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s)
    c.set_source_rgb(*BG); c.paint()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    fn(c,t,dur)
    if not son:
        sc=300/LOGO_W.get_width(); c.save(); c.translate(540-150,105); c.scale(sc,sc); c.set_source_surface(LOGO_W,0,0); c.paint_with_alpha(0.9); c.restore()
        f=cl((t-(dur-0.3))/0.3)
        if f>0: c.set_source_rgba(*BG,f); c.paint()
    return s

def kontrol(slug,klasor='/tmp/kontrol'):
    from PIL import Image
    m,ses,sah,K=_plan(slug); os.makedirs(klasor,exist_ok=True); ims=[]
    for i,(fn,d) in enumerate(sah):
        p=f'{klasor}/{slug}_{i}.png'; frame(fn,d-0.5 if i<len(sah)-1 else d-0.05,d,son=(i==len(sah)-1)).write_to_png(p); ims.append(Image.open(p).resize((360,640)))
    sut=4; sat=(len(ims)+sut-1)//sut; sh=Image.new('RGB',(360*sut,640*sat))
    for i,im in enumerate(ims): sh.paste(im,((i%sut)*360,(i//sut)*640))
    out=f'{klasor}/{slug}.jpg'; sh.save(out,quality=88)
    print('kesimler:',K); print('sureler:',[round(d,2) for _,d in sah]); print(out); return out

def uret(slug,klasor,ad):
    m,ses,sah,K=_plan(slug); os.makedirs(klasor,exist_ok=True); tmp=pathlib.Path('/tmp/cizgi_'+slug); tmp.mkdir(exist_ok=True); parcalar=[]
    for i,(fn,d) in enumerate(sah):
        p=tmp/f'sc{i}.mp4'; q=tmp/f'sc{i}.tmp.mp4'
        pr_=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',str(q)],stdin=subprocess.PIPE)
        for k in range(round(d*FPS)): pr_.stdin.write(bytes(frame(fn,k/FPS,d,son=(i==len(sah)-1)).get_data()))
        pr_.stdin.close()
        if pr_.wait()!=0: raise SystemExit('render hatası')
        os.rename(q,p); parcalar.append(p)
    (tmp/'l.txt').write_text(''.join(f"file '{p}'\n" for p in parcalar))
    sessiz=tmp/'sessiz.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',str(tmp/'l.txt'),'-c','copy',str(sessiz)],check=True)
    video=f'{klasor}/{ad}.mp4'; kapak=f'{klasor}/{ad}_kapak.jpg'; T=sum(d for _,d in sah)
    if ses:
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(sessiz),'-i',str(ses),'-map','0:v','-map','1:a','-c:v','copy','-af','apad','-c:a','aac','-b:a','192k','-ar','44100','-t',f'{T:.3f}','-movflags','+faststart',video],check=True)
    else:
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(sessiz),'-c','copy','-movflags','+faststart',video],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(getattr(m,'KAPAK_SN',3.5)),'-i',video,'-frames:v','1','-q:v','2',kapak],check=True)
    print(video,kapak,round(T,2),'sn','sesli' if ses else 'SESSİZ'); return {'video':video,'cover':kapak,'sure':T,'sesli':bool(ses)}

if __name__=="__main__":
    sys.path.insert(0,str(_KOK))
    if sys.argv[1]=='kontrol': kontrol(sys.argv[2])
    elif sys.argv[1]=='uret': uret(sys.argv[2],sys.argv[3],sys.argv[4])
