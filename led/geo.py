import math
W='#FFF3DC'; R='#E8452F'
def st(d,c,sw,extra=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def chapeu_oculos(c1,c2,sw=9):
    # aba: elipse rx220 ry36, escondendo o trecho de trás que fica atrás da copa
    rx,ry,cx=220,36,115; yb=-ry*math.sqrt(1-(cx/rx)**2)
    aba=f'M{cx},{yb:.1f} A{rx},{ry} 0 1 1 {-cx},{yb:.1f}'
    copa=f'M{-cx},{yb:.1f} C-112,-80 -98,-122 -40,-128 Q0,-112 40,-128 C98,-122 112,-80 {cx},{yb:.1f}'
    faixa=f'M{-cx+3},{yb-26:.1f} Q0,{yb-14:.1f} {cx-3},{yb-26:.1f}'
    lente=lambda x0,s: f'M{x0},62 L{x0+s*104},56 C{x0+s*104},96 {x0+s*86},120 {x0+s*52},120 C{x0+s*18},120 {x0},98 {x0},62 Z'
    ponte='M-16,64 Q0,54 16,64'
    return st(aba,c1,sw)+st(copa,c1,sw)+st(faixa,c2,sw)+st(lente(-16,-1),c2,sw)+st(lente(16,1),c2,sw)+st(ponte,c2,sw)
def sol(c1,c2,sw=9,r=150):
    arco=f'M{-r},0 A{r},{r} 0 0 1 {r},0'
    s=st(arco,c2,sw)
    for i,y in enumerate((-40,-85)):
        w=math.sqrt(r*r-y*y)+40
        d=f'M{-w:.0f},{y}'; n=6; step=2*w/n
        for k in range(n): d+=f' q{step/2:.1f},{(-14 if k%2==0 else 14)} {step:.1f},0'
        s+=st(d,c1,sw)
    s+=st(f'M{-r-60},0 L{r+60},0',c1,sw)
    return s
def ce(c1,c2,sw=9,r=150):
    return f'<circle r="{r}" fill="none" stroke="{c2}" stroke-width="{sw}"/>'+\
      f'<text y="62" text-anchor="middle" font-family="Alfa Slab One" font-size="200" fill="none" stroke="{c1}" stroke-width="{sw*0.7:.1f}" stroke-linejoin="round">Ç</text>'
if __name__=='__main__':
    f=lambda g,x,y:f'<g transform="translate({x},{y})">{g}</g>'
    open('geo_teste.html','w',encoding='utf-8').write('<!doctype html><html><head><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&display=block" rel="stylesheet"></head><body style="margin:0"><svg width="1500" height="500" style="background:#16130f">'+f(chapeu_oculos(W,R),260,260)+f(sol(W,R),760,330)+f(ce(W,R),1250,250)+'</svg></body></html>')
