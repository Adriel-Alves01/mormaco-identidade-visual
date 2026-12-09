# Peças extras da V3 no esquema da V2, com o calango realista (1B):
# cores vivas, círculo amarelo, horizontal, 1 cor, ícone, variação do briefing e pôr do sol com o calango em sombra.
import cv2, math, re
from mao import BORDA
CR, TO, VE, MA, TI = '#F6EFE3', '#C8402A', '#1E7F4A', '#F2AE1C', '#1E1914'
V = dict(CR='#FFF5E1', TO='#E3311D', VE='#00924A', MA='#FFB703')
AMb, AM2, TOb, TU, CRb = '#F6B41E', '#E79A0C', '#E0402A', '#13A39A', '#FFF4E0'
M = 'calango_novo'   # 2026-12-05: a marca passou a usar o calango ilustrado
hh, hw = cv2.imread(M + '_halo.png', -1).shape[:2]; arh = hw / hh
h, w = cv2.imread(M + '.png', -1).shape[:2]; ar = w / h
h1, w1 = cv2.imread('calango_1cor_halo.png', -1).shape[:2]; ar1 = w1 / h1

def tampinha(cx, cy, R, r, n=21):
    p = [f'{cx+(R if i%2==0 else r)*math.cos(math.pi*i/n):.1f},{cy+(R if i%2==0 else r)*math.sin(math.pi*i/n):.1f}' for i in range(n*2)]
    return f'<polygon points="{" ".join(p)}" fill="{TI}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>'
def raios(cx, cy, r1, n, cor):
    p = ''.join(f'<path d="M{cx},{cy} L{cx+r1*math.cos(2*math.pi*i/n):.1f},{cy+r1*math.sin(2*math.pi*i/n):.1f} L{cx+r1*math.cos(2*math.pi*i/n+math.pi/n):.1f},{cy+r1*math.sin(2*math.pi*i/n+math.pi/n):.1f} Z"/>' for i in range(n))
    return f'<g fill="{cor}">{p}</g>'
def SOL(cid='disco'):
    return f'''<defs><clipPath id="{cid}"><circle cx="500" cy="640" r="390"/></clipPath>
<linearGradient id="poente" gradientUnits="userSpaceOnUse" x1="0" y1="250" x2="0" y2="640"><stop offset="0.15" stop-color="#B8241A"/><stop offset="0.6" stop-color="#E0402A"/><stop offset="1" stop-color="#F58A2A"/></linearGradient></defs>
<circle cx="500" cy="640" r="390" fill="url(#poente)"/><g clip-path="url(#{cid})">{''.join(f'<rect x="0" y="{y}" width="1000" height="{t}" fill="#F2AE1C"/>' for y, t in ((520, 8), (556, 11), (596, 15)))}</g>
<circle cx="500" cy="640" r="390" fill="none" stroke="{TI}" stroke-width="8"/>'''

def placa(fundo, circ, placa_cor=TO, fita=VE, word=CR, linha=CR, umacor=False):
    tw = 620
    if umacor:   # traço do esboço em 1 cor: sem a mão por cima (no esboço as duas mãos estão no copo)
        th = tw / ar1; ttop = 640 + 0.2 * th - th
        cal = f'<image href="calango_1cor_halo.png" x="{500-tw/2-55:.0f}" y="{ttop:.0f}" width="{tw}" height="{th:.0f}"/>'; mao = ''
    else:
        th = tw / arh; ttop = 640 - BORDA * th; x = 500 - tw / 2 - 55
        cal = f'<image href="{M}_halo.png" x="{x:.0f}" y="{ttop:.0f}" width="{tw}" height="{th:.0f}"/>'
        mao = f'<image href="{M}_sombra.png" x="{x:.0f}" y="{ttop:.0f}" width="{tw}" height="{th:.0f}"/><image href="{M}_mao.png" x="{x:.0f}" y="{ttop:.0f}" width="{tw}" height="{th:.0f}"/>'
    return f'''<svg viewBox="0 0 1000 1100" width="1000" height="1100" xmlns="http://www.w3.org/2000/svg">{fundo}{circ}{cal}
<path d="M60,640 H940 L940,640 L970,670 V890 L940,920 H60 L30,890 V670 Z" fill="{placa_cor}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>
<path d="M74,654 H926 L956,684 V876 L926,906 H74 L44,876 V684 Z" fill="none" stroke="{linha}" stroke-width="4"/>{mao}
<text x="508" y="838" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{TI}">MORMAÇO</text>
<text x="500" y="830" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{word}" stroke="{TI}" stroke-width="8" paint-order="stroke">MORMAÇO</text>
<path d="M120,900 H880 L850,945 L880,990 H120 L150,945 Z" fill="{fita}" stroke="{TI}" stroke-width="8" stroke-linejoin="round"/>
<text x="500" y="962" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="46" letter-spacing="8" fill="{linha}">BAR E PETISCARIA</text></svg>'''
fundo = lambda c, W=1000, H=1100: f'<rect width="{W}" height="{H}" fill="{c}"/>'
disco = lambda c: f'<circle cx="500" cy="640" r="390" fill="{c}" stroke="{TI}" stroke-width="8"/>'

