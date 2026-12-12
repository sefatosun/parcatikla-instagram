"""Alternatör neden arızalanır? — örnek video (12 Aralık 2026'da yayınlandı)."""
from cizgi import *

def s0(c,t,d=0):
    fadetext(c,t,0.15,"ALTERNATÖR",540,340,130)
    fadetext(c,t,0.9,"neden arızalanır?",540,455,88,ACC)
    cx,cy=540,900
    stroke(c,circ(cx,cy,300,-pi/2,1.5*pi),pr(t,0.3,1.1))
    for i,a in enumerate([-pi/3,pi*0.62,pi*1.12]):
        stroke(c,circ(cx+332*math.cos(a),cy+332*math.sin(a),32),pr(t,0.9+i*0.1,0.5),w=6)
        stroke(c,circ(cx+332*math.cos(a),cy+332*math.sin(a),11),pr(t,1.1+i*0.1,0.4),w=5)
    for i in range(8):
        a=i*pi/4+0.12
        stroke(c,circ(cx,cy,225,a,a+0.5),pr(t,1.0+i*0.06,0.4),w=9)
        stroke(c,circ(cx,cy,180,a+0.05,a+0.45),pr(t,1.2+i*0.06,0.4),DIM,6)
    stroke(c,circ(cx,cy,120),pr(t,1.4,0.6))
    stroke(c,circ(cx,cy,92),pr(t,1.6,0.6),w=5)
    stroke(c,circ(cx,cy,36),pr(t,1.8,0.4),w=6)
    rot=max(0,t-2.0)**1.6*2.2
    spokes(c,cx,cy,44,84,rot,5,pr(t,1.9,0.4))
    for i,(x,y,s) in enumerate([(905,640,1.0),(170,720,0.8),(900,1180,0.75)]):
        tt=t-2.5-i*0.25
        if tt>0: bolt(c,x,y,s*(1+0.06*math.sin(t*9+i)),pr(tt,0,0.35))
    fadetext(c,t,2.6,"5 yaygın sebep",540,1410,72)
    stroke(c,[(380,1445),(700,1445)],pr(t,2.9,0.5),ACC,6)

def s1(c,t,d=0):
    header(c,t,1,"Kömürler aşınır")
    cx,cy=380,880
    stroke(c,circ(cx,cy,170,-pi/2,1.5*pi),pr(t,0.5,0.8))
    stroke(c,circ(cx,cy,62),pr(t,0.9,0.5),w=6)
    spokes(c,cx,cy,84,146,t*3.0,4,pr(t,1.1,0.4),DIM)
    fadetext(c,t,1.2,"bilezik",cx,1120,46,DIM)
    wear=lin(t,2.2,2.2); ln=210-165*wear
    gap=30*pr(t,4.4,0.5)
    for k,yy in enumerate([cy-62,cy+62]):
        xl=cx+math.sqrt(170**2-62**2)+6+gap
        stroke(c,[(560,yy-34),(890,yy-34),(890,yy+34),(560,yy+34)],pr(t,1.0+k*0.15,0.6),DIM,6)
        stroke(c,rect(xl,yy-24,xl+ln,yy+24),pr(t,1.3+k*0.15,0.6),ACC,6,fill=(*ACC,0.28))
        x0=xl+ln; n=9; z=[(x0,yy)]
        for i in range(1,n): z.append((x0+(880-x0)*i/n,yy+(18 if i%2 else -18)))
        z.append((880,yy)); stroke(c,z,pr(t,1.6+k*0.15,0.5),w=5,wb=0)
    fadetext(c,t,1.7,"kömür (fırça)",760,cy-140,46,ACC)
    if t>4.5:
        a=0.6+0.4*math.sin(t*22)
        for yy in (cy-62,cy+62):
            for d in (-0.5,0,0.5):
                stroke(c,[(548+8*math.cos(d),yy+26*math.sin(d)),(548+26*math.cos(d)*0.4+10,yy+44*math.sin(d))],1,RED,5,alpha=a,wb=0)
        fadetext(c,t,4.6,"temas yok!",760,1100,56,RED)
    caption(c,t,1.8,"Fırçalar zamanla kısalır,\nbileziğe değemez olur.\nŞarj kesilir.")

