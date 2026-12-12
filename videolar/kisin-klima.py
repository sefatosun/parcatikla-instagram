"""Kışın klimayı neden çalıştırmalısın? — sesler/kisin-klima.mp3 (6 bölüm)."""
from cizgi import *

def kar(c,cx,cy,r,p,col=LINE,w=6):
    for i in range(6):
        a=i*pi/3; x1,y1=cx+r*math.cos(a),cy+r*math.sin(a)
        stroke(c,[(cx,cy),(x1,y1)],p,col,w,wb=0)
        for s in (-1,1):
            b=a+s*0.6; mx,my=cx+0.62*r*math.cos(a),cy+0.62*r*math.sin(a)
            stroke(c,[(mx,my),(mx+0.28*r*math.cos(b),my+0.28*r*math.sin(b))],p,col,w-1,wb=0)

def s0(c,t,d=0):
    fadetext(c,t,0.1,"KIŞIN KLİMA",540,340,128)
    fadetext(c,t,1.0,"neden çalıştırmalısın?",540,450,78,ACC)
    stroke(c,circ(540,880,250,-pi/2,1.5*pi),pr(t,0.3,0.9))
    stroke(c,circ(540,880,205),pr(t,0.7,0.6),DIM,5)
    kar(c,540,840,95,pr(t,0.9,0.6))
    fadetext(c,t,1.2,"A/C",540,1040,84)
    for i,(x,y,r) in enumerate([(190,700,44),(890,760,36),(860,1130,48),(220,1100,34)]):
        kar(c,x,y+12*math.sin(t*1.5+i),r,pr(t,1.0+i*0.2,0.5),DIM,4)
    if t>2.1:
        a=0.6+0.4*math.sin(t*9)
        stroke(c,[(380,720),(700,1040)],pr(t,2.1,0.35),RED,10,alpha=a,wb=0)
    fadetext(c,t,2.3,"kompresör için kötü haber",540,1400,62,RED)

def s1(c,t,d=0):
    header(c,t,1,"Keçeler kurur, gaz kaçar")
    hat=[(260,760),(820,760),(820,1120),(260,1120),(260,760)]
    stroke(c,hat,pr(t,0.5,1.0),w=8)
    D=dense(hat,6); n=len(D); dur=t>3.0
    for k in range(10):
        u=((0 if dur else t*0.18)+(3.0*0.18 if dur else 0)+k/10)%1; x,y=D[int(u*(n-1))]
        c.arc(x,y,10,0,2*pi); c.set_source_rgba(*(DIM if dur else ACC),pr(t,1.0,0.4)); c.fill()
    fadetext(c,t,1.2,"gaz + yağ",540,960,56,ACC if not dur else DIM)
    kc=RED if t>4.2 else LINE
    stroke(c,circ(820,940,46),pr(t,1.4,0.4),kc,9,wb=0); stroke(c,circ(820,940,24),pr(t,1.5,0.3),kc,5,wb=0)
    fadetext(c,t,1.7,"keçe",925,955,46,kc,align='l',maxw=130)
    if t>4.2:
        stroke(c,[(800,900),(815,925),(798,940),(820,975)],pr(t,4.2,0.3),RED,5,wb=0)
        for j,x in enumerate((880,915,950)):
            ph=t*4+j; stroke(c,[(x+10*math.sin(ph+i*0.7),880-i*11) for i in range(9)],pr(t,4.8+j*0.15,0.5),RED,5,wb=0)
    fadetext(c,t,3.1,"aylarca çalışmadı",540,1050,48,DIM)
    caption(c,t,2.4,"Yağ dolaşmazsa keçeler kurur,\nsistem gaz kaçırmaya başlar.")

