# Mais variações da faixa do nome: tatu no O e letras riscadas de pôr do sol.
import base64,cv2
exec(open('pecas.py',encoding='utf-8').read().split('F=[')[0])
b=cv2.imread('../logo/c_busto.png',-1); b=cv2.resize(b,(500,int(500*b.shape[0]/b.shape[1])),interpolation=cv2.INTER_AREA)
BUSTO=base64.b64encode(cv2.imencode('.png',b)[1]).decode(); bar=b.shape[0]/b.shape[1]
LED=base64.b64encode(open('tatu_led_cr_dia.png','rb').read()).decode()
Y,FS=120,128; TOP=Y-FS*.72
def faixa(corpo,cor,extra=''): return f'<svg viewBox="0 0 1600 150" width="1520" height="142.5">{DEFS}<defs>{extra}</defs>{acm(1600,150,cor)}{corpo}</svg>'
def listra(id,bands):   # degradê de cortes secos: [(cor,ini,fim),...]
    st=''.join(f'<stop offset="{a}" stop-color="{c}"/><stop offset="{b}" stop-color="{c}"/>' for c,a,b in bands)
    return f'<linearGradient id="{id}" gradientUnits="userSpaceOnUse" x1="0" y1="{TOP}" x2="0" y2="{Y}">{st}</linearGradient>'
def txt(fill,extra='',dx=0,dy=0,s='MORMAÇO'): return f'<text x="{800+dx}" y="{Y+dy}" text-anchor="middle" font-family="Alfa Slab One" font-size="{FS}" letter-spacing="4" fill="{fill}" {extra}>{s}</text>'
def comO(fill,disco,R=58,extra='',sombra=None):   # M + disco + RMAÇO, posicionado no navegador
    sh=lambda c,d:f'<text class="t1" y="{Y+d}" font-family="Alfa Slab One" font-size="{FS}" letter-spacing="4" fill="{c}">M</text><text class="t2" y="{Y+d}" font-family="Alfa Slab One" font-size="{FS}" letter-spacing="4" fill="{c}">RMAÇO</text>'
    s=f'<g data-oo="{R}" data-d="7">{sh(sombra,7)}</g>' if sombra else ''
    return s+f'<g data-oo="{R}" data-d="0" {extra}>{sh(fill,0)}<g class="disco">{disco}</g></g>'
def disco_sol(R,dentro=''):
    return f'''<clipPath id="cd{R}{len(dentro)}"><circle r="{R}"/></clipPath><circle r="{R}" fill="url(#poente)"/>
<g clip-path="url(#cd{R}{len(dentro)})"><rect x="-80" y="{R*.25}" width="160" height="{R*.1}" fill="#F2AE1C"/><rect x="-80" y="{R*.45}" width="160" height="{R*.14}" fill="#F2AE1C"/><rect x="-80" y="{R*.7}" width="160" height="{R*.2}" fill="#F2AE1C"/>{dentro}</g>
<circle r="{R}" fill="none" stroke="#1E1914" stroke-width="6"/>'''
busto=lambda R:f'<image href="data:image/png;base64,{BUSTO}" x="{-R*1.15}" y="{-R*1.02}" width="{R*2.3}" height="{R*2.3*bar}"/>'
led=lambda R:f'<image href="data:image/png;base64,{LED}" x="{-R*.86}" y="{-R*.88}" width="{R*1.72}" height="{R*1.72*1.063}"/>'
SUN=[('#F2AE1C',0,.42),('#1C1A19',.42,.49),('#F58A2A',.49,.68),('#1C1A19',.68,.75),('#E0402A',.75,1)]
RISCO=[(CR,0,.5),('#F2AE1C',.5,.6),(CR,.6,.67),('#F58A2A',.67,.79),(CR,.79,.86),('#F2AE1C',.86,1)]
DEG='<linearGradient id="deg" gradientUnits="userSpaceOnUse" x1="0" y1="%s" x2="0" y2="%s"><stop offset="0" stop-color="#F2AE1C"/><stop offset=".55" stop-color="#F58A2A"/><stop offset="1" stop-color="#D0302A"/></linearGradient>'%(TOP,Y)
F=[('F6 · Tatu no O','O primeiro O vira o círculo da logo principal em miniatura: o tatu V2 pintado dentro do sol se pondo. ACM creme, nome escuro.',faixa(comO(TI,disco_sol(60,busto(60)),60),'#F4EFE6')),
   ('F7 · Tatu em LED no O','ACM preto, nome amarelo e o O vira um anel com o tatu simplificado em traço. De noite o O acende junto com a quina.',faixa(comO(MA,f'<circle r="60" fill="#1C1A19" stroke="#F2AE1C" stroke-width="7"/>{led(60)}',60),'#1C1A19')),
   ('F8 · Letras de pôr do sol','As letras são cortadas em três faixas: amarelo, laranja e vermelho, como o sol descendo no horizonte. ACM preto para as cores brilharem.',faixa(txt('url(#s1)'),'#1C1A19',listra('s1',SUN))),
   ('F9 · Riscos de horizonte','Letras creme com riscos amarelo e laranja na metade de baixo, como as faixas do sol na logo. ACM vermelho.',faixa(txt(TI,dx=6,dy=6)+txt('url(#s2)'),'#C8302A',listra('s2',RISCO))),
   ('F10 · Degradê do fim de tarde','Letras em degradê do amarelo ao vermelho com contorno e sombra escuros. ACM creme.',faixa(txt(TI,dx=7,dy=7)+txt('url(#deg)','stroke="#1E1914" stroke-width="5" paint-order="stroke"'),'#F4EFE6',DEG)),
   ('F11 · Sombra listrada','Nome creme com três sombras em degrau: amarelo, laranja e vermelho. Efeito de letreiro antigo, bem de boteco. ACM preto.',faixa(txt('#E0402A',dx=15,dy=15)+txt('#F58A2A',dx=10,dy=10)+txt('#F2AE1C',dx=5,dy=5)+txt(CR),'#1C1A19')),
   ('F12 · Pôr do sol completo','Junta as duas ideias: letras listradas de pôr do sol e o tatu pintado no O. ACM preto.',faixa(comO('url(#s3)',disco_sol(60,busto(60)),60),'#1C1A19',listra('s3',SUN))),
   ('F13 · Tatu no O com riscos','Letras creme riscadas de amarelo e laranja, e o O com o tatu no sol. ACM vermelho, que já existe lá.',faixa(comO('url(#s4)',disco_sol(60,busto(60)),60,sombra=TI),'#C8302A',listra('s4',RISCO)))]
js='''<script>document.fonts.load('128px "Alfa Slab One"').then(()=>{for(const g of document.querySelectorAll('[data-oo]')){const R=+g.dataset.oo,dd=+g.dataset.d,a=g.querySelector('.t1'),b=g.querySelector('.t2'),d=g.querySelector('.disco');
const wa=a.getComputedTextLength(),wb=b.getComputedTextLength(),gap=12,x0=800-(wa+2*gap+2*R+wb)/2;
a.setAttribute('x',x0+dd);b.setAttribute('x',x0+wa+2*gap+2*R+dd);if(d)d.setAttribute('transform',`translate(${x0+wa+gap+R},${120-46})`)}})</script>'''
open('faixas_nome_2.html','w',encoding='utf-8').write(head.replace('WW','1600').replace('HH',str(80+len(F)*250))+''.join(f'<div class="b"><h2>{t}</h2>{s}<p>{d}</p></div>' for t,d,s in F)+js+'</body></html>')