def s2(c,t,d=0):
    header(c,t,2,"Rulman dağılır")
    sh=(4*math.sin(t*47),3*math.sin(t*61)) if t>3.0 else (0,0)
    cx,cy=540+sh[0],880+sh[1]
    stroke(c,circ(cx,cy,285,-pi/2,1.5*pi),pr(t,0.5,0.9))
    stroke(c,circ(cx,cy,238),pr(t,0.8,0.7),w=6)
    stroke(c,circ(cx,cy,130),pr(t,1.0,0.6),w=6)
    stroke(c,circ(cx,cy,86),pr(t,1.2,0.5))
    rot=max(0,t-1.9)*1.1
    for i in range(8):
        a=rot+i*pi/4; bx,by=cx+184*math.cos(a),cy+184*math.sin(a)
        bad=(i==0 and t>2.7)
        stroke(c,circ(bx,by,46),pr(t,1.3+i*0.07,0.4),RED if bad else LINE,6,fill=(*RED,0.3) if bad else None,wb=0)
        if bad: stroke(c,[(bx-22,by-26),(bx-4,by-6),(bx-16,by+6),(bx+10,by+28)],pr(t,2.8,0.3),RED,5,wb=0)
    if t>3.0:
        for s in (-1,1):
            for j,r in enumerate((335,380,425)):
                a=cl(0.5+0.5*math.sin(t*8-j*1.2))*pr(t,3.0,0.4)
                c0=0 if s>0 else pi
                stroke(c,circ(540,880,r,c0-0.32,c0+0.32),1,ACC,6,alpha=a,wb=0)
    caption(c,t,1.7,"İlk işaret: uğultu ve vınlama.\nKilitlenirse kayışı da koparır.")

def s3(c,t,d=0):
    header(c,t,3,"Diyot ve konjektör yanar")
    cx,cy=540,930
    A=lambda v: math.radians(200+(v-11)/6*140)
    stroke(c,circ(cx,cy,300,A(11),A(17)),pr(t,0.5,0.9))
    stroke(c,circ(cx,cy,338,A(13.8),A(14.5)),pr(t,1.3,0.4),GRN,14,wb=0)
    for i,v in enumerate(range(11,18)):
        a=A(v)
        stroke(c,[(cx+268*math.cos(a),cy+268*math.sin(a)),(cx+300*math.cos(a),cy+300*math.sin(a))],pr(t,0.9+i*0.05,0.3),w=6,wb=0)
        if v in (12,14,16): fadetext(c,t,1.1+i*0.05,str(v),cx+222*math.cos(a),cy+222*math.sin(a)+16,50,DIM)
    v=11+3.2*pr(t,1.2,0.8)
    v+=2.1*pr(t,3.9,0.7)-4.1*pr(t,6.3,0.7)
    v+=0.05*math.sin(t*14)
    col=GRN if 13.8<=v<=14.5 else RED
    if t<2.0: col=LINE if v<13.8 else GRN
    a=A(v)
    stroke(c,[(cx,cy),(cx+250*math.cos(a),cy+250*math.sin(a))],pr(t,1.0,0.3),col,9,wb=0)
    stroke(c,circ(cx,cy,20),pr(t,1.0,0.3),col,6,fill=(*BG,1),wb=0)
    if t>1.3:
        text(c,("%.1f V"%v).replace(".",","),cx,cy+120,96,col,pr(t,1.3,0.4))
    lab=None
    if 4.2<t<6.3: lab="aşırı şarj"
    if t>6.7: lab="şarj yok"
    if lab: text(c,lab,cx,cy+190,56,RED)
    for i,x in enumerate((330,540,750)):
        y=1215; p=pr(t,1.6+i*0.15,0.5); bad=(i==1 and t>1.9)
        k=RED if bad else LINE
        stroke(c,[(x-80,y),(x-30,y)],p,k,6,wb=0); stroke(c,[(x+30,y),(x+80,y)],p,k,6,wb=0)
        stroke(c,[(x-30,y-34),(x+30,y),(x-30,y+34),(x-30,y-34)],p,k,6,wb=0)
        stroke(c,[(x+30,y-34),(x+30,y+34)],p,k,6,wb=0)
        if bad:
            q=pr(t,1.9,0.3)
            stroke(c,[(x-48,y-48),(x+48,y+48)],q,RED,8,wb=0); stroke(c,[(x+48,y-48),(x-48,y+48)],q,RED,8,wb=0)
    caption(c,t,2.6,"Sağlıklı şarj: 13,8 – 14,5 V\nAltı da üstü de arıza demek.")

def belt(c1,r1,c2,r2,sag=0):
    a=math.atan2(c2[1]-c1[1],c2[0]-c1[0]); d=math.hypot(c2[0]-c1[0],c2[1]-c1[1]); b=math.acos((r1-r2)/d)
    P=lambda c,r,an:(c[0]+r*math.cos(an),c[1]+r*math.sin(an))
    p1,p2=P(c1,r1,a-b),P(c2,r2,a-b)
    pts=[]
    n=30; nx,ny=math.cos(a-b),math.sin(a-b)
    for i in range(n+1):
        u=i/n; o=-sag*math.sin(pi*u)
        pts.append((p1[0]+(p2[0]-p1[0])*u+nx*o,p1[1]+(p2[1]-p1[1])*u+ny*o))
    pts+=circ(c2[0],c2[1],r2,a-b,a+b)
    pts+=[P(c1,r1,a+b)]
    pts+=circ(c1[0],c1[1],r1,a+b,a-b+2*pi)
    return pts