def s2(c,t,d=0):
    header(c,t,2,"Kompresör yağsız döner")
    stroke(c,rect(330,780,760,1080),pr(t,0.5,0.8))
    for i in range(5): stroke(c,[(390+i*78,800),(390+i*78,1060)],pr(t,0.9+i*0.05,0.3),DIM,5,wb=0)
    don=max(0,t-1.4)*5.0
    stroke(c,circ(260,930,120),pr(t,0.7,0.6)); stroke(c,circ(260,930,36),pr(t,0.9,0.3),w=6)
    spokes(c,260,930,46,104,don,5,pr(t,1.0,0.4))
    stroke(c,rect(430,720,500,780),pr(t,1.1,0.3),w=6); stroke(c,rect(590,720,660,780),pr(t,1.2,0.3),w=6)
    if t>2.6:
        a=0.5+0.5*math.sin(t*18)
        for j in range(4):
            an=-0.9+j*0.6; stroke(c,[(260+136*math.cos(an),930+136*math.sin(an)),(260+176*math.cos(an),930+176*math.sin(an))],1,RED,6,alpha=a,wb=0)
        fadetext(c,t,2.7,"yağsız = aşınma",545,1170,58,RED)
    caption(c,t,2.0,"Uzun süre yatan kompresör\nilk çalıştırmada aşınır.")

def s3(c,t,d=0):
    header(c,t,3,"Buğuyu en hızlı klima açar")
    cam=[(250,1100),(330,760),(750,760),(830,1100),(250,1100)]
    stroke(c,cam,pr(t,0.5,0.9))
    acik=pr(t,2.6,1.6)
    for r in range(5):
        y=810+r*62; x0=330-(y-760)*0.235+30; x1=750+(y-760)*0.235-30
        sol=x0+(x1-x0)*acik
        if sol<x1-8:
            pts=[(x,y+10*math.sin(x*0.05+r)) for x in range(int(sol),int(x1),14)]
            stroke(c,pts,pr(t,0.9+r*0.08,0.4),DIM,7,alpha=0.9,wb=0)
    fadetext(c,t,1.2,"buğu",540,720,50,DIM if acik<0.9 else GRN)
    if t>2.6:
        for j,x in enumerate((400,540,680)):
            ph=t*5+j; stroke(c,[(x+10*math.sin(ph+i*0.7),1190-i*10) for i in range(8)],pr(t,2.6+j*0.1,0.4),ACC,6,wb=0)
        fadetext(c,t,2.8,"kuru hava",540,1260,52,ACC)
    caption(c,t,1.8,"Klima havadaki nemi alır;\ncam hemen açılır.")

def s4(c,t,d=0):
    fadetext(c,t,0.1,"Çözüm basit",540,400,104)
    stroke(c,[(330,440),(750,440)],pr(t,0.3,0.5),ACC,6)
    stroke(c,circ(540,880,240,-pi/2,1.5*pi),pr(t,0.4,0.8))
    for i in range(12):
        a=i*pi/6; stroke(c,[(540+208*math.cos(a),880+208*math.sin(a)),(540+232*math.cos(a),880+232*math.sin(a))],pr(t,0.8+i*0.03,0.2),w=6,wb=0)
    sw=pr(t,2.4,1.4)*(pi/3)
    if sw>0.01:
        c.new_path(); c.move_to(540,880); c.arc(540,880,200,-pi/2,-pi/2+sw); c.close_path(); c.set_source_rgba(*ACC,0.3); c.fill()
    stroke(c,[(540,880),(540,700)],pr(t,1.0,0.3),w=8,wb=0)
    stroke(c,[(540,880),(540+190*math.cos(-pi/2+sw),880+190*math.sin(-pi/2+sw))],pr(t,1.1,0.3),ACC,8,wb=0)
    fadetext(c,t,1.2,"haftada 1 kez",540,1250,92)
    fadetext(c,t,2.5,"10 dakika",540,1380,110,ACC)
    fadetext(c,t,3.4,"kışın da klimayı çalıştır",540,1500,56)

def s5(c,t,d=0):
    kapanis(c,t,"Kışın da klima",["Keçeler kurumasın","Kompresör yağlansın","Camlar buğulanmasın"],"Parçası ParçaTıkla'da.",t_logo=2.6)

SAHNELER=[s0,s1,s2,s3,s4,s5]
KAPAK_SN=2.0
