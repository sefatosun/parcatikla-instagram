"""Marş basmıyor: akü mü, marş motoru mu? — sesler/mars-basmiyor.mp3 (6 bölüm)."""
from cizgi import *

def mars_motoru(c,t,t0=0.5,vurgu=None):
    """Marş motoru: gövde + üstte otomatik + burunda dişli. vurgu: 'otomatik' | 'disli' | None"""
    ko=RED if vurgu=='otomatik' else LINE; kd=RED if vurgu=='disli' else LINE
    stroke(c,rect(300,860,700,1060),pr(t,t0,0.8))                 # gövde
    stroke(c,[(300,860),(260,890),(260,1030),(300,1060)],pr(t,t0+0.3,0.5),w=6)
    stroke(c,rect(360,740,640,840),pr(t,t0+0.4,0.6),ko,7)        # otomatik
    stroke(c,[(640,790),(700,790)],pr(t,t0+0.7,0.3),ko,6,wb=0)
    stroke(c,[(700,900),(800,920),(800,1000),(700,1020)],pr(t,t0+0.6,0.5),w=6)  # burun
    stroke(c,disli(850,960,46,9,t*2.0),pr(t,t0+0.9,0.5),kd,6,wb=0)
    stroke(c,circ(850,960,14),pr(t,t0+1.0,0.3),kd,5,wb=0)

def s0(c,t,d=0):
    fadetext(c,t,0.1,"MARŞ BASMIYOR",540,340,118)
    fadetext(c,t,2.3,"akü mü, marş motoru mu?",540,450,76,ACC)
    cx,cy=540,860; rot=min(1.0,pr(t,0.6,0.7))*1.1-0.3*pr(t,1.5,0.4)
    c.save(); c.translate(cx,cy); c.rotate(rot); c.translate(-cx,-cy)       # anahtar
    stroke(c,circ(cx,cy-190,95,-pi/2,1.5*pi),pr(t,0.2,0.6))
    stroke(c,circ(cx,cy-205,26),pr(t,0.4,0.3),w=6)
    stroke(c,[(cx-26,cy-98),(cx-26,cy+210),(cx,cy+245),(cx+26,cy+210),(cx+26,cy+150),(cx+62,cy+150),(cx+62,cy+110),(cx+26,cy+110),(cx+26,cy+60),(cx+52,cy+60),(cx+52,cy+20),(cx+26,cy+20),(cx+26,cy-98)],pr(t,0.4,0.7))
    c.restore()
    if 1.3<t<4.6:
        a=0.5+0.5*math.sin(t*10)
        for i,(x,y) in enumerate([(250,760),(830,760)]): text(c,"?",x,y,150,RED,a if i==0 else 1-a)
    ses_dalgasi(c,t,760,1180,4.7,n=3,yon=0); ses_dalgasi(c,t,320,1180,4.7,n=3,yon=pi)
    fadetext(c,t,4.7,"sesi dinle",540,1200,84)
    fadetext(c,t,5.6,"cevap orada",540,1400,64,ACC)

def s1(c,t,d=0):
    header(c,t,1,"Tık tık tık: akü zayıf")
    aku(c,t,355,800,t0=0.5,dolu=1)
    for i in range(3):
        tt=t-1.0-i*0.28
        if tt>0:
            a=pr(tt,0,0.15)*(1 if t<3.2 else 0.55+0.45*math.sin(t*14+i*2))
            text(c,"tık",330+i*210,690,88,ACC,a)
    fadetext(c,t,3.4,"güç yetmiyor",540,1180,60,RED)
    caption(c,t,4.2,"Marş otomatiği çekiyor ama\nmotoru çevirecek güç yok.")

def s2(c,t,d=0):
    header(c,t,2,"Tek tık: otomatik ya da kömür")
    mars_motoru(c,t,0.5,vurgu='otomatik' if t>2.6 else None)
    if t>1.0: text(c,"TIK",200,700,110,ACC,pr(t,1.0,0.15)*cl(1.6-(t-1.0)*0.25))
    fadetext(c,t,2.9,"marş otomatiği",500,700,52,RED)
    if t>4.2:
        stroke(c,rect(430,930,470,990),pr(t,4.2,0.3),RED,5,fill=(*RED,0.3),wb=0); stroke(c,rect(530,930,570,990),pr(t,4.3,0.3),RED,5,fill=(*RED,0.3),wb=0)
        fadetext(c,t,4.4,"kömürler",500,1130,52,RED)
    caption(c,t,2.2,"Tek tık gelip motor dönmüyorsa\nşüpheli bu ikisi.")

def s3(c,t,d=0):
    header(c,t,3,"Vınlıyor ama çevirmiyor")
    stroke(c,circ(760,1700,820,-pi*0.78,-pi*0.42),pr(t,0.5,0.8),w=7)          # volan (yay)
    for i in range(9):
        a=-pi*0.76+i*0.13; r0,r1=820,850
        stroke(c,[(760+r0*math.cos(a),1700+r0*math.sin(a)),(760+r1*math.cos(a),1700+r1*math.sin(a))],pr(t,0.9+i*0.04,0.3),w=7,wb=0)
    fadetext(c,t,1.2,"volan dişlisi",760,1090,46,DIM)
    stroke(c,disli(330,800,90,10,t*9.0),pr(t,0.7,0.5),ACC,7,wb=0); stroke(c,circ(330,800,26),pr(t,0.9,0.3),ACC,6,wb=0)
    fadetext(c,t,1.4,"marş dişlisi",330,650,46,ACC)
    ses_dalgasi(c,t,330,800,1.6,n=3,r0=140,yon=pi)
    if t>2.6:
        a=0.5+0.5*math.sin(t*9)
        stroke(c,[(450,860),(520,900)],1,RED,6,alpha=a,wb=0); stroke(c,[(470,820),(545,850)],1,RED,6,alpha=a,wb=0)
        fadetext(c,t,2.7,"kavramıyor",560,800,58,RED,align='l',maxw=420)
    caption(c,t,2.4,"Marş dönüyor, motor dönmüyor:\nmarş dişlisi kavramıyor.")

def s4(c,t,d=0):
    header(c,t,4,"Hiç ses yoksa")
    aku(c,t,140,830,t0=0.5,dolu=3,kirmizi=False)
    if t>2.0:
        a=0.55+0.45*math.sin(t*8)
        stroke(c,circ(235,811,62),pr(t,2.0,0.4),RED,7,alpha=a,wb=0); stroke(c,circ(415,811,62),pr(t,2.2,0.4),RED,7,alpha=a,wb=0)
        fadetext(c,t,2.3,"kutup başları",325,700,52,RED)
    stroke(c,rect(700,850,900,1040),pr(t,0.9,0.6))                              # röle
    for i,x in enumerate((740,800,860)): stroke(c,[(x,1040),(x,1090)],pr(t,1.3+i*0.08,0.3),w=6,wb=0)
    stroke(c,[(740,950),(800,950),(850,905)],pr(t,1.4,0.4),ACC,6,wb=0)
    fadetext(c,t,3.6,"marş rölesi",800,800,52,RED if t>3.6 else LINE)
    caption(c,t,2.0,"Önce akü kutup başlarına\nve marş rölesine bak.")

def s5(c,t,d=0):
    kapanis(c,t,"Sesine göre teşhis",["Tık tık tık: akü","Tek tık: otomatik, kömür","Vınlama: marş dişlisi","Ses yok: kutup başı, röle"],"Parçası ParçaTıkla'da.",t_logo=3.0)

SAHNELER=[s0,s1,s2,s3,s4,s5]
KAPAK_SN=3.6
