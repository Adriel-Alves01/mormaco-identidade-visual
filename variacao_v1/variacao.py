# Variação logo V1: mesma construção da logo e do selo aprovados, cores mais vivas.
import cv2,math,re,colorsys
L='../logo/'
ar=(lambda i:i.shape[1]/i.shape[0])(cv2.imread(L+'a_tatu.png'))
TI='#1E1914'
# mascote: mesmas áreas, cores mais fortes
MASC={'#B4532E':'#CC4A1C','#E6B67F':'#F2B06A','#C98E55':'#DC8A45','#C88D54':'#DC8A45','#C68C53':'#DC8A45',
      '#EED9A4':'#F8E2A2','#C8402A':'#E3311D','#F2AE1C':'#FFB703','#E39482':'#F2897A','#F6EFE3':'#FFF5E1'}
def body(n):
    t=open(L+n+'_body.txt').read()
    for k,v in MASC.items(): t=t.replace(k,v)
    return t
def vec(n,x,y,w,h):
    bb,b=body(n).split(chr(10),1)
    return f'<svg x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" viewBox="{bb}" preserveAspectRatio="xMidYMid meet">{b}</svg>'
def placa(CR,TO,VE,MA,disco,bg,word):
    tw=600; th=tw/ar; ttop=640+0.18*th-th
    return f'''<svg viewBox="0 0 1000 1100" width="1000" height="1100" xmlns="http://www.w3.org/2000/svg">
<rect width="1000" height="1100" fill="{bg}"/>
<circle cx="500" cy="640" r="390" fill="{disco}" stroke="{TI}" stroke-width="8"/>
{vec('tatu_halo',500-tw/2,ttop,tw,th)}
<path d="M60,640 H940 L940,640 L970,670 V890 L940,920 H60 L30,890 V670 Z" fill="{TO}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>
<path d="M74,654 H926 L956,684 V876 L926,906 H74 L44,876 V684 Z" fill="none" stroke="{CR}" stroke-width="4"/>
<text x="508" y="838" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{TI}">MORMAÇO</text>
<text x="500" y="830" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{word}" stroke="{TI}" stroke-width="8" paint-order="stroke">MORMAÇO</text>
<path d="M120,900 H880 L850,945 L880,990 H120 L150,945 Z" fill="{VE}" stroke="{TI}" stroke-width="8" stroke-linejoin="round"/>
<text x="500" y="962" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="46" letter-spacing="8" fill="{CR}">BAR E PETISCARIA</text>
</svg>'''
def tampinha(cx,cy,R,r,n=21):
    p=[f'{cx+(R if i%2==0 else r)*math.cos(math.pi*i/n):.1f},{cy+(R if i%2==0 else r)*math.sin(math.pi*i/n):.1f}' for i in range(n*2)]
    return f'<polygon points="{" ".join(p)}" fill="{TI}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>'
def selo(CR,anel,miolo,estrela,txt,bg):
    bw=640; bh=bw/ar
    return f'''<svg viewBox="0 0 1000 1000" width="1000" height="1000" xmlns="http://www.w3.org/2000/svg">
<defs><clipPath id="mio"><circle cx="500" cy="500" r="350"/></clipPath>
<path id="up" d="M500,500 m-402,0 a402,402 0 1,1 804,0"/><path id="dn" d="M500,500 m-440,0 a440,440 0 0,0 880,0"/></defs>
<rect width="1000" height="1000" fill="{bg}"/>{tampinha(500,500,495,470)}
<circle cx="500" cy="500" r="458" fill="{anel}"/><circle cx="500" cy="500" r="355" fill="{CR}"/><circle cx="500" cy="500" r="350" fill="{miolo}"/>
<g clip-path="url(#mio)">{vec('tatu_cor',500-bw/2-25,215,bw,bh)}</g>
<text font-family="Alfa Slab One" font-size="104" fill="{txt}" stroke="{TI}" stroke-width="6" paint-order="stroke" letter-spacing="6"><textPath href="#up" startOffset="50%" text-anchor="middle">MORMAÇO</textPath></text>
<text font-family="Oswald" font-weight="600" font-size="48" fill="{CR}" letter-spacing="10" dy="-10"><textPath href="#dn" startOffset="50%" text-anchor="middle">BAR E PETISCARIA</textPath></text>
<text x="88" y="515" font-size="40" fill="{estrela}" text-anchor="middle">✦</text><text x="912" y="515" font-size="40" fill="{estrela}" text-anchor="middle">✦</text>
</svg>'''
# paleta viva
CR,TO,VE,MA='#FFF5E1','#E3311D','#00924A','#FFB703'
pages={
 'A_viva':placa(CR,TO,VE,MA,disco=VE,bg=CR,word=CR),
 'A_amarela':placa(CR,TO,VE,MA,disco=MA,bg=CR,word=CR),
 'A_amarela_fundo_verde':placa(CR,TO,'#0B6B37',MA,disco=MA,bg=VE,word=CR),
 'B_viva':selo(CR,TO,VE,MA,CR,CR),
 'B_amarela':selo(CR,VE,MA,MA,CR,CR),
 'B_amarela_anel_vermelho':selo(CR,TO,MA,MA,CR,VE),
}
head='<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>@page{size:WWpx HHpx;margin:0}html,body{margin:0;width:WWpx;height:HHpx;overflow:hidden}</style></head><body>'
for n,s in pages.items():
    w,h=re.search(r'width="(\d+)" height="(\d+)"',s).groups()
    open(n+'.html','w',encoding='utf-8').write(head.replace('WW',w).replace('HH',h)+s+'</body></html>')
