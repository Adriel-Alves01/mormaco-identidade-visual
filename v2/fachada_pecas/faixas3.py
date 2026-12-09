# Primeira leva (F1–F5) com "BAR E PETISCARIA" pequeno embaixo do nome.
exec(open('pecas.py',encoding='utf-8').read().split('F=[')[0])
FS,Y,YS=96,86,138            # nome ~0,75 m de letra, sub ~0,2 m
def faixa(corpo,cor,extra=''): return f'<svg viewBox="0 0 1600 150" width="1520" height="142.5">{DEFS}<defs>{extra}</defs>{acm(1600,150,cor)}{corpo}</svg>'
def nm(cor,sombra=None,d=6,fill=None):
    t=lambda c,dx:f'<text x="{800+dx}" y="{Y+dx}" text-anchor="middle" font-family="Alfa Slab One" font-size="{FS}" letter-spacing="4" fill="{c}">MORMAÇO</text>'
    return (t(sombra,d) if sombra else '')+t(cor,0)
def sub(cor,filete=None,ls=16,fs=25):
    s=f'<text x="600" y="{YS}" font-family="Oswald" font-weight="600" font-size="{fs}" textLength="400" lengthAdjust="spacing" fill="{cor}">BAR E PETISCARIA</text>'
    if filete: s+=f'<rect x="530" y="{YS-10}" width="54" height="3" fill="{filete}"/><rect x="1016" y="{YS-10}" width="54" height="3" fill="{filete}"/>'
    return s
def horizonte(x0,x1,y):
    return ''.join(f'<rect x="{x0}" y="{y+dy}" width="{x1-x0}" height="{h}" rx="{h/2}" fill="{c}"/>' for dy,h,c in ((0,5,'#F2AE1C'),(14,8,'#F58A2A'),(31,11,'#E0402A')))
solO=lambda cor:f'''<g data-oo="37"><text class="t1" y="{Y}" font-family="Alfa Slab One" font-size="{FS}" letter-spacing="4" fill="{cor}">M</text>
<g class="disco"><clipPath id="cd"><circle r="37"/></clipPath><circle r="37" fill="url(#poente)"/><g clip-path="url(#cd)"><rect x="-50" y="10" width="100" height="5" fill="#F2AE1C"/><rect x="-50" y="20" width="100" height="6" fill="#F2AE1C"/><rect x="-50" y="32" width="100" height="9" fill="#F2AE1C"/></g><circle r="37" fill="none" stroke="#1E1914" stroke-width="5"/></g>
<text class="t2" y="{Y}" font-family="Alfa Slab One" font-size="{FS}" letter-spacing="4" fill="{cor}">RMAÇO</text></g>'''
tarja=lambda cor,txt:f'<path d="M575,{YS-25} H1025 L1010,{YS-9} L1025,{YS+7} H575 L590,{YS-9} Z" fill="{cor}"/>'+sub(txt,fs=23).replace(f'y="{YS}"',f'y="{YS-0}"')
F=[('F1b · Vermelho clássico','ACM vermelho de hoje, nome creme com sombra escura e "BAR E PETISCARIA" em creme, com filetes amarelos dos lados.',faixa(nm(CR,TI)+sub(CR,MA),'#C8302A')),
   ('F2b · Preto com pôr do sol','ACM preto, nome amarelo, faixas do horizonte saindo das pontas e o complemento em laranja.',faixa(horizonte(60,420,50)+horizonte(1180,1540,50)+nm(MA)+sub('#F58A2A'),'#1C1A19')),
   ('F3b · O do sol','ACM creme, o primeiro O vira o sol se pondo e o complemento vem em vermelho.',faixa(solO(TI)+sub(TO,MA),'#F4EFE6')),
   ('F4b · Verde bandeira','ACM verde, nome creme com sombra vermelha e o complemento em amarelo.',faixa(nm(CR,TO)+sub(MA),VE)),
   ('F5b · Amarelo do briefing','ACM amarelo, nome escuro com sombra vermelha e o complemento escuro, com filetes vermelhos.',faixa(nm(TI,TO,5)+sub(TI,TO),MA)),
   ('F1c · Vermelho com tarja verde','Igual à F1b, mas o complemento vai numa tarja verde, como a fita da logo principal.',faixa(nm(CR,TI)+tarja(VE,CR),'#C8302A')),
   ('F3c · O do sol no preto','A F3b invertida: ACM preto, nome creme, complemento amarelo. Fica mais forte à noite.',faixa(solO(CR)+sub(MA,'#F58A2A'),'#1C1A19'))]
js=f'''<script>document.fonts.load('96px "Alfa Slab One"').then(()=>{{for(const g of document.querySelectorAll('[data-oo]')){{const R=+g.dataset.oo,a=g.querySelector('.t1'),b=g.querySelector('.t2'),d=g.querySelector('.disco');
const wa=a.getComputedTextLength(),wb=b.getComputedTextLength(),gap=9,x0=800-(wa+2*gap+2*R+wb)/2;
a.setAttribute('x',x0);b.setAttribute('x',x0+wa+2*gap+2*R);d.setAttribute('transform',`translate(${{x0+wa+gap+R}},{Y-34})`)}}}})</script>'''
open('faixas_nome_sub.html','w',encoding='utf-8').write(head.replace('WW','1600').replace('HH',str(80+len(F)*250))+''.join(f'<div class="b"><h2>{t}</h2>{s}<p>{d}</p></div>' for t,d,s in F)+js+'</body></html>')
