"""Dizel soğukta geç çalışıyorsa: kızdırma bujisi — sesler/kizdirma-bujisi.mp3 (6 bölüm)."""
from cizgi import *
SARI=(1.0,0.82,0.2); MAVI=(0.45,0.72,1.0)

def kar(c,cx,cy,r,p,col=LINE,w=6):
    for i in range(6):
        a=i*pi/3; x1,y1=cx+r*math.cos(a),cy+r*math.sin(a)
        stroke(c,[(cx,cy),(x1,y1)],p,col,w,wb=0)
        for s in (-1,1):
            b=a+s*0.6; mx,my=cx+0.62*r*math.cos(a),cy+0.62*r*math.sin(a)
            stroke(c,[(mx,my),(mx+0.28*r*math.cos(b),my+0.28*r*math.sin(b))],p,col,w-1,wb=0)

def silindir(c,t,t0,piston_y,hava=DIM,dolgu=0.0):
    """Silindir kesiti: duvarlar x=380..700, üst y=720; piston_y pistonun üst yüzü."""
    stroke(c,[(380,1180),(380,720),(700,720),(700,1180)],pr(t,t0,0.8))
    if dolgu>0:
        c.rectangle(388,728,304,max(0,piston_y-732)); c.set_source_rgba(*hava,dolgu*pr(t,t0+0.6,0.4)); c.fill()
    stroke(c,rect(392,piston_y,688,piston_y+110),pr(t,t0+0.4,0.5),w=7)
    for k in (28,52): stroke(c,[(392,piston_y+k),(688,piston_y+k)],pr(t,t0+0.6,0.3),DIM,4,wb=0)
    stroke(c,[(540,piston_y+110),(540,1240)],pr(t,t0+0.7,0.3),w=9,wb=0)

def buji(c,x,y,p,col=LINE,uc=None,olcek=1.0):
    """Kızdırma bujisi: (x,y) üst nokta, aşağı doğru. uc: uç rengi (kızarmış)."""
    s=olcek
    stroke(c,rect(x-10*s,y,x+10*s,y+40*s),p,col,5,wb=0)
    stroke(c,rect(x-26*s,y+40*s,x+26*s,y+80*s),p,col,6,wb=0)
    stroke(c,rect(x-16*s,y+80*s,x+16*s,y+170*s),p,col,6,wb=0)
    stroke(c,[(x-9*s,y+170*s),(x-9*s,y+270*s),(x,y+290*s),(x+9*s,y+270*s),(x+9*s,y+170*s)],p,uc or col,7,fill=(*(uc),0.45) if uc else None,wb=0)

def s0(c,t,d=0):
    fadetext(c,t,0.1,"DİZEL GEÇ ÇALIŞIYOR",540,340,104)
    fadetext(c,t,3.6,"sebep: kızdırma bujisi",540,450,78,ACC)
    stroke(c,[(500,700),(500,1040)],pr(t,0.3,0.6),w=7,wb=0); stroke(c,[(580,700),(580,1040)],pr(t,0.3,0.6),w=7,wb=0)   # termometre
    stroke(c,circ(540,700,40,pi,2*pi),pr(t,0.5,0.3),w=7,wb=0); stroke(c,circ(540,1090,78,-pi*0.34,pi*1.34),pr(t,0.6,0.5),w=7,wb=0)
    c.arc(540,1090,52,0,2*pi); c.set_source_rgba(*MAVI,pr(t,0.9,0.4)); c.fill()
    c.rectangle(524,960,32,90); c.set_source_rgba(*MAVI,pr(t,0.9,0.4)); c.fill()
    for i in range(5): stroke(c,[(600,740+i*56),(630,740+i*56)],pr(t,0.8+i*0.05,0.2),DIM,5,wb=0)
    kar(c,250,800,80,pr(t,0.9,0.6),MAVI); kar(c,840,900,64,pr(t,1.1,0.6),MAVI,5); kar(c,800,700,38,pr(t,1.3,0.5),DIM,4)
    if t>1.6:
        for j in range(3):
            a=cl(0.5+0.5*math.sin(t*10-j*1.3)); text(c,"vın",250+j*40,1040+j*60,58,DIM,a*pr(t,1.6,0.4))
    fadetext(c,t,1.8,"soğuk sabah, uzun marş",540,1400,60)

