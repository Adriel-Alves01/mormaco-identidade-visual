# Variação do Briefing: amarelo dominante (55%), vermelho (25%), verde turquesa (20%).
import cv2,math,re,os
L='../logo/'
ar=(lambda i:i.shape[1]/i.shape[0])(cv2.imread(L+'a_tatu.png'))
TI='#1E1914'; AM='#F6B41E'; AM2='#E79A0C'; TO='#E0402A'; TU='#13A39A'; TU2='#0B7F78'; CR='#FFF4E0'
MASC={'#B4532E':'#CC4A1C','#E6B67F':'#F2B06A','#C98E55':'#DC8A45','#C88D54':'#DC8A45','#C68C53':'#DC8A45',
      '#EED9A4':'#F8E2A2','#C8402A':TO,'#F2AE1C':'#FFC93C','#E39482':'#F2897A','#F6EFE3':CR}
def vec(n,x,y,w,h):
    t=open(L+n+'_body.txt').read()
    for k,v in MASC.items(): t=t.replace(k,v)
    bb,b=t.split(chr(10),1)
    return f'<svg x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" viewBox="{bb}" preserveAspectRatio="xMidYMid meet">{b}</svg>'
def raios(cx,cy,r0,r1,n,cor,op=1):
    p=''
    for i in range(n):
        a0=2*math.pi*i/n; a1=a0+math.pi/n
        p+=f'<path d="M{cx},{cy} L{cx+r1*math.cos(a0):.1f},{cy+r1*math.sin(a0):.1f} L{cx+r1*math.cos(a1):.1f},{cy+r1*math.sin(a1):.1f} Z"/>'
    return f'<g fill="{cor}" opacity="{op}">{p}</g>'
def placa(y=640,word=CR,fita=TU):
    return f'''<path d="M60,{y} H940 L970,{y+30} V{y+250} L940,{y+280} H60 L30,{y+250} V{y+30} Z" fill="{TO}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>
<path d="M74,{y+14} H926 L956,{y+44} V{y+236} L926,{y+266} H74 L44,{y+236} V{y+44} Z" fill="none" stroke="{CR}" stroke-width="4"/>
<text x="508" y="{y+198}" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{TI}">MORMAÇO</text>
<text x="500" y="{y+190}" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{word}" stroke="{TI}" stroke-width="8" paint-order="stroke">MORMAÇO</text>
<path d="M120,{y+260} H880 L850,{y+305} L880,{y+350} H120 L150,{y+305} Z" fill="{fita}" stroke="{TI}" stroke-width="8" stroke-linejoin="round"/>
<text x="500" y="{y+322}" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="46" letter-spacing="8" fill="{CR}">BAR E PETISCARIA</text>'''
def svg(w,h,body): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
# 1 principal: fundo amarelo, sol (raios) atrás, círculo turquesa
tw=600; th=tw/ar; ttop=640+0.18*th-th
principal=svg(1000,1100,f'''<rect width="1000" height="1100" fill="{AM}"/>{raios(500,640,0,760,28,AM2)}
<circle cx="500" cy="640" r="390" fill="{TU}" stroke="{TI}" stroke-width="8"/>
<circle cx="500" cy="640" r="372" fill="none" stroke="{CR}" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round"/>
{vec('tatu_halo',500-tw/2,ttop,tw,th)}{placa()}''')
# 2 selo
def tampinha(cx,cy,R,r,n=21):
    p=[f'{cx+(R if i%2==0 else r)*math.cos(math.pi*i/n):.1f},{cy+(R if i%2==0 else r)*math.sin(math.pi*i/n):.1f}' for i in range(n*2)]
    return f'<polygon points="{" ".join(p)}" fill="{TI}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>'