def selo(bg, anel, miolo, estrela, txt=CR, filete=CR, dentro=''):
    bw = 680; bh = bw / ar
    return f'''<svg viewBox="0 0 1000 1000" width="1000" height="1000" xmlns="http://www.w3.org/2000/svg">
<defs><clipPath id="mio"><circle cx="500" cy="500" r="350"/></clipPath>
<path id="up" d="M500,500 m-402,0 a402,402 0 1,1 804,0"/><path id="dn" d="M500,500 m-440,0 a440,440 0 0,0 880,0"/></defs>
{fundo(bg, 1000, 1000)}{tampinha(500,500,495,470)}
<circle cx="500" cy="500" r="458" fill="{anel}"/><circle cx="500" cy="500" r="355" fill="{filete}"/><circle cx="500" cy="500" r="350" fill="{miolo}"/>
<g clip-path="url(#mio)">{dentro}<image href="{M}.png" x="{500-bw/2-70:.0f}" y="{885-bh:.0f}" width="{bw}" height="{bh:.0f}"/></g>
<text font-family="Alfa Slab One" font-size="104" fill="{txt}" stroke="{TI}" stroke-width="6" paint-order="stroke" letter-spacing="6"><textPath href="#up" startOffset="50%" text-anchor="middle">MORMAÇO</textPath></text>
<text font-family="Oswald" font-weight="600" font-size="48" fill="{CR}" letter-spacing="10" dy="-10"><textPath href="#dn" startOffset="50%" text-anchor="middle">BAR E PETISCARIA</textPath></text>
<text x="88" y="515" font-size="40" fill="{estrela}" text-anchor="middle">✦</text><text x="912" y="515" font-size="40" fill="{estrela}" text-anchor="middle">✦</text></svg>'''

# busto dentro do círculo (horizontal e ícone): cabeça, chapéu e peito
bx = 1.15   # escala do desenho em relação ao círculo (calango ilustrado)
busto = lambda cx, cy, r, cid: (f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r-4}"/></clipPath></defs>'
    f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{VE}" stroke="{TI}" stroke-width="8"/>'
    f'<g clip-path="url(#{cid})"><image href="{M}.png" x="{cx - r*bx*.64*2:.0f}" y="{cy - .80*r:.0f}" width="{2*r*bx:.0f}" height="{2*r*bx/ar:.0f}"/></g>'
    f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{TI}" stroke-width="8"/>')
hz = f'''<svg viewBox="0 0 1500 500" width="1500" height="500" xmlns="http://www.w3.org/2000/svg">{fundo(CR, 1500, 500)}{busto(250, 250, 220, 'd')}
<text x="535" y="265" font-family="Alfa Slab One" font-size="150" fill="{TO}">MORMAÇO</text>
<text x="530" y="260" font-family="Alfa Slab One" font-size="150" fill="{TI}">MORMAÇO</text>
<rect x="534" y="304" width="900" height="4" fill="{TO}"/>
<text x="534" y="370" font-family="Oswald" font-weight="600" font-size="52" letter-spacing="13" fill="{VE}">BAR E PETISCARIA</text></svg>'''
fav = ''.join(f'<svg viewBox="0 0 100 100" width="{s}" height="{s}" style="margin:10px"><rect x="3" y="3" width="94" height="94" rx="18" fill="{TO}" stroke="{TI}" stroke-width="{4 if s>=32 else 0}"/><text x="50" y="74" text-anchor="middle" font-family="Alfa Slab One" font-size="70" fill="{CR}">Ç</text></svg>' for s in (200, 64, 32))
icone = f'<svg viewBox="0 0 500 500" width="420" height="420">{busto(250, 250, 220, "d2")}</svg>'

# briefing: fundo amarelo com raios, círculo turquesa, placa vermelha, fita turquesa
brf_fundo = fundo(AMb) + raios(500, 640, 760, 28, AM2)
brf_circ = f'<circle cx="500" cy="640" r="390" fill="{TU}" stroke="{TI}" stroke-width="8"/><circle cx="500" cy="640" r="372" fill="none" stroke="{CRb}" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round"/>'
selo_brf = selo(AMb, TOb, AMb, TU, CRb, TU, raios(500, 500, 520, 24, AM2)).replace(
    '<text x="88" y="515" font-size="40" fill="#13A39A" text-anchor="middle">✦</text><text x="912" y="515" font-size="40" fill="#13A39A" text-anchor="middle">✦</text>',
    f'<circle cx="88" cy="500" r="16" fill="{TU}" stroke="{TI}" stroke-width="4"/><circle cx="912" cy="500" r="16" fill="{TU}" stroke="{TI}" stroke-width="4"/>')

