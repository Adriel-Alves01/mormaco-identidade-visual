CR,TO,VE,MA,TI='#F6EFE3','#C8402A','#1E7F4A','#F2AE1C','#1E1914'
def cmyk(h):
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]; k=1-max(r,g,b)
    if k==1: return '0 0 0 100'
    return ' '.join(str(round(100*v)) for v in ((1-r-k)/(1-k),(1-g-k)/(1-k),(1-b-k)/(1-k),k))
def rgb(h): return ' '.join(str(int(h[i:i+2],16)) for i in (1,3,5))
G='#2a7de1'  # cor das guias
def page(n,titulo,corpo,sub=''):
    return f'<section><header><span class="n">{n:02d}</span><h2>{titulo}</h2><span class="m">MORMAÇO · ESTRUTURA DA MARCA · V1</span></header>{f"<p class=sub>{sub}</p>" if sub else ""}<div class="c">{corpo}</div></section>'
def lab(x,y,t,a='start',c=G,s=30): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Oswald" font-weight="500" font-size="{s}" fill="{c}">{t}</text>'
P=[]
# capa
P.append(f'''<section class="capa"><div><p class="k">ESTRUTURA DA MARCA · PRIMEIRA OPÇÃO</p><h1>MORMAÇO</h1><p class="b">BAR E PETISCARIA</p>
<p class="t">Como a marca foi construída, do esboço às aplicações: grid, proporções, cores, versões e a variação com cores mais vivas.</p></div><img src="img/A_principal.png"></section>''')
# processo
P.append(page(1,'Processo',f'''<div class="proc">
<figure><img src="img/pb.png"><figcaption><b>1. Esboço</b>Desenho em traço de xilogravura. É a base de tudo e não foi redesenhado.</figcaption></figure><i>→</i>
<figure><img src="img/mascote_final.png"><figcaption><b>2. Cor</b>Cada área do desenho recebeu cor chapada, com o traço original preservado.</figcaption></figure><i>→</i>
<figure><img src="img/A_principal.png"><figcaption><b>3. Marca</b>O tatu sai da placa, com o círculo verde atrás e nome em letra grossa de boteco.</figcaption></figure><i>→</i>
<figure><img src="img/B_selo.png"><figcaption><b>4. Sistema</b>Selo de tampinha, versão horizontal, 1 cor, ícone e peças.</figcaption></figure></div>'''))
# construcao principal
g=f'''<svg viewBox="-330 0 1340 1080" style="height:100%;width:auto;flex:0 0 auto"><image href="img/A_principal.png" width="1000" height="1100"/>
<g fill="none" stroke="{G}" stroke-width="2.5">
<circle cx="500" cy="640" r="390" stroke-dasharray="10 8"/><line x1="500" y1="200" x2="500" y2="1060"/>
<rect x="30" y="640" width="940" height="280"/><line x1="-20" y1="830" x2="1000" y2="830"/><line x1="0" y1="725" x2="1000" y2="725" stroke-dasharray="4 6"/>
<rect x="120" y="900" width="760" height="90"/><line x1="200" y1="0" x2="200" y2="640" stroke-dasharray="4 6"/><line x1="800" y1="0" x2="800" y2="640" stroke-dasharray="4 6"/></g>
{lab(895,280,'círculo verde r 390','end')}{lab(510,1075,'eixo central')}{lab(-20,840,'linha de base','end')}{lab(-20,735,'altura das maiúsculas','end')}
{lab(795,60,'tatu: 60% da largura','end')}{lab(-20,955,'faixa 760 × 90','end')}{lab(-20,660,'placa 940 × 280','end')}</svg>'''
P.append(page(2,'Construção · logo principal',f'''<div class="split">{g}<div class="txt">
<h3>Tudo nasce do centro</h3><p>A logo é simétrica num eixo vertical. O círculo verde tem raio 390 com centro na linha superior da placa, por isso o tatu parece estar saindo de trás dela.</p>
<h3>Proporções</h3><ul><li>Placa: 940 × 280, cantos chanfrados de 30</li><li>Tatu: 600 de largura (60% da área), 18% da altura escondida atrás da placa</li><li>"MORMAÇO": corpo 150, maiúsculas com 105 de altura</li><li>Faixa verde: 760 × 90, pontas em V de 30</li><li>Contorno: 8 a 10 na cor tinta</li></ul>
<p class="nota">Medidas na grade de 1000 × 1100 do arquivo vetorial. Em qualquer tamanho, as proporções se mantêm.</p></div></div>'''))
# construcao selo
c=[(495,'tampinha: 21 dentes, r 470–495'),(458,'anel vermelho r 458'),(402,'texto superior em arco r 402'),(355,'filete creme'),(350,'miolo verde r 350')]
gs=''.join(f'<circle cx="500" cy="500" r="{r}" stroke-dasharray="{"10 8" if i%2 else "0"}"/>' for i,(r,_) in enumerate(c))
ls=''.join(lab(1020,120+i*56,t,s=34) for i,(r,t) in enumerate(c))
ls+=''.join(f'<line x1="{500+r*0.707:.0f}" y1="{500-r*0.707:.0f}" x2="1015" y2="{110+i*56}" stroke="{G}" stroke-width="1.5"/>' for i,(r,_) in enumerate(c))
P.append(page(3,'Construção · selo',f'''<div class="split"><svg viewBox="0 0 1560 1000" style="width:860px;height:auto;flex:0 0 auto"><image href="img/B_selo.png" width="1000" height="1000"/><g fill="none" stroke="{G}" stroke-width="2.5">{gs}<line x1="500" y1="0" x2="500" y2="1000"/><line x1="0" y1="500" x2="1000" y2="500"/></g>{ls}</svg>
<div class="txt"><h3>Cinco círculos</h3><p>O selo é feito de círculos concêntricos. A borda de tampinha lembra a garrafa e é desenhada só com geometria, por isso funciona em qualquer tamanho.</p><p>O tatu fica todo dentro do miolo verde. O copo não atravessa o anel.</p><p class="nota">Uso: carimbo, bolacha, adesivo, placa redonda da fachada e redes.</p></div></div>'''))
# area de protecao
P.append(page(4,'Área de proteção e tamanho mínimo',f'''<div class="split"><svg viewBox="-200 -110 1400 1320" class="big"><rect x="-200" y="-110" width="1400" height="1320" fill="#fff"/>
<rect x="-110" y="-20" width="1220" height="1140" fill="{G}" opacity=".08" stroke="{G}" stroke-dasharray="10 8" stroke-width="3"/><image href="img/A_principal.png" width="1000" height="1100"/>
<rect x="-110" y="500" width="110" height="105" fill="{G}" opacity=".35"/>{lab(-55,490,'X','middle',G,40)}
<rect x="1000" y="500" width="110" height="105" fill="{G}" opacity=".35"/>{lab(1055,490,'X','middle',G,40)}</svg>
<div class="txt"><h3>Respiro = X</h3><p><b>X</b> é a altura das maiúsculas de "MORMAÇO". Nenhum texto, foto ou borda entra nesse espaço em volta da logo.</p>
<h3>Tamanho mínimo</h3><table><tr><td>Logo principal</td><td>3 cm · 120 px</td></tr><tr><td>Selo</td><td>2,5 cm · 100 px</td></tr><tr><td>Horizontal</td><td>4 cm de largura · 160 px</td></tr><tr><td>Ícone "Ç"</td><td>16 px</td></tr></table>
<p class="nota">Abaixo disso o traço do tatu fecha. Use o selo ou o ícone.</p></div></div>'''))
# cores
cores=[('Tomate',TO,'placa, anel, destaques'),('Bandeira',VE,'círculo, faixa, fundo'),('Manga',MA,'chope, estrelas, apoio'),('Creme',CR,'fundo, letra clara'),('Tinta',TI,'contorno e texto')]
mas=[('Pele','#E6B67F'),('Casco','#B4532E'),('Chapéu','#EED9A4'),('Rosado','#E39482')]
cc=''.join(f'<div class="cor"><div class="sw" style="background:{h};{"border:2px solid #0002" if h==CR else ""}"></div><b>{n}</b><span>{h}</span><span>RGB {rgb(h)}</span><span>CMYK {cmyk(h)}</span><em>{u}</em></div>' for n,h,u in cores)
mm=''.join(f'<div class="cm"><div style="background:{h}"></div><b>{n}</b><span>{h}</span></div>' for n,h in mas)
P.append(page(5,'Cores',f'''<div class="cores">{cc}</div><h3 style="margin-top:40px">Cores do mascote <small>(só no tatu)</small></h3><div class="cms">{mm}</div>
<p class="nota">Proporção de uso: creme e verde predominam, tomate marca, manga só pontua. CMYK aproximado: confirmar com prova de cor da gráfica.</p>'''))
# versoes
P.append(page(6,'Versões da marca',f'''<div class="vers"><figure><img src="img/A_principal.png"><figcaption>Principal</figcaption></figure><figure><img src="img/B_selo.png"><figcaption>Selo</figcaption></figure><figure><img src="img/D_umacor.png"><figcaption>1 cor</figcaption></figure></div>
<div class="vers2"><figure><img src="img/C_horizontal.png"><figcaption>Horizontal</figcaption></figure><figure><img src="img/E_icones.png"><figcaption>Ícone e favicon</figcaption></figure></div>'''))
VV=[('#E3311D','Tomate vivo'),('#00924A','Bandeira viva'),('#FFB703','Manga viva'),('#FFF5E1','Creme'),(TI,'Tinta')]
vv=''.join(f'<div class="cm"><div style="background:{h}"></div><b>{n}</b><span>{h}</span></div>' for h,n in VV)
P.append(f'''<section class="capa var"><div><p class="k">VARIAÇÃO</p><h1>LOGO V1</h1><p class="b">CORES MAIS VIVAS</p><p class="t">A mesma logo e o mesmo selo, com a mesma construção e o mesmo desenho. Mudam só as cores: mais saturadas e mais fortes, e uma versão alternativa com o círculo em amarelo.</p></div><img src="img/A_viva.png"></section>''')
P.append(page(7,'Variação logo V1 · logo principal',f'''<div class="vers v3"><figure><img src="img/A_viva.png"><figcaption><b>Viva</b>Verde, vermelho e amarelo mais fortes</figcaption></figure><figure><img src="img/A_amarela.png"><figcaption><b>Círculo amarelo</b>Amarelo atrás, faixa verde amarrando</figcaption></figure><figure><img src="img/A_amarela_fundo_verde.png"><figcaption><b>Amarelo sobre verde</b>Para fundo de parede, camiseta e redes</figcaption></figure></div>'''))
P.append(page(8,'Variação logo V1 · selo',f'''<div class="vers v3"><figure><img src="img/B_viva.png"><figcaption><b>Viva</b>Anel vermelho, miolo verde</figcaption></figure><figure><img src="img/B_amarela.png"><figcaption><b>Miolo amarelo</b>Anel verde, estrelas amarelas</figcaption></figure><figure><img src="img/B_amarela_anel_vermelho.png"><figcaption><b>Amarelo e vermelho</b>Sobre fundo verde</figcaption></figure></div>
<h3 style="margin-top:18px">Paleta viva</h3><div class="cms">{vv}</div>'''))
P.append(page(9,'Variação logo V1 · com camisa',f'''<div class="split"><img src="img/A_camisa.jpg" style="height:100%;width:auto;border:3px solid {TI}">
<div class="txt"><h3>O tatu de camisa florida</h3><p>A mesma estrutura da logo principal: círculo verde atrás, placa vermelha com "MORMAÇO" e faixa verde com "BAR E PETISCARIA".</p><p>A diferença está no tatu, que ganha a camisa florida vermelha com flores amarelas, como na referência do cliente. Ela traz o clima de praia e calor para a marca e já usa as cores da paleta.</p><p class="nota">Antes de virar arquivo final, essa versão precisa ser vetorizada e ter as cores ajustadas para bater com a paleta.</p></div></div>'''))
# ===== Variação do Briefing =====
AMb,TOb,TUb,CRb='#F6B41E','#E0402A','#13A39A','#FFF4E0'
P.append(f'''<section class="capa brf"><div><p class="k">VARIAÇÃO DO BRIEFING</p><h1>MORMAÇO</h1><p class="b">AMARELO · VERMELHO · TURQUESA</p><p class="t">Versão feita a partir do briefing: o amarelo domina e vira a cor do Mormaço, o verde passa a turquesa, a marca funciona também sem o tatu e ganha coqueiro, folhagem, sol e copo como elementos de apoio. O desenho do tatu é o mesmo.</p></div><img src="img/A_briefing.png"></section>''')
bar=''.join(f'<div style="flex:{p};background:{c};color:{t}"><b>{p}%</b><span>{n}</span><em>{h}</em><i>{u}</i></div>' for p,c,t,n,h,u in [(55,AMb,TI,'Amarelo manga','#F6B41E','Cor dominante: fundo, fachada e elementos principais'),(25,TOb,CRb,'Vermelho tomate','#E0402A','Placa, destaques e materiais gráficos'),(20,TUb,CRb,'Verde turquesa','#13A39A','Detalhes, faixas e elementos decorativos')])
P.append(page(10,'Variação do Briefing · paleta 55/25/20',f'''<div class="bar">{bar}</div>
<div class="cms" style="margin-top:26px"><div class="cm"><div style="background:#E79A0C"></div><b>Amarelo sombra</b><span>#E79A0C · raios de sol</span></div><div class="cm"><div style="background:{CRb}"></div><b>Creme</b><span>{CRb} · texto claro</span></div><div class="cm"><div style="background:{TI}"></div><b>Tinta</b><span>{TI} · contorno</span></div></div>
<p class="nota">O amarelo ocupa a maior área para ser associado ao Mormaço logo de cara. Vermelho e turquesa nunca disputam o mesmo espaço: o vermelho segura o nome e o turquesa fica nos detalhes. Os códigos seguem a direção do briefing e ainda precisam de prova de cor.</p>'''))
P.append(page(11,'Variação do Briefing · logo e selo',f'''<div class="vers v3"><figure><img src="img/A_briefing.png"><figcaption><b>Logo principal</b>Fundo amarelo com raios de sol, círculo turquesa atrás do tatu, placa vermelha</figcaption></figure><figure><img src="img/B_selo_briefing.png"><figcaption><b>Selo</b>Miolo amarelo com sol, anel vermelho, filete e detalhes em turquesa</figcaption></figure></div>'''))
P.append(page(12,'Variação do Briefing · a marca sem o mascote',f'''<div class="semm"><figure><img src="img/C_sem_mascote.png"><figcaption><b>Placa com sol</b>Para fachada, carimbo, guardanapo e onde o tatu não cabe</figcaption></figure>
<div class="semr"><figure><img src="img/D_tipografica.png"><figcaption><b>Tipográfica</b>Para fachada estreita, letreiro e etiqueta</figcaption></figure><figure><img src="img/D_tipografica_vermelha.png"><figcaption><b>Tipográfica sobre vermelho</b>Para materiais com fundo vermelho</figcaption></figure></div></div>
<p class="nota">O nome, as cores e o sol já identificam o Mormaço. O tatu entra como personagem, não como peça obrigatória.</p>'''))
P.append(page(13,'Variação do Briefing · elementos de apoio',f'''<div class="elm"><figure><img src="img/E_elementos.png"><figcaption><b>Coqueiro, folhagem, sol e copo</b>Mesmo traço de xilogravura do tatu, em 4 combinações</figcaption></figure><figure><img src="img/F_padrao_tropical.png"><figcaption><b>Padrão tropical</b>Para parede, cardápio, embalagem, copo e uniforme</figcaption></figure></div>
<p class="nota">Elementos gerados com IA a partir do traço do tatu e coloridos na paleta. Antes da entrega final, passam por vetorização.</p>'''))
P.append(page(14,'Variação do Briefing · placa com pôr do sol',f'''<div class="semm"><figure><img src="img/C_por_do_sol.png"><figcaption><b>Placa com pôr do sol e o tatu em sombra</b>O tatu aparece pequeno, escuro, contra o sol vermelho do fim de tarde, saindo de trás do nome. O mesmo desenho, só que em contraluz.</figcaption></figure></div>
<p class="nota">A sombra mantém as aberturas do focinho, dos óculos e do copo para o tatu ser reconhecido mesmo em tamanho pequeno.</p>'''))
css=f'''@page{{size:1600px 1000px;margin:0}}*{{box-sizing:border-box}}body{{margin:0;background:#ddd;font-family:Oswald;color:{TI}}}
section+section{{break-before:page}}section{{width:1600px;height:1000px;background:{CR};padding:60px 80px;position:relative;overflow:hidden;display:flex;flex-direction:column}}
header{{display:flex;align-items:baseline;gap:20px;border-bottom:3px solid {TI};padding-bottom:14px;margin-bottom:24px}}header .n{{font-family:'Alfa Slab One';color:{TO};font-size:34px}}header h2{{font-family:'Alfa Slab One';font-size:40px;margin:0;font-weight:400}}header .m{{margin-left:auto;letter-spacing:4px;font-size:15px;color:#6b5f52}}
.c{{flex:1;min-height:0}}h3{{font-family:'Alfa Slab One';font-weight:400;color:{TO};font-size:26px;margin:0 0 8px}}p,li,td{{font-size:21px;line-height:1.4;font-weight:500}}.nota{{color:#6b5f52;font-size:17px;margin-top:14px}}
.capa{{background:{VE};flex-direction:row;align-items:center;gap:40px}}.capa .k{{color:{MA};letter-spacing:6px;font-size:20px}}.capa h1{{font-family:'Alfa Slab One';font-weight:400;color:{CR};font-size:104px;margin:0;line-height:1}}.capa .b{{color:{CR};letter-spacing:16px;font-size:32px;margin:6px 0 40px}}.capa .t{{color:{CR};font-size:24px;max-width:640px}}.capa>div{{flex:1}}.capa img{{height:720px;width:auto;flex:0 0 auto;object-fit:contain;border:8px solid {TI};border-radius:8px}}
.proc{{display:flex;align-items:center;gap:14px;height:100%}}.proc figure{{flex:1;margin:0}}.proc img{{width:100%;aspect-ratio:1;object-fit:contain;background:#fff;border:3px solid {TI}}}.proc i{{font-size:50px;color:{TO};font-style:normal}}figcaption{{font-size:18px;margin-top:10px;line-height:1.35}}figcaption b{{display:block;font-family:'Alfa Slab One';font-weight:400;color:{TO};font-size:22px}}
.split{{display:flex;gap:40px;height:100%}}.big{{height:100%;flex:0 0 auto;max-width:62%}}.txt{{flex:1}}ul{{padding-left:20px;margin:0 0 14px}}table{{border-collapse:collapse;margin-bottom:10px}}td{{border-bottom:1px solid #0002;padding:8px 30px 8px 0}}
.cores{{display:flex;gap:18px}}.cor{{flex:1;display:flex;flex-direction:column;font-size:17px}}.cor .sw{{height:260px;border-radius:6px;margin-bottom:12px}}.cor b{{font-family:'Alfa Slab One';font-weight:400;font-size:26px}}.cor em{{color:#6b5f52;font-style:normal;margin-top:4px}}
.cms{{display:flex;gap:18px}}.cm{{display:flex;align-items:center;gap:10px;font-size:18px}}.cm div{{width:60px;height:60px;border-radius:50%;border:2px solid {TI}}}.cm span{{color:#6b5f52}}
.tipo{{display:flex;flex-direction:column;gap:22px}}.tipo p{{margin:0}}.lbl{{letter-spacing:5px;color:#6b5f52;font-size:16px!important}}.d{{color:#6b5f52;font-size:18px!important}}
.vers{{display:flex;gap:30px;height:52%}}.vers figure,.vers2 figure{{margin:0;flex:1;text-align:center;display:flex;flex-direction:column;min-height:0}}.vers img,.vers2 img{{flex:1;min-height:0;object-fit:contain;width:100%}}.vers2{{display:flex;gap:30px;height:38%;margin-top:20px}}
.errs{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px 40px}}.err{{margin:0}}.err .box{{height:330px;background:#fff;border:3px solid {TI};display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative}}.err .box::after{{content:'';position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - 3px),{TO} 50%,transparent calc(50% + 3px))}}.err img{{height:290px}}.err figcaption{{color:{TO};font-size:22px;font-weight:600}}
.m3{{display:flex;gap:18px;height:50%}}.m3 figure,.m3b figure,.ap figure,.pc figure{{margin:0;display:flex;flex-direction:column;min-height:0}}.m3 figure{{flex:1}}.m3 img,.m3b img,.ap img,.pc img{{flex:1;min-height:0;width:100%;object-fit:cover;border:3px solid {TI}}}.m3b{{display:flex;gap:18px;height:36%;margin-top:14px}}.m3b figure:first-child{{flex:1.6}}.m3b figure{{flex:1}}
.ap{{display:flex;gap:18px;height:92%}}.ap .tall{{flex:0 0 27%}}.apr{{flex:1;display:flex;flex-direction:column;gap:14px}}.apr figure{{flex:1}}.apr img{{object-fit:contain;background:#e9e2d4}}
.pc{{display:flex;flex-direction:column;gap:18px;height:100%}}.pc figure:first-child{{flex:0 0 33%}}.pc figure{{flex:1}}.pc img{{object-fit:contain;background:#e9e2d4}}
.sub{{margin:0 0 10px}}.v3{{height:86%}}.v3 figcaption{{text-align:left}}.var{{background:#E3311D}}.brf{{background:#F6B41E}}.brf h1,.brf .b,.brf .t{{color:#1E1914!important}}.brf .k{{color:#E0402A!important}}.brf .b{{letter-spacing:6px!important;font-size:26px!important}}.brf img{{border-color:#1E1914}}.bar{{display:flex;height:420px;border:3px solid #1E1914}}.bar div{{display:flex;flex-direction:column;justify-content:flex-end;padding:22px}}.bar b{{font-family:'Alfa Slab One';font-weight:400;font-size:64px;line-height:1}}.bar span{{font-size:26px;font-weight:600}}.bar em{{font-style:normal;font-size:18px}}.bar i{{font-style:normal;font-size:17px;margin-top:6px;opacity:.9}}.semm{{display:flex;gap:30px;height:84%}}.semm figure,.semr figure,.elm figure{{margin:0;display:flex;flex-direction:column;min-height:0}}.semm>figure{{flex:1}}.semm img,.semr img,.elm img{{flex:1;min-height:0;width:100%;object-fit:contain}}.semr{{flex:1.3;display:flex;flex-direction:column;gap:16px}}.semr figure{{flex:1}}.elm{{display:flex;gap:24px;height:84%}}.elm figure:first-child{{flex:1}}.elm figure:last-child{{flex:1.7}}.var .k{{color:#FFB703}}'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&family=Caveat:wght@700&display=block" rel="stylesheet"><style>{css}</style></head><body>{"".join(P)}</body></html>'''
open('estrutura.html','w',encoding='utf-8').write(html)
