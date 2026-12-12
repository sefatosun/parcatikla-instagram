"""Şablon video: sahneleri takvim.json kaydındaki `sablon` verisinden kurar (ikon kütüphanesiyle).
sablon = {baslik, alt, ikon, kanca, bolumler:[{baslik, ikon, vurgu, etiket, metin}], kapanis:{baslik, maddeler, cagri}}
Bölüm sayısı + 2 = seslendirmedeki [pause] ile ayrılmış bölüm sayısı."""
from types import SimpleNamespace
from cizgi import *
RENK={'kirmizi':RED,'yesil':GRN,'turuncu':ACC,'beyaz':LINE}

def kur(v):
    S=v['sablon']
    def giris(c,t,d=0):
        fadetext(c,t,0.1,S['baslik'],540,340,118)
        fadetext(c,t,1.0,S['alt'],540,450,76,ACC)
        ikon(c,S['ikon'],540,900,560,pr(t,0.3,1.3),w=8)
        if t>1.6:
            for i,(x,y,s_) in enumerate([(170,640,0.9),(905,700,0.8),(880,1150,0.7)]): bolt(c,x,y,s_*(1+0.06*math.sin(t*9+i)),pr(t,1.6+i*0.2,0.35))
        fadetext(c,t,max(1.8,d*0.5),S['kanca'],540,1400,64)
    def bolum(i,B):
        def f(c,t,d=0):
            header(c,t,i+1,B['baslik'])
            tv=max(1.4,d*0.42); vr=RENK[B.get('vurgu','kirmizi')]; aktif=t>tv
            ikon(c,B['ikon'],540,880,470,pr(t,0.5,1.1),col=vr if aktif else LINE,w=8)
            if aktif and B.get('vurgu','kirmizi')=='kirmizi':
                stroke(c,circ(540,880,300),1,RED,6,alpha=(0.35+0.35*math.sin(t*8))*pr(t,tv,0.4),wb=0)
            if B.get('etiket'): fadetext(c,t,tv,B['etiket'],540,1245,60,vr)
            caption(c,t,max(1.0,d*0.25),B['metin'])
        return f
    def son(c,t,d=0):
        K=S['kapanis']; kapanis(c,t,K['baslik'],K['maddeler'],K.get('cagri',"Parçası ParçaTıkla'da."),t_logo=max(2.4,min(3.0,d-2.6)))
    return SimpleNamespace(SAHNELER=[giris]+[bolum(i,B) for i,B in enumerate(S['bolumler'])]+[son],KAPAK_SN=S.get('kapak_sn',2.6),KESIM_SN=None)
