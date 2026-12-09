import math,re,sys
sys.path.insert(0,'../logo')
L='../logo/'
def vec(n,x,y,w,h):
    t=open(L+n+'_body.txt').read(); bb,body=t.split(chr(10),1)
    return f'<svg x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" viewBox="{bb}" preserveAspectRatio="xMidYMid meet">{body}</svg>'
def ar(n):
    bb=open(L+n+'_body.txt').read().split(chr(10),1)[0].split(); return float(bb[2])/float(bb[3])
CR,TO,VE,MA,TI='#F6EFE3','#C8402A','#1E7F4A','#F2AE1C','#1E1914'
FONTS='<link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&family=Caveat:wght@700&display=block" rel="stylesheet">'
# padrao: casco do tatu (cupula com faixas) em linhas alternadas
def casco_tile(c1,c2,line):
    d=''
    for k,r in enumerate((60,46,32)):
        d+=f'<path d="M{60-r},60 A{r},{r} 0 0 1 {60+r},60" fill="none" stroke="{line}" stroke-width="5"/>'
    return f'<pattern id="pc{c1[1:]}" width="120" height="70" patternUnits="userSpaceOnUse"><rect width="120" height="70" fill="{c1}"/><path d="M0,60 A60,60 0 0 1 120,60 Z" fill="{c2}"/>{d}<circle cx="60" cy="52" r="5" fill="{line}"/></pattern>'
def padrao(w,h,c1=TO,c2='#B13A26',line=CR,id_=None):
    t=casco_tile(c1,c2,line).replace('patternUnits','patternTransform="translate(0,0)" patternUnits')
    pid='pc'+c1[1:]
    # linhas desencontradas: 2 patterns deslocados
    t2=t.replace(f'id="{pid}"',f'id="{pid}b"').replace('translate(0,0)','translate(60,35)')
    return f'<defs>{t}{t2}</defs><rect width="{w}" height="{h}" fill="url(#{pid})"/><rect width="{w}" height="{h}" fill="url(#{pid}b)" opacity="0"/>'
def scales(w,h,bg,fg,line,s=90):
    # escamas de casco em fileiras desencontradas, desenhadas direto
    out=[f'<rect width="{w}" height="{h}" fill="{bg}"/>']
    rows=int(h/(s*0.5))+3; out[0]=out[0]; cols=int(w/s)+3
    for j in range(rows):
        y=j*s*0.5; off=(s/2 if j%2 else 0)
        for i in range(-1,cols):
            x=i*s+off; r=s/2
            out.append(f'<path d="M{x},{y+r} A{r},{r} 0 0 1 {x+s},{y+r} L{x+s},{y+s} L{x},{y+s} Z" fill="{fg}" stroke="{line}" stroke-width="{s*0.05:.1f}"/>')
            out.append(f'<path d="M{x+s*0.22},{y+r} A{r*0.56},{r*0.56} 0 0 1 {x+s*0.78},{y+r}" fill="none" stroke="{line}" stroke-width="{s*0.035:.1f}"/>')
    return ''.join(out)
def wrap(n,w,h,svg):
    open(n+'.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>@page{{size:{w}px {h}px;margin:0}}html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden}}</style></head><body><svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{svg}</svg></body></html>')
a_cor=ar('tatu_cor'); a1=ar('tatu_1cor_halo'); ah=ar('tatu_halo')
# 1 padroes
P=''
for k,(bg,fg,ln) in enumerate([(TO,TO,CR),(VE,VE,MA),(CR,CR,TO),(TI,TI,MA)]):
    P+=f'<g transform="translate({40+k*480},40)"><svg width="440" height="560">{scales(440,560,bg,fg,ln,80)}</svg><rect width="440" height="560" fill="none" stroke="{TI}" stroke-width="4"/></g>'
