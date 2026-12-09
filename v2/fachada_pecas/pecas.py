# Peças soltas da fachada V2: faixas do nome (frente 16×1,5 m) e peças de quina em LED.
import json,re
TO,CR,TI,MA,VE,TU='#C8402A','#F6EFE3','#1E1914','#F2AE1C','#1E7F4A','#13A39A'
T=json.load(open('tatu_linhas.json'))
area=lambda p:(lambda n:abs(sum(n[i][0]*n[i-1][1]-n[i-1][0]*n[i][1] for i in range(len(n))))/2)([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',p)])
T['lente']=sorted(T['lente'],key=area)[-2:]
head='<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>@page{size:WWpx HHpx;margin:0}html,body{margin:0;width:WWpx;height:HHpx;overflow:hidden;background:#e9e3d8;font-family:Oswald}h2{font:600 26px Oswald;margin:0 0 6px;color:#1E1914;letter-spacing:2px}p{margin:4px 0 0;font:500 17px Oswald;color:#6b5f52}.b{margin:0 0 34px}</style></head><body style="padding:40px;box-sizing:border-box">'
def acm(w,h,cor):
    s=''.join(f'<rect x="{x}" y="0" width="2" height="{h}" fill="#000" opacity=".22"/>' for x in range(125,w,125))
    return f'<rect width="{w}" height="{h}" fill="{cor}"/><rect width="{w}" height="{h}" fill="url(#brilho)"/>{s}<rect width="{w}" height="3" fill="#b9bdbf"/><rect y="{h-3}" width="{w}" height="3" fill="#b9bdbf"/>'
DEFS=f'''<defs><linearGradient id="brilho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".10"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".12"/></linearGradient>
<linearGradient id="poente" x1="0" y1="0" x2="0" y2="1"><stop offset="0.1" stop-color="#B8241A"/><stop offset="0.6" stop-color="#E0402A"/><stop offset="1" stop-color="#F58A2A"/></linearGradient>
<filter id="neon" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9" result="b"/><feGaussianBlur in="SourceGraphic" stdDeviation="2.5" result="c"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="c"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="lados"><rect width="110" height="600"/><rect x="470" width="130" height="600"/></clipPath><filter id="tubo"><feDropShadow dx="3" dy="4" stdDeviation="2" flood-color="#000" flood-opacity=".35"/></filter></defs>'''
def nome(x,y,fs,cor,sombra=None,dx=7,extra=''):
    s=f'<text x="{x+dx}" y="{y+dx}" text-anchor="middle" font-family="Alfa Slab One" font-size="{fs}" letter-spacing="4" fill="{sombra}">MORMAÇO</text>' if sombra else ''
    return s+f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Alfa Slab One" font-size="{fs}" letter-spacing="4" fill="{cor}" {extra}>MORMAÇO</text>'
def faixa(corpo,acmcor): return f'<svg viewBox="0 0 1600 150" width="1520" height="142.5">{DEFS}{acm(1600,150,acmcor)}{corpo}</svg>'
def horizonte(x0,x1,y,lado):  # 3 faixas de pôr do sol que afinam em direção ao nome
    out=''
    for i,(dy,h) in enumerate(((0,6),(16,9),(36,13))):
        out+=f'<rect x="{x0}" y="{y+dy}" width="{x1-x0}" height="{h}" rx="{h/2}" fill="{["#F2AE1C","#F58A2A","#E0402A"][i]}"/>'
    return out
# O do sol: "M" + disco + "RMAÇO" montado no navegador (medindo as letras)
solO='''<g id="solO"><text id="t1" y="118" font-family="Alfa Slab One" font-size="128" letter-spacing="4" fill="#1E1914">M</text>
<g id="disco"><clipPath id="cd"><circle r="50"/></clipPath><circle r="50" fill="url(#poente)"/><g clip-path="url(#cd)"><rect x="-60" y="12" width="120" height="6" fill="#F2AE1C"/><rect x="-60" y="25" width="120" height="8" fill="#F2AE1C"/><rect x="-60" y="40" width="120" height="11" fill="#F2AE1C"/></g><circle r="50" fill="none" stroke="#1E1914" stroke-width="6"/></g>
<text id="t2" y="118" font-family="Alfa Slab One" font-size="128" letter-spacing="4" fill="#1E1914">RMAÇO</text></g>'''
js='''<script>document.fonts.load('128px "Alfa Slab One"').then(()=>{const a=document.getElementById('t1'),b=document.getElementById('t2'),d=document.getElementById('disco');
const wa=a.getComputedTextLength(),wb=b.getComputedTextLength(),R=50,gap=10,tot=wa+gap+2*R+gap+wb,x0=800-tot/2;
a.setAttribute('x',x0);d.setAttribute('transform',`translate(${x0+wa+gap+R},${118-46})`);b.setAttribute('x',x0+wa+2*gap+2*R)})</script>'''
F=[('F1 · Vermelho clássico','O ACM vermelho que já existe, nome creme com a sombra escura da logo. A troca mais simples e barata.',faixa(nome(800,120,128,CR,TI),'#C8302A')),
   ('F2 · Preto com pôr do sol','ACM preto, nome em amarelo manga e as faixas do horizonte saindo das pontas. Puxa o pôr do sol da logo principal.',faixa(horizonte(60,392,48,'e')+horizonte(1208,1540,48,'d')+nome(800,120,128,MA),'#1C1A19')),
   ('F3 · O do sol','ACM creme e o primeiro O vira o sol se pondo, igual ao círculo da logo principal. O nome vira a própria marca, sem precisar do tatu.',faixa(solO,'#F4EFE6')),
   ('F4 · Verde bandeira','ACM verde, nome creme com sombra vermelha. Conversa com a variação de círculo verde.',faixa(nome(800,120,128,CR,TO),VE)),
   ('F5 · Amarelo do briefing','ACM amarelo manga (a cor do Mormaço no briefing), nome em tinta escura com sombra vermelha. É a que mais se destaca de longe.',faixa(nome(800,120,128,TI,TO,6),MA))]
html=head.replace('WW','1600').replace('HH',str(80+len(F)*250))+''.join(f'<div class="b"><h2>{t}</h2>{s}<p>{d}</p></div>' for t,d,s in F)+js+'</body></html>'
open('faixas_nome.html','w',encoding='utf-8').write(html)

# ---------- quinas em LED ----------
bx,by,bw,bh=T['bb']
import base64
B={f'{n}_{e}':base64.b64encode(open(f'tatu_led_{n}_{e}.png','rb').read()).decode() for n in ('cr','la') for e in ('dia','noite')}
def tatu(cx,cy,h,aceso):
    w=h*1000/1063; e='noite' if aceso else 'dia'; f='url(#neon)' if aceso else 'url(#tubo)'
    return ''.join(f'<image filter="{f}" href="data:image/png;base64,{B[n+"_"+e]}" x="{cx-w/2:.0f}" y="{cy-h/2:.0f}" width="{w:.0f}" height="{h:.0f}"/>' for n in ('cr','la'))
def sol(cx,cy,R,cor_c,cor_f,sw,aceso,mask=''):
    f=' filter="url(#neon)"' if aceso else ' filter="url(#tubo)"'
    fx=''.join(f'<line x1="{cx-(R*R-(dy)**2)**.5+sw*1.6:.0f}" y1="{cy+dy}" x2="{cx+(R*R-(dy)**2)**.5-sw*1.6:.0f}" y2="{cy+dy}"/>' for dy in (R*.35,R*.55,R*.75))
    return f'<g{f}><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{cor_c}" stroke-width="{sw}"/><g stroke="{cor_f}" stroke-width="{sw}" stroke-linecap="round" {mask}>{fx}</g></g>'
def quina(n,aceso,bg):
    c_cr='#FFF3DF' if aceso else '#EFE6D6'; c_la='#FF7A3A' if aceso else '#E9A07C'; c_am='#FFC23A' if aceso else '#E8CC8A'
    if n==1: corpo=sol(300,300,265,c_am,c_la,12,aceso,'clip-path="url(#lados)"')+tatu(300,310,440,aceso)
    if n==2: corpo=tatu(300,300,500,aceso)
    if n==3:
        f=' filter="url(#neon)"' if aceso else ' filter="url(#tubo)"'
        corpo=sol(300,300,250,c_am,c_la,12,aceso)+f'<text x="300" y="388" text-anchor="middle" font-family="Alfa Slab One" font-size="300" fill="none" stroke="{c_cr}" stroke-width="10"{f}>Ç</text>'
    return f'<svg viewBox="0 0 600 600" width="340" height="340">{DEFS}<rect width="600" height="600" fill="{bg}"/>{"" if aceso else acm(600,600,bg)[0:0]}{corpo}</svg>'
Q=[(1,'Q1 · Tatu no pôr do sol','Tatu V2 simplificado: só contorno, chapéu, óculos, boca, faixas do casco e copo, tirados do próprio desenho. Dentro do sol se pondo, como a logo principal.'),
   (2,'Q2 · Só o tatu','O mesmo tatu simplificado, sem moldura. Duas cores: creme no tatu e laranja no chope.'),
   (3,'Q3 · Ç no sol','Monograma: o Ç do MORMAÇO dentro do sol se pondo. O mais simples e barato de fazer em LED.')]
cel=lambda n,t,d:f'''<div style="margin-bottom:30px"><h2>{t}</h2><div style="display:flex;gap:24px;align-items:center">
{quina(n,False,"#C8302A")}{quina(n,False,"#1C1A19")}{quina(n,True,"#0b0b0d")}<p style="width:340px">{d}<br><br><small>Dia sobre ACM vermelho · dia sobre ACM preto · aceso à noite</small></p></div></div>'''
open('quinas_led.html','w',encoding='utf-8').write(head.replace('WW','1600').replace('HH','1340')+''.join(cel(*q) for q in Q)+'</body></html>')
