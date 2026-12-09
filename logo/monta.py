import cv2,numpy as np,math
def crop(n,out,w=1400):
    im=cv2.imread(n,cv2.IMREAD_UNCHANGED); ys,xs=np.where(im[...,3]>10)
    im=im[ys.min():ys.max()+1,xs.min():xs.max()+1]
    im=cv2.resize(im,(w,int(w*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA); cv2.imwrite(out,im); return im.shape[1]/im.shape[0]
ar=crop('tatu_halo.png','a_tatu.png'); crop('tatu_1cor_halo.png','a_tatu1.png')
b=cv2.imread('tatu_cor.png',cv2.IMREAD_UNCHANGED)[420:2240,600:3360]; cv2.imwrite('c_busto.png',cv2.resize(b,(1380,910),interpolation=cv2.INTER_AREA))
# tatu inteiro sem halo (para o selo, recortado pelo circulo)
crop('tatu_cor.png','b_tatu.png')
def vec(n,x,y,w,h):
    t=open(n+'_body.txt').read(); bb,body=t.split(chr(10),1)
    return f'<svg x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" viewBox="{bb}" preserveAspectRatio="xMidYMid meet">{body}</svg>'
CR,TO,VE,MA,TI='#F6EFE3','#C8402A','#1E7F4A','#F2AE1C','#1E1914'
def tampinha(cx,cy,R,r,n=21):
    p=[]
    for i in range(n*2):
        a=math.pi*2*i/(n*2); rr=R if i%2==0 else r
        p.append(f'{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(p)}" fill="{TI}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>'
tw=600; th=tw/ar; ttop=640+0.18*th-th
def placaA(fill_word=CR,fill_placa=TO,fita=VE,tatu='tatu_halo',sol=VE,bg=CR):
    return f'''<svg viewBox="0 0 1000 1100" width="1000" height="1100" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<rect width="1000" height="1100" fill="{bg}"/>
<circle cx="500" cy="640" r="390" fill="{sol}" stroke="{TI}" stroke-width="8"/>
{vec(tatu,500-tw/2,ttop,tw,th)}
<path d="M60,640 H940 L940,640 L970,670 V890 L940,920 H60 L30,890 V670 Z" fill="{fill_placa}" stroke="{TI}" stroke-width="10" stroke-linejoin="round"/>
<path d="M74,654 H926 L956,684 V876 L926,906 H74 L44,876 V684 Z" fill="none" stroke="{CR}" stroke-width="4"/>
<text x="508" y="838" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{TI}">MORMAÇO</text>
<text x="500" y="830" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="{fill_word}" stroke="{TI}" stroke-width="8" paint-order="stroke">MORMAÇO</text>
<path d="M120,900 H880 L850,945 L880,990 H120 L150,945 Z" fill="{fita}" stroke="{TI}" stroke-width="8" stroke-linejoin="round"/>
<text x="500" y="962" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="46" letter-spacing="8" fill="{CR}">BAR E PETISCARIA</text>
</svg>'''
bw=640; bh=bw/ar
selo=f'''<svg viewBox="0 0 1000 1000" width="1000" height="1000" xmlns="http://www.w3.org/2000/svg">
<defs><clipPath id="mio"><circle cx="500" cy="500" r="350"/></clipPath>
<path id="up" d="M500,500 m-402,0 a402,402 0 1,1 804,0"/><path id="dn" d="M500,500 m-440,0 a440,440 0 0,0 880,0"/></defs>
<rect width="1000" height="1000" fill="{CR}"/>
{tampinha(500,500,495,470)}
<circle cx="500" cy="500" r="458" fill="{TO}"/>
<circle cx="500" cy="500" r="355" fill="{CR}"/>
<circle cx="500" cy="500" r="350" fill="{VE}"/>
<g clip-path="url(#mio)">{vec('tatu_cor',500-bw/2-25,215,bw,bh)}</g>
<text font-family="Alfa Slab One" font-size="104" fill="{CR}" stroke="{TI}" stroke-width="6" paint-order="stroke" letter-spacing="6"><textPath href="#up" startOffset="50%" text-anchor="middle">MORMAÇO</textPath></text>
<text font-family="Oswald" font-weight="600" font-size="48" fill="{CR}" letter-spacing="10" dy="-10"><textPath href="#dn" startOffset="50%" text-anchor="middle">BAR E PETISCARIA</textPath></text>
<text x="88" y="515" font-size="40" fill="{MA}" text-anchor="middle">✦</text><text x="912" y="515" font-size="40" fill="{MA}" text-anchor="middle">✦</text>
</svg>'''
hz=f'''<svg viewBox="0 0 1500 500" width="1500" height="500" xmlns="http://www.w3.org/2000/svg">
<defs><clipPath id="d"><circle cx="250" cy="250" r="216"/></clipPath></defs>
<rect width="1500" height="500" fill="{CR}"/>
<circle cx="250" cy="250" r="220" fill="{VE}" stroke="{TI}" stroke-width="8"/>
<image href="c_busto.png" x="30" y="60" width="480" height="317" clip-path="url(#d)"/>
<text x="535" y="265" font-family="Alfa Slab One" font-size="150" fill="{TO}">MORMAÇO</text>
<text x="530" y="260" font-family="Alfa Slab One" font-size="150" fill="{TI}">MORMAÇO</text>
<rect x="534" y="304" width="900" height="4" fill="{TO}"/>
<text x="534" y="370" font-family="Oswald" font-weight="600" font-size="52" letter-spacing="13" fill="{VE}">BAR E PETISCARIA</text>
</svg>'''
fav=''.join(f'''<svg viewBox="0 0 100 100" width="{s}" height="{s}" style="margin:10px"><rect x="3" y="3" width="94" height="94" rx="18" fill="{TO}" stroke="{TI}" stroke-width="{4 if s>=32 else 0}"/><text x="50" y="74" text-anchor="middle" font-family="Alfa Slab One" font-size="70" fill="{CR}">Ç</text></svg>''' for s in (200,64,32))
icone=f'''<svg viewBox="0 0 500 500" width="420" height="420"><defs><clipPath id="d2"><circle cx="250" cy="250" r="216"/></clipPath></defs><circle cx="250" cy="250" r="220" fill="{VE}" stroke="{TI}" stroke-width="8"/><image href="c_busto.png" x="30" y="60" width="480" height="317" clip-path="url(#d2)"/></svg>'''
um=placaA(fill_word=CR,fill_placa=TI,fita=TI,tatu='tatu_1cor_halo',sol=TI).replace(f'fill="{TI}">BAR',f'fill="{TI}">BAR')
head0='<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>body{margin:0;background:#cfc8bb}</style></head><body>'
pages={'A_principal':placaA(),'B_selo':selo,'C_horizontal':hz,'D_umacor':um,
 'E_icones':f'<div style="background:{CR};padding:30px;display:flex;align-items:center;gap:30px;width:1100px">{icone}{fav}</div>'}
import re
for n,s in pages.items():
    m=re.search(r'width="(\d+)" height="(\d+)"',s); w,h=m.groups() if n!='E_icones' else ('1160','480')
    head=head0.replace('<style>',f'<style>@page{{size:{w}px {h}px;margin:0}}html,body{{width:{w}px;height:{h}px;overflow:hidden}}')
    open(f'{n}.html','w',encoding='utf-8').write(head+s+'</body></html>')