wrap('01_padrao',1960,640,f'<rect width="1960" height="640" fill="#e9e2d4"/>{P}')
# 2 bolacha frente e verso
def bolacha(cx,cy,R,verso=False):
    cid=f'c{cx}'
    s=f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs>'
    s+=f'<circle cx="{cx+8}" cy="{cy+14}" r="{R}" fill="#0002"/>'
    if not verso:
        s+=f'<g clip-path="url(#{cid})"><rect x="{cx-R}" y="{cy-R}" width="{2*R}" height="{2*R}" fill="{CR}"/>'
        s+=f'<svg x="{cx-R}" y="{cy-R}" width="{2*R}" height="{2*R}">{scales(2*R,2*R,VE,VE,"#2b9a5c",70)}</svg></g>'
        s+=f'<circle cx="{cx}" cy="{cy}" r="{R*0.72}" fill="{CR}" stroke="{TI}" stroke-width="8"/>'
        tw=R*0.9; th=tw/a1
        s+=vec('tatu_1cor_halo',cx-tw/2-10,cy-th*0.7,tw,th)
        s+=f'<text x="{cx}" y="{cy+R*0.5}" text-anchor="middle" font-family="Alfa Slab One" font-size="{R*0.2:.0f}" fill="{TO}" stroke="{TI}" stroke-width="5" paint-order="stroke">MORMAÇO</text>'
    else:
        s+=f'<g clip-path="url(#{cid})"><svg x="{cx-R}" y="{cy-R}" width="{2*R}" height="{2*R}">{scales(2*R,2*R,TO,TO,CR,70)}</svg></g>'
        s+=f'<circle cx="{cx}" cy="{cy}" r="{R*0.66}" fill="{TO}" stroke="{CR}" stroke-width="6"/>'
        s+=f'<text x="{cx}" y="{cy-R*0.12}" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="{R*0.11:.0f}" letter-spacing="4" fill="{CR}">TÁ QUENTE?</text>'
        s+=f'<text x="{cx}" y="{cy+R*0.14}" text-anchor="middle" font-family="Alfa Slab One" font-size="{R*0.2:.0f}" fill="{CR}">PEDE</text>'
        s+=f'<text x="{cx}" y="{cy+R*0.36}" text-anchor="middle" font-family="Alfa Slab One" font-size="{R*0.15:.0f}" fill="{MA}">MAIS UMA</text>'
    s+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{TI}" stroke-width="8"/>'
    return s
wrap('02_bolacha',1500,760,f'<rect width="1500" height="760" fill="#e9e2d4"/>{bolacha(380,370,320)}{bolacha(1110,370,320,True)}')
# 3 cardapio (capa + miolo)
tw=520; th=tw/a_cor
capa=f'<rect x="60" y="60" width="700" height="1000" fill="{VE}" stroke="{TI}" stroke-width="8"/><svg x="60" y="60" width="700" height="1000">{scales(700,1000,VE,VE,"#2b9a5c",100)}</svg>'
capa+=f'<rect x="110" y="110" width="600" height="900" fill="{CR}" stroke="{TI}" stroke-width="8"/>'
capa+=f'<circle cx="410" cy="430" r="230" fill="{MA}" stroke="{TI}" stroke-width="6"/>'+'<g clip-path="url(#cc)">'+vec('tatu_cor',410-tw/2-15,190,tw,th)+'</g>'
capa=capa.replace('<rect x="110"','<defs><clipPath id="cc"><rect x="110" y="110" width="600" height="560"/></clipPath></defs><rect x="110"')
capa+=f'<rect x="110" y="660" width="600" height="12" fill="{TI}"/>'
capa+=f'<text x="410" y="790" text-anchor="middle" font-family="Alfa Slab One" font-size="86" fill="{TO}" stroke="{TI}" stroke-width="6" paint-order="stroke">MORMAÇO</text>'
capa+=f'<text x="410" y="866" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="34" letter-spacing="9" fill="{VE}">BAR E PETISCARIA</text>'
capa+=f'<text x="410" y="960" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="30" letter-spacing="14" fill="{TI}">CARDÁPIO</text>'
itens=[('Pastel de feira','queijo, carne ou palmito','18'),('Bolinho de bacalhau','6 unidades','32'),('Torresmo de rolo','com limão e pimenta','29'),('Mandioca frita','com manteiga de garrafa','24'),('Isca de tilápia','molho tártaro da casa','38'),('Caldinho de feijão','bacon e cebolinha','14')]
mi=f'<rect x="840" y="60" width="700" height="1000" fill="{CR}" stroke="{TI}" stroke-width="8"/>'
mi+=f'<rect x="840" y="60" width="700" height="150" fill="{TO}" stroke="{TI}" stroke-width="8"/>'
mi+=f'<text x="890" y="160" font-family="Alfa Slab One" font-size="66" fill="{CR}" stroke="{TI}" stroke-width="5" paint-order="stroke">PETISCOS</text>'
for i,(n,d,p) in enumerate(itens):
    y=290+i*118
    mi+=f'<text x="890" y="{y}" font-family="Oswald" font-weight="600" font-size="38" fill="{TI}">{n.upper()}</text>'
    mi+=f'<text x="890" y="{y+38}" font-family="Oswald" font-weight="500" font-size="26" fill="#6b5f52">{d}</text>'
    mi+=f'<text x="1490" y="{y}" text-anchor="end" font-family="Alfa Slab One" font-size="40" fill="{TO}">{p}</text>'
    mi+=f'<line x1="890" y1="{y+66}" x2="1490" y2="{y+66}" stroke="{TI}" stroke-width="2" stroke-dasharray="4 8"/>'