def s4(c,t,d=0):
    header(c,t,4,"Kayış gevşer, kayar")
    c1,r1=(370,1010),190; c2,r2=(770,720),96
    stroke(c,circ(*c1,r1-14),pr(t,0.5,0.7)); stroke(c,circ(*c1,40),pr(t,0.9,0.4),w=6)
    stroke(c,circ(*c2,r2-14),pr(t,0.7,0.6)); stroke(c,circ(*c2,24),pr(t,1.0,0.4),w=6)
    slip=pr(t,3.0,1.2)
    r1a=max(0,t-1.8)*2.4
    r2a=r1a*2.0 - 2*2.4*max(0,t-3.0)*0.75*slip
    spokes(c,*c1,52,r1-30,r1a,5,pr(t,1.2,0.4))
    spokes(c,*c2,34,r2-28,r2a,3,pr(t,1.3,0.4),RED if t>3.3 else LINE)
    sag=(26+12*math.sin(t*13))*slip
    stroke(c,belt(c1,r1,c2,r2,sag),pr(t,1.2,1.0),ACC,10,wb=0)
    fadetext(c,t,1.6,"krank",c1[0],c1[1]+270,46,DIM)
    fadetext(c,t,1.7,"alternatör",c2[0]+10,c2[1]-150,46,DIM)
    if t>3.3:
        al=0.5+0.5*math.sin(t*20)
        for j in range(3):
            an=-0.9+j*0.35
            stroke(c,[(c2[0]+(r2+26)*math.cos(an),c2[1]+(r2+26)*math.sin(an)),(c2[0]+(r2+62)*math.cos(an),c2[1]+(r2+62)*math.sin(an))],1,RED,6,alpha=al,wb=0)
        fadetext(c,t,3.4,"kayıyor!",930,870,54,RED,maxw=260)
    caption(c,t,2.2,"Alternatör yeterince dönemez,\nşarj düşer.")

def s5(c,t,d=0):
    header(c,t,5,"Zayıf akü alternatörü yorar")
    stroke(c,rect(130,800,500,1050),pr(t,0.5,0.9))
    stroke(c,rect(190,762,260,800),pr(t,1.0,0.4),w=6); stroke(c,rect(370,762,440,800),pr(t,1.1,0.4),w=6)
    fadetext(c,t,1.3,"+",225,750,60,DIM); fadetext(c,t,1.35,"–",405,750,60,DIM)
    for i in range(4):
        x=165+i*80; p=pr(t,1.3+i*0.08,0.4)
        on=(i==0)
        blink=0.35+0.65*(0.5+0.5*math.sin(t*7)) if t>2.5 else 1
        stroke(c,rect(x,850,x+60,1000),p,RED if on else DIM,5,fill=(*RED,0.55*blink) if on else None,wb=0)
    fadetext(c,t,1.6,"akü",200,1120,46,DIM)
    cx,cy=810,925
    stroke(c,circ(cx,cy,135,-pi/2,1.5*pi),pr(t,0.7,0.8))
    stroke(c,circ(cx,cy,54),pr(t,1.1,0.5),w=6)
    spokes(c,cx,cy,22,44,t*5,3,pr(t,1.3,0.3))
    for i in range(6):
        a=i*pi/3+0.2; stroke(c,circ(cx,cy,98,a,a+0.55),pr(t,1.2+i*0.05,0.3),w=7,wb=0)
    wire=[(cx,cy+135),(cx,1230),(315,1230),(315,1050)]
    stroke(c,wire,pr(t,1.6,0.8),ACC,6,wb=0)
    if t>2.4:
        W_=dense(wire,6); n=len(W_)
        for k in range(7):
            i=int(((t*0.45+k/7)%1)*(n-1)); x,y=W_[i]
            c.arc(x,y,9,0,2*pi); c.set_source_rgba(*ACC,pr(t,2.4,0.4)); c.fill()
    if t>3.0:
        for j,x in enumerate((750,810,870)):
            ph=t*4+j; pts=[(x+12*math.sin(ph+i*0.7),770-i*12) for i in range(10)]
            stroke(c,pts,pr(t,3.0+j*0.15,0.5),RED,6,wb=0)
        fadetext(c,t,3.3,"tam yük, aşırı ısı",cx-20,590,50,RED,maxw=420)
    caption(c,t,2.2,"Bitik aküyü doldurmak için\ndurmadan tam yükte çalışır.\nIsınır ve yanar.")

def s6(c,t,d=0):
    kapanis(c,t,"Bu belirtilere dikkat",["Akü ikaz lambası yanıyor","Farlar kısılıp açılıyor","Motordan uğultu geliyor","Akü sık sık bitiyor"],"Alternatörünü kontrol ettir.",t_logo=4.5)

SAHNELER=[s0,s1,s2,s3,s4,s5,s6]
KESIM_SN=[0,4.2,9.98,16.3,25.14,30.22,37.4,45.4]
KAPAK_SN=3.5
