import math
W='#FFF3DC'; R='#E8452F'
def st(d,c,sw): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def ey(x,cx,rx,ry): return -ry*math.sqrt(max(0,1-((x-cx)/rx)**2))
def cabeca(hx,hy,c,sw):
    # cabeça triangular com escudo; focinho longo e reto, ponta truncada
    s =st(f'M{hx},{hy-58} L{hx+38},{hy-62} C{hx+70},{hy-56} {hx+120},{hy-30} {hx+150},{hy-14} L{hx+152},{hy-2} C{hx+120},{hy+2} {hx+60},{hy+4} {hx+8},{hy+2}',c,sw)
    s+=st(f'M{hx+20},{hy-60} C{hx+30},{hy-40} {hx+34},{hy-30} {hx+44},{hy-22}',c,sw)   # borda do escudo da cabeça
    # orelha pontuda, alta, inclinada pra trás
    s+=st(f'M{hx+16},{hy-60} L{hx-8},{hy-126} L{hx+34},{hy-66}',c,sw)
    s+=f'<circle cx="{hx+66}" cy="{hy-34}" r="{sw*0.75}" fill="{c}"/>'
    return s
def rabo(tx,ty,c,sw,dirx=-1):
    # rabo grosso afinando, com anéis
    L=150
    up=f'M{tx},{ty-30} C{tx+dirx*60},{ty-22} {tx+dirx*110},{ty+4} {tx+dirx*L},{ty+22}'
    dn=f'M{tx},{ty} C{tx+dirx*55},{ty+2} {tx+dirx*105},{ty+14} {tx+dirx*L},{ty+22}'
    s=st(up,c,sw)+st(dn,c,sw)
    for t,h in ((0.28,24),(0.55,16)):
        x=tx+dirx*L*t; y=ty-30+ (52)*t*0.9
        s+=st(f'M{x:.0f},{y-h/2+2:.0f} L{x+dirx*6:.0f},{y+h/2+2:.0f}',c,sw)
    return s
def perfil(c1,c2,sw=9):
    cx,rx,ry=0,200,118
    s=st(f'M{cx-rx},6 C{cx-rx},-60 {cx-rx*0.62},{-ry} {cx},{-ry} C{cx+rx*0.62},{-ry} {cx+rx},-60 {cx+rx},6',c1,sw)   # casco
    s+=st(f'M{cx-rx},6 L{cx+rx},6',c1,sw)                                     # borda do casco
    for x in (-66,-30,6,42,78):                                               # faixas
        s+=st(f'M{x},{-ry+(abs(x)/rx)**2*ry*0.5+6:.0f} C{x+10},-60 {x+10},-20 {x+4},6',c2,sw)
    for x in (cx-rx+46,cx+rx-50):                                             # patas curtas
        s+=st(f'M{x},6 L{x},30 L{x+18},30',c1,sw)
    s+=cabeca(cx+rx-6,4,c1,sw)
    s+=rabo(cx-rx+6,-2,c1,sw)
    return s
def casco_sol(c1,c2,sw=9):
    rx,ry=190,150
    s=st(f'M{-rx},0 A{rx},{ry} 0 0 1 {rx},0',c2,sw)
    n=7
    for i in range(1,n):
        x=-rx+2*rx*i/n; y=ey(x,0,rx,ry)
        s+=st(f'M{x:.1f},{y+4:.1f} L{x*0.82:.1f},0',c2,sw)
    s+=st(f'M{-rx-200},0 L{rx-4},0 M{rx+150},0 L{rx+210},0',c1,sw)
    s+=cabeca(rx-6,0,c1,sw)
    s+=rabo(-rx+6,0,c1,sw)
    return s
if __name__=='__main__':
    f=lambda g,x,y:f'<g transform="translate({x},{y})">{g}</g>'
    open('tg_teste.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="460"><rect width="1800" height="460" fill="#16130f"/>'+f(perfil(W,R),430,300)+f(casco_sol(W,R),1280,300)+'</svg>')