mi+=f'<text x="1190" y="1020" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="40" fill="{VE}">o chope gelado, o resto a gente resolve</text>'
wrap('03_cardapio',1600,1120,f'<rect width="1600" height="1120" fill="#e9e2d4"/>{capa}{mi}')
# 4 adesivos / etiqueta / copo
s=f'<rect width="1600" height="700" fill="#e9e2d4"/>'
# adesivo recortado
tw=460; th=tw/ah
s+=f'<g transform="translate(40,60)">'+vec('tatu_halo',0,0,tw,th)+'</g>'
s+=f'<text x="270" y="{90+th+40:.0f}" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="26" letter-spacing="6" fill="#6b5f52">ADESIVO RECORTADO</text>'
# copo americano
gx,gy=620,90
s+=f'<defs><linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#f4d77a"/><stop offset=".45" stop-color="{MA}"/><stop offset="1" stop-color="#c98a10"/></linearGradient></defs>'
s+=f'<path d="M{gx},{gy} L{gx+300},{gy} L{gx+272},{gy+470} L{gx+28},{gy+470} Z" fill="url(#gl)" stroke="{TI}" stroke-width="6"/>'
s+=f'<path d="M{gx+3},{gy+3} L{gx+297},{gy+3} L{gx+294},{gy+60} L{gx+6},{gy+60} Z" fill="#fff8ea"/>'
for k in range(1,9):
    x=gx+k*300/9; s+=f'<line x1="{x}" y1="{gy+70}" x2="{x-(x-gx-150)*0.09}" y2="{gy+460}" stroke="#fff6" stroke-width="3"/>'
tw=150; th=tw/a1
s+=vec('tatu_1cor_halo',gx+150-tw/2,gy+180,tw,th)
s+=f'<text x="{gx+150}" y="{gy+410}" text-anchor="middle" font-family="Alfa Slab One" font-size="36" fill="{TI}">MORMAÇO</text>'
s+=f'<text x="{gx+150}" y="{gy+540}" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="26" letter-spacing="6" fill="#6b5f52">COPO AMERICANO</text>'
# etiqueta/tag para pedido
tx,ty=1060,120
s+=f'<rect x="{tx}" y="{ty}" width="480" height="420" rx="24" fill="{TO}" stroke="{TI}" stroke-width="8"/>'
s+=f'<rect x="{tx+24}" y="{ty+24}" width="432" height="372" rx="14" fill="none" stroke="{CR}" stroke-width="4" stroke-dasharray="14 10"/>'
s+=f'<text x="{tx+240}" y="{ty+130}" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="34" letter-spacing="8" fill="{CR}">MESA</text>'
s+=f'<text x="{tx+240}" y="{ty+290}" text-anchor="middle" font-family="Alfa Slab One" font-size="170" fill="{CR}" stroke="{TI}" stroke-width="7" paint-order="stroke">07</text>'
s+=f'<text x="{tx+240}" y="{ty+360}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="21" letter-spacing="3" fill="{MA}">MORMAÇO · BAR E PETISCARIA</text>'
s+=f'<text x="{tx+240}" y="{ty+490}" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="26" letter-spacing="6" fill="#6b5f52">PLAQUINHA DE MESA</text>'
wrap('04_pecas',1600,700,s)