bw=640; bh=bw/ar
selo=svg(1000,1000,f'''<defs><clipPath id="mio"><circle cx="500" cy="500" r="350"/></clipPath>
<path id="up" d="M500,500 m-402,0 a402,402 0 1,1 804,0"/><path id="dn" d="M500,500 m-440,0 a440,440 0 0,0 880,0"/></defs>
<rect width="1000" height="1000" fill="{AM}"/>{tampinha(500,500,495,470)}
<circle cx="500" cy="500" r="458" fill="{TO}"/><circle cx="500" cy="500" r="356" fill="{TU}"/><circle cx="500" cy="500" r="346" fill="{AM}"/>
<g clip-path="url(#mio)">{raios(500,500,0,520,24,AM2)}{vec('tatu_cor',500-bw/2-25,215,bw,bh)}</g>
<text font-family="Alfa Slab One" font-size="104" fill="{CR}" stroke="{TI}" stroke-width="6" paint-order="stroke" letter-spacing="6"><textPath href="#up" startOffset="50%" text-anchor="middle">MORMAÇO</textPath></text>
<text font-family="Oswald" font-weight="600" font-size="48" fill="{CR}" letter-spacing="10" dy="-10"><textPath href="#dn" startOffset="50%" text-anchor="middle">BAR E PETISCARIA</textPath></text>
<circle cx="88" cy="500" r="16" fill="{TU}" stroke="{TI}" stroke-width="4"/><circle cx="912" cy="500" r="16" fill="{TU}" stroke="{TI}" stroke-width="4"/>''')
# 3 marca sem mascote: meio sol nascendo atrás da placa
def sol(cx,cy,r,n,cor):
    p=''
    for i in range(n):
        a=2*math.pi*i/n; a0=a-math.pi/n*0.45; a1=a+math.pi/n*0.45
        p+=f'<path d="M{cx+(r+14)*math.cos(a0):.1f},{cy+(r+14)*math.sin(a0):.1f} L{cx+(r+95)*math.cos(a):.1f},{cy+(r+95)*math.sin(a):.1f} L{cx+(r+14)*math.cos(a1):.1f},{cy+(r+14)*math.sin(a1):.1f} Z"/>'
    return f'<g fill="{cor}" stroke="{TI}" stroke-width="6" stroke-linejoin="round">{p}</g><circle cx="{cx}" cy="{cy}" r="{r}" fill="{cor}" stroke="{TI}" stroke-width="8"/>'
sem=svg(1000,700,f'''<rect width="1000" height="700" fill="{AM}"/>
<defs><clipPath id="top"><rect width="1000" height="262"/></clipPath></defs>
<g clip-path="url(#top)">{sol(500,262,150,16,TO)}<circle cx="500" cy="262" r="112" fill="none" stroke="{CR}" stroke-width="5"/></g>
<g transform="translate(0,-380)">{placa(640)}</g>''')
# 4 só tipografia (1 linha, para fachada estreita)
tipo=svg(1600,440,f'''<rect width="1600" height="440" fill="{AM}"/>
<text x="808" y="238" text-anchor="middle" font-family="Alfa Slab One" font-size="230" letter-spacing="6" fill="{TI}">MORMAÇO</text>
<text x="800" y="228" text-anchor="middle" font-family="Alfa Slab One" font-size="230" letter-spacing="6" fill="{TO}" stroke="{TI}" stroke-width="10" paint-order="stroke">MORMAÇO</text>
<rect x="250" y="320" width="1100" height="70" fill="{TU}" stroke="{TI}" stroke-width="6"/>
<text x="800" y="372" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="44" letter-spacing="22" fill="{CR}">BAR E PETISCARIA</text>''')
# 5 negativo vermelho (25%) e turquesa
neg=svg(1600,440,f'''<rect width="1600" height="440" fill="{TO}"/>
<text x="808" y="238" text-anchor="middle" font-family="Alfa Slab One" font-size="230" letter-spacing="6" fill="{TI}">MORMAÇO</text>
<text x="800" y="228" text-anchor="middle" font-family="Alfa Slab One" font-size="230" letter-spacing="6" fill="{AM}" stroke="{TI}" stroke-width="10" paint-order="stroke">MORMAÇO</text>
<text x="800" y="337" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="44" letter-spacing="22" fill="{CR}">BAR E PETISCARIA</text>''').replace('y="337"','y="380"')
pages={'A_briefing':principal,'B_selo_briefing':selo,'C_sem_mascote':sem,'D_tipografica':tipo,'D_tipografica_vermelha':neg}
head='<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>@page{size:WWpx HHpx;margin:0}html,body{margin:0;width:WWpx;height:HHpx;overflow:hidden}</style></head><body>'
for n,s in pages.items():
    w,h=re.search(r'width="(\d+)" height="(\d+)"',s).groups()
    open(n+'.html','w',encoding='utf-8').write(head.replace('WW',w).replace('HH',h)+s+'</body></html>')
