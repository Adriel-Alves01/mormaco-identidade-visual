# Logos do sistema V2 com o calango no lugar do tatu (mesma construção, cores e tipografia).
import cv2, numpy as np, math, re, os
B = cv2.imread('calango_busto.png', cv2.IMREAD_UNCHANGED)
ys, xs = np.where(B[..., 3] > 10); B = B[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
CR, TO, VE, MA, TI = '#F6EFE3', '#C8402A', '#1E7F4A', '#F2AE1C', '#1E1914'
hx = lambda h: [int(h[i:i+2], 16) for i in (5, 3, 1)]

def com_halo(im, cor, r=16):
    p = r + 4; im = cv2.copyMakeBorder(im, p, 0, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    h = cv2.dilate((im[..., 3] > 10).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1)))
    o = np.zeros_like(im); o[h > 0] = hx(cor) + [255]
    al = im[..., 3:] / 255.; o[..., :3] = (im[..., :3] * al + o[..., :3] * (1 - al)).astype(np.uint8)
    o[..., 3] = np.maximum(o[..., 3], im[..., 3]); return o

def umacor(im):
    o = im.copy(); lum = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY)
    o[..., :3] = np.where((lum < 75)[..., None], hx(TI), hx(CR)); return o

os.chdir('logo')
cv2.imwrite('cal_cor.png', B)
cv2.imwrite('cal_halo.png', com_halo(B, CR))
cv2.imwrite('cal_1cor_halo.png', com_halo(umacor(B), CR))
# busto para horizontal/ícone: caixa 480×412, apoiado embaixo
cx = np.zeros((1000, 1165, 4), np.uint8); bh = 1000; bw = int(B.shape[1] * bh / B.shape[0])
r = cv2.resize(B, (bw, bh), interpolation=cv2.INTER_CUBIC); x0 = (1165 - bw) // 2 + 60
cx[:, x0:x0 + bw] = r[:, :min(bw, 1165 - x0)] if x0 + bw <= 1165 else r[:, :1165 - x0]
cv2.imwrite('c_busto.png', cx)
ar = B.shape[1] / B.shape[0]

def img(n, x, y, w, h): return f'<image href="{n}.png" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}"/>'
def tampinha(cx, cy, R, r, n=21):
    p = [f'{cx+(R if i%2==0 else r)*math.cos(math.pi*i/n):.1f},{cy+(R if i%2==0 else r)*math.sin(math.pi*i/n):.1f}' for i in range(n*2)]
    return f'<polygon points="{" ".join(p)}" fill="{TI}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>'
SOL = f'''<defs><clipPath id="disco"><circle cx="500" cy="640" r="390"/></clipPath>
<linearGradient id="poente" gradientUnits="userSpaceOnUse" x1="0" y1="250" x2="0" y2="640"><stop offset="0.15" stop-color="#B8241A"/><stop offset="0.6" stop-color="#E0402A"/><stop offset="1" stop-color="#F58A2A"/></linearGradient></defs>
<circle cx="500" cy="640" r="390" fill="url(#poente)"/><g clip-path="url(#disco)">{''.join(f'<rect x="0" y="{y}" width="1000" height="{h}" fill="#F2AE1C"/>' for y, h in ((520, 8), (556, 11), (596, 15)))}</g>
<circle cx="500" cy="640" r="390" fill="none" stroke="{TI}" stroke-width="8"/>'''

def placa(CR=CR, TO=TO, VE=VE, disco=VE, bg=CR, word=CR, cal='cal_halo', placa_cor=None, sol=False):
    tw = 600; th = tw / ar; ttop = 640 + 0.18 * th - th
    circ = SOL if sol else f'<circle cx="500" cy="640" r="390" fill="{disco}" stroke="{TI}" stroke-width="8"/>'
    return f'''<svg viewBox="0 0 1000 1100" width="1000" height="1100" xmlns="http://www.w3.org/2000/svg">
<rect width="1000" height="1100" fill="{bg}"/>{circ}
{img(cal, 500-tw/2, ttop, tw, th)}
<path d="M60,640 H940 L940,640 L970,670 V890 L940,920 H60 L30,890 V670 Z" fill="{placa_cor or TO}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>
<path d="M74,654 H926 L956,684 V876 L926,906 H74 L44,876 V684 Z" fill="none" stroke="{CR}" stroke-width="4"/>
<text x="508" y="838" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{TI}">MORMAÇO</text>
<text x="500" y="830" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{word}" stroke="{TI}" stroke-width="8" paint-order="stroke">MORMAÇO</text>
<path d="M120,900 H880 L850,945 L880,990 H120 L150,945 Z" fill="{VE}" stroke="{TI}" stroke-width="8" stroke-linejoin="round"/>
<text x="500" y="962" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="46" letter-spacing="8" fill="{CR}">BAR E PETISCARIA</text>
</svg>'''