def s1(c,t,d=0):
    header(c,t,1,"Dizelde ateşleme bujisi yok")
    sik=pr(t,2.6,1.6); py=1000-190*sik
    sicak=(DIM[0]+(ACC[0]-DIM[0])*sik,DIM[1]+(ACC[1]-DIM[1])*sik,DIM[2]+(ACC[2]-DIM[2])*sik)
    silindir(c,t,0.5,py,hava=sicak,dolgu=0.25+0.45*sik)
    text(c,"hava",540,860-90*sik,52,sicak,pr(t,1.4,0.45)*(1-pr(t,3.4,0.5)))
    if sik>0.2:
        for x in (300,780): stroke(c,[(x,1130),(x,930)],pr(t,2.6,0.5),ACC,7,wb=0)
        stroke(c,[(280,960),(300,925),(320,960)],pr(t,2.9,0.3),ACC,7,wb=0); stroke(c,[(760,960),(780,925),(800,960)],pr(t,2.9,0.3),ACC,7,wb=0)
    if t>4.2:
        a=0.6+0.4*math.sin(t*16); bolt(c,540,640,0.8,pr(t,4.2,0.3)); text(c,"yanma",610,665,64,RED,a,align='l')
    caption(c,t,2.4,"Yakıt, sıkışan havanın\nısısıyla yanar.")

def s2(c,t,d=0):
    header(c,t,2,"Soğukta bu ısı yetmez")
    isi=pr(t,3.0,1.6)
    hava=(MAVI[0]+(ACC[0]-MAVI[0])*isi,MAVI[1]+(ACC[1]-MAVI[1])*isi,MAVI[2]+(ACC[2]-MAVI[2])*isi)
    silindir(c,t,0.5,900,hava=hava,dolgu=0.3+0.3*isi)
    uc=(1.0,0.45+0.2*math.sin(t*9),0.15) if t>3.0 else None
    buji(c,540,470,pr(t,2.2,0.6),uc=uc,olcek=1.0)
    c.set_source_rgb(*BG)
    fadetext(c,t,2.4,"kızdırma bujisi",760,560,50,ACC,align='l',maxw=280)
    if t>3.0:
        for j in range(3): stroke(c,circ(540,750,26+j*26),1,ACC,5,alpha=cl(0.5+0.5*math.sin(t*8-j*1.2))*isi,wb=0)
    if t<3.0: kar(c,250,900,54,pr(t,0.9,0.5),MAVI,5)
    caption(c,t,2.6,"Kızdırma bujisi yanma odasını\nbirkaç saniyede ısıtır.")

def s3(c,t,d=0):
    header(c,t,3,"Bujilerden biri bozulursa")
    for i,x in enumerate((240,440,640,840)):
        bozuk=(i==2); p=pr(t,0.5+i*0.12,0.5)
        uc=None if bozuk else (1.0,0.5,0.15)
        buji(c,x,600,p,col=RED if (bozuk and t>1.6) else LINE,uc=uc if t>1.0 else None,olcek=0.85)
        if bozuk and t>1.6:
            q=pr(t,1.6,0.3); stroke(c,[(x-46,740),(x+46,832)],q,RED,8,wb=0); stroke(c,[(x+46,740),(x-46,832)],q,RED,8,wb=0)
    for i,s_ in enumerate(["geç çalışır","ilk dakikalarda titrer","beyaz duman atar"]):
        t0=2.6+i*1.3; y=980+i*96
        stroke(c,circ(250,y-18,13),pr(t,t0,0.2),RED,6,fill=(*RED,0.9),wb=0)
        fadetext(c,t,t0,s_,300,y,62,align='l',maxw=640)
    if t>5.4:
        for j,x in enumerate((800,850,900)):
            ph=t*3+j; stroke(c,[(x+14*math.sin(ph+i*0.6),1230-i*14) for i in range(10)],pr(t,5.4+j*0.15,0.6),LINE,6,alpha=0.8,wb=0)

def s4(c,t,d=0):
    header(c,t,4,"Sarı spiral ışık")
    stroke(c,rect(250,740,830,1100),pr(t,0.5,0.9))
    yan=1.0 if t<2.6 else (1.0 if math.sin(t*9)>0 else 0.18)
    pts=[]
    for i in range(0,161):
        u=i/160; x=360+360*u; ang=u*2*pi*4.0
        pts.append((x+46*math.sin(ang),920-74*math.cos(ang)))
    stroke(c,[(300,846)]+pts+[(780,846)],pr(t,1.0,1.0),SARI,10,alpha=yan,wb=0)
    fadetext(c,t,2.7,"yanıp sönüyor",540,1190,58,SARI)
    caption(c,t,3.0,"Kızdırma sistemini\nkontrol ettir.")

def s5(c,t,d=0):
    kapanis(c,t,"Kızdırma bujisi",["Geç çalışma","İlk dakikalarda titreme","Beyaz duman","Sarı spiral ışık"],"Parçası ParçaTıkla'da.",t_logo=3.0)

SAHNELER=[s0,s1,s2,s3,s4,s5]
KAPAK_SN=3.0