# pôr do sol com o calango em sombra (contraluz), saindo de trás da placa
def sol_raios(cx, cy, r, n, cor):
    p = ''
    for i in range(n):
        a = 2*math.pi*i/n; a0 = a - math.pi/n*0.45; a1 = a + math.pi/n*0.45
        p += f'<path d="M{cx+(r+14)*math.cos(a0):.1f},{cy+(r+14)*math.sin(a0):.1f} L{cx+(r+95)*math.cos(a):.1f},{cy+(r+95)*math.sin(a):.1f} L{cx+(r+14)*math.cos(a1):.1f},{cy+(r+14)*math.sin(a1):.1f} Z"/>'
    return f'<g fill="{cor}" stroke="{TI}" stroke-width="6" stroke-linejoin="round">{p}</g><circle cx="{cx}" cy="{cy}" r="{r}" fill="{cor}" stroke="{TI}" stroke-width="8"/>'
def placa_b(y):
    return f'''<path d="M60,{y} H940 L970,{y+30} V{y+250} L940,{y+280} H60 L30,{y+250} V{y+30} Z" fill="{TOb}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>
<path d="M74,{y+14} H926 L956,{y+44} V{y+236} L926,{y+266} H74 L44,{y+236} V{y+44} Z" fill="none" stroke="{CRb}" stroke-width="4"/>
<text x="508" y="{y+198}" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{TI}">MORMAÇO</text>
<text x="500" y="{y+190}" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{CRb}" stroke="{TI}" stroke-width="8" paint-order="stroke">MORMAÇO</text>
<path d="M120,{y+260} H880 L850,{y+305} L880,{y+350} H120 L150,{y+305} Z" fill="{TU}" stroke="{TI}" stroke-width="8" stroke-linejoin="round"/>
<text x="500" y="{y+322}" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="46" letter-spacing="8" fill="{CRb}">BAR E PETISCARIA</text>'''
tw = 230; th = tw / ar
faixas = ''.join(f'<rect x="290" y="{y}" width="420" height="{t}" fill="{AMb}"/>' for y, t in ((262, 5), (280, 7), (300, 9)))
pds = f'''<svg viewBox="0 0 1000 760" width="1000" height="760" xmlns="http://www.w3.org/2000/svg">{fundo(AMb, 1000, 760)}
<defs><clipPath id="top"><rect width="1000" height="322"/></clipPath><clipPath id="disco"><circle cx="500" cy="322" r="200"/></clipPath>
<linearGradient id="poente" gradientUnits="userSpaceOnUse" x1="0" y1="130" x2="0" y2="322"><stop offset="0.15" stop-color="#B8241A"/><stop offset="0.6" stop-color="#E0402A"/><stop offset="1" stop-color="#F58A2A"/></linearGradient></defs>
<g clip-path="url(#top)">{sol_raios(500, 322, 218, 18, TOb)}<circle cx="500" cy="322" r="200" fill="url(#poente)"/>
<g clip-path="url(#disco)">{faixas}</g><circle cx="500" cy="322" r="200" fill="none" stroke="{TI}" stroke-width="6"/>
<image href="{M}_sombra_sil.png" x="{500-tw/2-25:.0f}" y="{322-th*.93:.0f}" width="{tw}" height="{th:.0f}"/></g>
<g transform="translate(0,-320)">{placa_b(640)}</g></svg>'''

pages = {
 'A_viva': placa(fundo(V['CR']), disco(V['VE']), V['TO'], V['VE'], V['CR'], V['CR']),
 'A_amarela': placa(fundo(V['CR']), disco(V['MA']), V['TO'], V['VE'], V['CR'], V['CR']),
 'A_amarela_fundo_verde': placa(fundo(V['VE']), disco(V['MA']), V['TO'], '#0B6B37', V['CR'], V['CR']),
 'B_viva': selo(V['CR'], V['TO'], V['VE'], V['MA'], V['CR'], V['CR']),
 'B_amarela': selo(V['CR'], V['VE'], V['MA'], V['MA'], V['CR'], V['CR']),
 'B_amarela_anel_vermelho': selo(V['VE'], V['TO'], V['MA'], V['MA'], V['CR'], V['CR']),
 'C_horizontal': hz,
 'D_umacor': placa(fundo(CR), disco(TI), TI, TI, CR, CR, umacor=True),
 'E_icones': f'<div style="background:{CR};padding:30px;display:flex;align-items:center;gap:30px;width:1100px">{icone}{fav}</div>',
 'A_briefing': placa(brf_fundo, brf_circ, TOb, TU, CRb, CRb),
 'B_selo_briefing': selo_brf,
 'C_por_do_sol': pds,
}
head = '<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>html,body{margin:0;width:WWpx;height:HHpx;overflow:hidden}</style></head><body>'
for n, s in pages.items():
    W, H = ('1160', '480') if n == 'E_icones' else re.search(r'width="(\d+)" height="(\d+)"', s).groups()
    open(n + '.html', 'w', encoding='utf-8').write(head.replace('WW', W).replace('HH', H) + s + '</body></html>'); print(n, W, H)