def selo(CR=CR, anel=TO, miolo=VE, estrela=MA, txt=CR, bg=CR):
    bw = 620; bh = bw / ar
    return f'''<svg viewBox="0 0 1000 1000" width="1000" height="1000" xmlns="http://www.w3.org/2000/svg">
<defs><clipPath id="mio"><circle cx="500" cy="500" r="350"/></clipPath>
<path id="up" d="M500,500 m-402,0 a402,402 0 1,1 804,0"/><path id="dn" d="M500,500 m-440,0 a440,440 0 0,0 880,0"/></defs>
<rect width="1000" height="1000" fill="{bg}"/>{tampinha(500,500,495,470)}
<circle cx="500" cy="500" r="458" fill="{anel}"/><circle cx="500" cy="500" r="355" fill="{CR}"/><circle cx="500" cy="500" r="350" fill="{miolo}"/>
<g clip-path="url(#mio)">{img('cal_cor', 500-bw/2, 232, bw, bh)}</g>
<text font-family="Alfa Slab One" font-size="104" fill="{txt}" stroke="{TI}" stroke-width="6" paint-order="stroke" letter-spacing="6"><textPath href="#up" startOffset="50%" text-anchor="middle">MORMAÇO</textPath></text>
<text font-family="Oswald" font-weight="600" font-size="48" fill="{CR}" letter-spacing="10" dy="-10"><textPath href="#dn" startOffset="50%" text-anchor="middle">BAR E PETISCARIA</textPath></text>
<text x="88" y="515" font-size="40" fill="{estrela}" text-anchor="middle">✦</text><text x="912" y="515" font-size="40" fill="{estrela}" text-anchor="middle">✦</text>
</svg>'''

hz = f'''<svg viewBox="0 0 1500 500" width="1500" height="500" xmlns="http://www.w3.org/2000/svg">
<defs><clipPath id="d"><circle cx="250" cy="250" r="216"/></clipPath></defs>
<rect width="1500" height="500" fill="{CR}"/><circle cx="250" cy="250" r="220" fill="{VE}" stroke="{TI}" stroke-width="8"/>
<image href="c_busto.png" x="30" y="60" width="480" height="412" clip-path="url(#d)"/>
<text x="535" y="265" font-family="Alfa Slab One" font-size="150" fill="{TO}">MORMAÇO</text>
<text x="530" y="260" font-family="Alfa Slab One" font-size="150" fill="{TI}">MORMAÇO</text>
<rect x="534" y="304" width="900" height="4" fill="{TO}"/>
<text x="534" y="370" font-family="Oswald" font-weight="600" font-size="52" letter-spacing="13" fill="{VE}">BAR E PETISCARIA</text></svg>'''
fav = ''.join(f'''<svg viewBox="0 0 100 100" width="{s}" height="{s}" style="margin:10px"><rect x="3" y="3" width="94" height="94" rx="18" fill="{TO}" stroke="{TI}" stroke-width="{4 if s>=32 else 0}"/><text x="50" y="74" text-anchor="middle" font-family="Alfa Slab One" font-size="70" fill="{CR}">Ç</text></svg>''' for s in (200, 64, 32))
icone = f'''<svg viewBox="0 0 500 500" width="420" height="420"><defs><clipPath id="d2"><circle cx="250" cy="250" r="216"/></clipPath></defs><circle cx="250" cy="250" r="220" fill="{VE}" stroke="{TI}" stroke-width="8"/><image href="c_busto.png" x="30" y="60" width="480" height="412" clip-path="url(#d2)"/></svg>'''
V = dict(CR='#FFF5E1', TO='#E3311D', VE='#00924A', MA='#FFB703')
pages = {
 'A_principal': placa(sol=True), 'A_verde': placa(), 'B_selo': selo(), 'C_horizontal': hz,
 'D_umacor': placa(placa_cor=TI, VE=TI, disco=TI, cal='cal_1cor_halo'),
 'E_icones': f'<div style="background:{CR};padding:30px;display:flex;align-items:center;gap:30px;width:1100px">{icone}{fav}</div>',
 'A_viva': placa(CR=V['CR'], TO=V['TO'], VE=V['VE'], disco=V['VE'], bg=V['CR'], word=V['CR']),
 'A_amarela': placa(CR=V['CR'], TO=V['TO'], VE=V['VE'], disco=V['MA'], bg=V['CR'], word=V['CR']),
 'A_amarela_fundo_verde': placa(CR=V['CR'], TO=V['TO'], VE='#0B6B37', disco=V['MA'], bg=V['VE'], word=V['CR']),
 'B_viva': selo(V['CR'], V['TO'], V['VE'], V['MA'], V['CR'], V['CR']),
 'B_amarela': selo(V['CR'], V['VE'], V['MA'], V['MA'], V['CR'], V['CR']),
 'B_amarela_anel_vermelho': selo(V['CR'], V['TO'], V['MA'], V['MA'], V['CR'], V['VE']),
}
head = '<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>html,body{margin:0;width:WWpx;height:HHpx;overflow:hidden;background:transparent}</style></head><body>'
for n, s in pages.items():
    w, h = ('1160', '480') if n == 'E_icones' else re.search(r'width="(\d+)" height="(\d+)"', s).groups()
    open(n + '.html', 'w', encoding='utf-8').write(head.replace('WW', w).replace('HH', h) + s + '</body></html>')
    print(n, w, h)
