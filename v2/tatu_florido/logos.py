# Logo principal (pôr do sol), logo com círculo verde e selo da V2 com o tatu de camisa florida.
import cv2, re, sys
sys.path.insert(0, '../../calango'); 
CR, TO, VE, MA, TI = '#F6EFE3', '#C8402A', '#1E7F4A', '#F2AE1C', '#1E1914'
h, w = cv2.imread('tatu_florido.png', -1).shape[:2]; ar = w / h
hh, hw = cv2.imread('tatu_florido_halo.png', -1).shape[:2]; arh = hw / hh
import math
def tampinha(cx, cy, R, r, n=21):
    p = [f'{cx+(R if i%2==0 else r)*math.cos(math.pi*i/n):.1f},{cy+(R if i%2==0 else r)*math.sin(math.pi*i/n):.1f}' for i in range(n*2)]
    return f'<polygon points="{" ".join(p)}" fill="{TI}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>'
SOL = f'''<defs><clipPath id="disco"><circle cx="500" cy="640" r="390"/></clipPath>
<linearGradient id="poente" gradientUnits="userSpaceOnUse" x1="0" y1="250" x2="0" y2="640"><stop offset="0.15" stop-color="#B8241A"/><stop offset="0.6" stop-color="#E0402A"/><stop offset="1" stop-color="#F58A2A"/></linearGradient></defs>
<circle cx="500" cy="640" r="390" fill="url(#poente)"/><g clip-path="url(#disco)">{''.join(f'<rect x="0" y="{y}" width="1000" height="{t}" fill="#F2AE1C"/>' for y, t in ((520, 8), (556, 11), (596, 15)))}</g>
<circle cx="500" cy="640" r="390" fill="none" stroke="{TI}" stroke-width="8"/>'''
def placa(sol):
    tw = 760; th = tw / arh; ttop = 652 - th            # o recorte já termina na linha da placa
    circ = SOL if sol else f'<circle cx="500" cy="640" r="390" fill="{VE}" stroke="{TI}" stroke-width="8"/>'
    return f'''<svg viewBox="0 0 1000 1100" width="1000" height="1100" xmlns="http://www.w3.org/2000/svg"><rect width="1000" height="1100" fill="{CR}"/>{circ}
<image href="tatu_florido_halo.png" x="{500-tw/2+10:.0f}" y="{ttop:.0f}" width="{tw}" height="{th:.0f}"/>
<path d="M60,640 H940 L940,640 L970,670 V890 L940,920 H60 L30,890 V670 Z" fill="{TO}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>
<path d="M74,654 H926 L956,684 V876 L926,906 H74 L44,876 V684 Z" fill="none" stroke="{CR}" stroke-width="4"/>
<text x="508" y="838" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{TI}">MORMAÇO</text>
<text x="500" y="830" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{CR}" stroke="{TI}" stroke-width="8" paint-order="stroke">MORMAÇO</text>
<path d="M120,900 H880 L850,945 L880,990 H120 L150,945 Z" fill="{VE}" stroke="{TI}" stroke-width="8" stroke-linejoin="round"/>
<text x="500" y="962" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="46" letter-spacing="8" fill="{CR}">BAR E PETISCARIA</text></svg>'''
bw = 720; bh = bw / ar
selo = f'''<svg viewBox="0 0 1000 1000" width="1000" height="1000" xmlns="http://www.w3.org/2000/svg">
<defs><clipPath id="mio"><circle cx="500" cy="500" r="350"/></clipPath>
<path id="up" d="M500,500 m-402,0 a402,402 0 1,1 804,0"/><path id="dn" d="M500,500 m-440,0 a440,440 0 0,0 880,0"/></defs>
<rect width="1000" height="1000" fill="{CR}"/>{tampinha(500,500,495,470)}
<circle cx="500" cy="500" r="458" fill="{TO}"/><circle cx="500" cy="500" r="355" fill="{CR}"/><circle cx="500" cy="500" r="350" fill="{VE}"/>
<g clip-path="url(#mio)"><image href="tatu_florido.png" x="{500-bw/2+15:.0f}" y="{858-bh:.0f}" width="{bw}" height="{bh:.0f}"/></g>
<text font-family="Alfa Slab One" font-size="104" fill="{CR}" stroke="{TI}" stroke-width="6" paint-order="stroke" letter-spacing="6"><textPath href="#up" startOffset="50%" text-anchor="middle">MORMAÇO</textPath></text>
<text font-family="Oswald" font-weight="600" font-size="48" fill="{CR}" letter-spacing="10" dy="-10"><textPath href="#dn" startOffset="50%" text-anchor="middle">BAR E PETISCARIA</textPath></text>
<text x="88" y="515" font-size="40" fill="{MA}" text-anchor="middle">✦</text><text x="912" y="515" font-size="40" fill="{MA}" text-anchor="middle">✦</text></svg>'''
head = '<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>html,body{margin:0;width:WWpx;height:HHpx;overflow:hidden}</style></head><body>'
for n, s in {'A_florido_sol': placa(True), 'A_florido_verde': placa(False), 'B_florido_selo': selo}.items():
    W, H = re.search(r'width="(\d+)" height="(\d+)"', s).groups()
    open(n + '.html', 'w', encoding='utf-8').write(head.replace('WW', W).replace('HH', H) + s + '</body></html>'); print(n, W, H)
