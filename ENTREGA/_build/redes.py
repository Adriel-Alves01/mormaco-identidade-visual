"""Modelos de Instagram (posts 1080x1350, stories 1080x1920, destaques, perfil).
Cada peça vira um HTML de uma página -> PNG (prévia) e PDF (para subir no Canva).
python redes.py [posts|stories|destaques|perfil|tudo] [nome_da_peca]"""
import os, sys, pymupdf
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from marca import C, FONTES, R
from render import render

B = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(B, 'assets'); T = os.path.join(B, '_tpl')
os.makedirs(T, exist_ok=True)
U = lambda p: Path(p).as_uri()
CR, TO, MA, VE, TI = C['creme'], C['tomate'], C['manga'], C['bandeira'], C['tinta']
OSW = os.path.join(R, '07 FONTES E ESPECIFICAÇÕES', 'Fontes', 'Oswald')
ARROBA, ZAP, END = '@mormacobar', '(00) 00000-0000', 'Rua Exemplo, 123 · Bairro · Cidade'

# ------------------------------------------------------------------ peças
def foto(w, h, cor='#E2D8C8', txt='COLOQUE A FOTO AQUI', cyf=.5, sf=.16):
    """Imagem real (PNG) para o cliente trocar no Canva."""
    p = os.path.join(A, f'foto_{w}x{h}_{cor[1:]}' + ('' if cyf == .5 else f'_{int(cyf*100)}') + '.png')
    if not os.path.exists(p):
        im = Image.new('RGB', (w, h), cor); d = ImageDraw.Draw(im); ink = (30, 25, 20)
        m = 28; d.rectangle([m, m, w - m, h - m], outline=(150, 140, 125), width=3)
        s = min(w, h) * sf; cx, cy = w / 2, h * cyf - s * 0.35
        d.rounded_rectangle([cx - s, cy - s * .62, cx + s, cy + s * .62], radius=s * .16, outline=ink, width=max(3, int(s * .06)))
        d.rectangle([cx - s * .36, cy - s * .84, cx + s * .12, cy - s * .62], fill=ink)
        d.ellipse([cx - s * .36, cy - s * .36, cx + s * .36, cy + s * .36], outline=ink, width=max(3, int(s * .06)))
        f = ImageFont.truetype(os.path.join(OSW, 'Oswald-Medium.ttf'), max(22, int(min(w, h) * .05)))
        tw = d.textlength(txt, font=f) + len(txt) * 4; x = cx - tw / 2
        for ch in txt: d.text((x, cy + s * .95), ch, font=f, fill=ink); x += d.textlength(ch, font=f) + 4
        im.save(p)
    return f'<img class="foto" src="{U(p)}" style="width:{w}px;height:{h}px">'

def img(nome, style=''): return f'<img src="{U(os.path.join(A, nome))}" style="{style}">'
SELO = lambda s='': img('logo_B_selo.png', f'width:150px;{s}')
LOGO = lambda s='': img('logo_A_por_do_sol.png', s)
HOR = lambda s='': img('logo_C_horizontal.png', s)
def faixas(cor=MA, w=260, gap=12):
    return f'<div class="fx" style="width:{w}px">' + ''.join(f'<i style="height:{h}px;background:{cor};margin-top:{gap if k else 0}px"></i>' for k, h in enumerate((6, 10, 15))) + '</div>'
def sol(cx, cy, r, base=TO, faixa=MA, contorno=TI):
    """Meio sol com faixas, recortado na base. cx/cy = centro do disco."""
    return f'''<svg style="position:absolute;left:{cx - r}px;top:{cy - r}px" width="{2 * r}" height="{r}" viewBox="0 0 {2 * r} {r}">
<defs><clipPath id="c{r}"><circle cx="{r}" cy="{r}" r="{r - 4}"/></clipPath></defs>
<circle cx="{r}" cy="{r}" r="{r - 4}" fill="{base}"/><g clip-path="url(#c{r})">''' + ''.join(
        f'<rect x="0" y="{r * y}" width="{2 * r}" height="{r * h}" fill="{faixa}"/>' for y, h in ((.62, .025), (.73, .038), (.85, .055))) + f'''</g>
<circle cx="{r}" cy="{r}" r="{r - 4}" fill="none" stroke="{contorno}" stroke-width="6"/></svg>'''
def rodape(cor=TI, linha=None):
    return f'<div class="rod" style="color:{cor};border-top:2px solid {linha or cor}"><span>{ARROBA}</span><span>{ZAP}</span></div>'

CSS = f'''{FONTES}
*{{box-sizing:border-box;margin:0;padding:0}} body{{width:var(--w);height:var(--h);overflow:hidden}}
.pg{{position:relative;width:var(--w);height:var(--h);overflow:hidden;font-family:Oswald;color:{TI}}}
.ab{{position:absolute}} .foto{{display:block;object-fit:cover}}
.k{{font-family:Oswald;font-weight:500;letter-spacing:.32em;text-transform:uppercase;font-size:26px}}
.h{{font-family:'Alfa Slab One';font-weight:400;line-height:.95;text-transform:uppercase}}
.t{{font-family:Oswald;font-weight:400;font-size:34px;line-height:1.3}}
.fx i{{display:block;width:100%}}
.rod{{position:absolute;left:80px;right:80px;bottom:64px;padding-top:22px;display:flex;justify-content:space-between;font-size:26px;font-weight:500;letter-spacing:.12em}}
.tag{{display:inline-block;padding:12px 26px;font-weight:600;letter-spacing:.24em;font-size:24px;text-transform:uppercase}}
.preco{{font-family:'Alfa Slab One';line-height:1}} .preco small{{font-size:.38em;vertical-align:.95em;margin-right:8px}}
'''
def doc(corpo, w, h, bg):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}:root{{--w:{w}px;--h:{h}px}}@page{{size:{w}px {h}px;margin:0}}</style></head>
<body data-w="{w}" data-h="{h}"><div class="pg" style="background:{bg}">{corpo}</div></body></html>'''

# ------------------------------------------------------------------ POSTS 1080x1350
POSTS = {}
def post(f): POSTS[f.__name__] = f; return f

@post
def p01_promocao():
    return TO, f'''
<div class="ab k" style="left:80px;top:90px;color:{CR}">Promoção da semana</div>
<div class="ab" style="left:80px;top:140px;width:920px;height:4px;background:{CR};opacity:.35"></div>
<div class="ab" style="left:80px;top:190px">{foto(920, 560)}</div>
<div class="ab h" style="left:80px;top:800px;color:{CR};font-size:96px;width:920px">Balde com<br>5 long necks</div>
<div class="ab preco" style="left:80px;top:1010px;color:{MA};font-size:120px"><small>R$</small>49,90</div>
<div class="ab t" style="right:80px;top:1040px;color:{CR};font-size:26px;text-align:right;width:340px;opacity:.85">Válido de segunda a quinta.<br>Enquanto durar o estoque.</div>
{rodape(CR, 'rgba(246,239,227,.35)')}'''

@post
def p02_happy_hour():
    return TI, f'''
{sol(540, 560, 400, TO, MA, CR)}
<div class="ab" style="left:0;top:556px;width:1080px;height:3px;background:{CR}"></div>
<div class="ab k" style="left:0;width:1080px;top:110px;text-align:center;color:{MA}">Todo dia útil</div>
<div class="ab h" style="left:0;width:1080px;top:640px;text-align:center;color:{CR};font-size:150px">Happy<br>Hour</div>
<div class="ab" style="left:240px;top:960px;width:600px;display:flex;justify-content:space-between;align-items:center;color:{CR}">
  <span class="preco" style="font-size:88px">17H</span><span class="k" style="font-size:24px;color:{MA}">até</span><span class="preco" style="font-size:88px">20H</span></div>
<div class="ab t" style="left:0;width:1080px;top:1095px;text-align:center;color:{MA};font-size:40px;font-weight:500">Chope em dobro e porção com 20% off</div>
{rodape(CR, 'rgba(246,239,227,.3)')}'''

@post
def p03_petisco_do_dia():
    return CR, f'''
<div class="ab" style="left:0;top:0">{foto(1080, 760)}</div>
<div class="ab tag" style="left:80px;top:700px;background:{TO};color:{CR}">Petisco do dia</div>
<div class="ab h" style="left:80px;top:820px;font-size:92px;width:920px">Isca de tilápia</div>
<div class="ab t" style="left:80px;top:925px;width:600px;font-size:32px;opacity:.8">Empanada na hora, com molho tártaro da casa e limão.</div>
<div class="ab preco" style="right:80px;top:935px;color:{TO};font-size:100px;text-align:right"><small>R$</small>39,90</div>
{rodape()}'''

@post
def p04_horario():
    dias = [('Segunda', 'Fechado'), ('Terça a quinta', '17h às 00h'), ('Sexta', '17h às 02h'), ('Sábado', '12h às 02h'), ('Domingo', '12h às 22h')]
    linhas = ''.join(f'''<div style="display:flex;align-items:baseline;gap:18px;margin-bottom:34px"><span style="font-size:46px;font-weight:600;text-transform:uppercase;letter-spacing:.04em">{d}</span>
<span style="flex:1;border-bottom:3px dotted rgba(246,239,227,.45);transform:translateY(-10px)"></span><span style="font-size:46px;font-weight:400">{h}</span></div>''' for d, h in dias)
    return VE, f'''
<div class="ab k" style="left:80px;top:100px;color:{MA}">Funcionamento</div>
<div class="ab h" style="left:80px;top:150px;color:{CR};font-size:130px">Horários</div>
<div class="ab" style="left:80px;top:300px">{faixas(MA, 300)}</div>
<div class="ab" style="left:80px;top:420px;width:920px;color:{CR}">{linhas}</div>
<div class="ab" style="right:80px;top:960px">{SELO('width:180px')}</div>
{rodape(CR, 'rgba(246,239,227,.35)')}'''

@post
def p05_endereco():
    return CR, f'''
<div class="ab" style="left:0;top:0">{foto(1080, 640, txt='COLOQUE A FOTO DA FACHADA')}</div>
<div class="ab" style="left:0;top:640px;width:1080px;height:14px;background:{TO}"></div>
<div class="ab k" style="left:80px;top:720px;color:{TO}">Onde estamos</div>
<div class="ab h" style="left:80px;top:770px;font-size:84px;width:920px">Rua Exemplo, 123</div>
<div class="ab t" style="left:80px;top:870px;font-size:38px">Bairro · Cidade</div>
<div class="ab t" style="left:80px;top:960px;width:600px;font-size:30px;opacity:.8">Na esquina com a Rua Tal, em frente à praça. Tem vaga na rua.</div>
<div class="ab tag" style="left:80px;top:1080px;background:{TI};color:{CR}">Abra no mapa pelo link da bio</div>
{rodape()}'''

@post
def p06_delivery():
    return MA, f'''
<div class="ab k" style="left:80px;top:100px">Também na sua casa</div>
<div class="ab h" style="left:80px;top:150px;font-size:128px;color:{TI}">Tem<br>delivery</div>
<div class="ab" style="left:690px;top:860px">{img('tatu.png', 'width:330px')}</div>
<div class="ab" style="left:80px;top:610px;width:920px;height:4px;background:{TI}"></div>
<div class="ab k" style="left:80px;top:660px;font-size:24px">Peça pelo WhatsApp</div>
<div class="ab preco" style="left:80px;top:705px;font-size:96px;color:{TI}">(00) 00000-0000</div>
<div class="ab k" style="left:80px;top:860px;font-size:24px">ou pelos apps</div>
<div class="ab" style="left:80px;top:905px;display:flex;gap:18px"><span class="tag" style="background:{TI};color:{CR}">iFood</span><span class="tag" style="background:{TI};color:{CR}">Aiqfome</span></div>
<div class="ab t" style="left:80px;top:1010px;font-size:30px;width:560px">Entregamos de terça a domingo, das 18h às 23h.</div>
{rodape()}'''

@post
def p07_inauguracao():
    return TI, f'''
<div class="ab" style="left:0;top:0;width:1080px;height:1350px;background:url('{U(os.path.join(A, 'mormaco-estampa-tinta-modulo.png'))}');background-size:540px;opacity:.16"></div>
<div class="ab" style="left:290px;top:90px">{LOGO('width:500px')}</div>
<div class="ab k" style="left:0;width:1080px;top:640px;text-align:center;color:{MA}">Vem aí</div>
<div class="ab h" style="left:0;width:1080px;top:690px;text-align:center;color:{CR};font-size:120px">Inauguração</div>
<div class="ab" style="left:0;width:1080px;top:850px;display:flex;justify-content:center;gap:40px;align-items:center;color:{CR}">
  <span class="preco" style="font-size:150px;color:{MA}">00.00</span><span style="width:4px;height:150px;background:{TO}"></span>
  <span style="font-size:44px;line-height:1.2;font-weight:500;text-transform:uppercase;letter-spacing:.08em">Sábado<br>a partir das 18h</span></div>
{rodape(CR, 'rgba(246,239,227,.3)')}'''

@post
def p08_aniversariante():
    return CR, f'''
<div class="ab k" style="left:0;width:1080px;top:96px;text-align:center;color:{TO}">Aniversariante do mês</div>
<div class="ab" style="left:270px;top:170px;width:540px;height:540px;border-radius:50%;overflow:hidden;border:10px solid {TI};box-shadow:0 0 0 14px {MA}">{foto(540, 540)}</div>
<div class="ab h" style="left:0;width:1080px;top:780px;text-align:center;font-size:110px">Nome Aqui</div>
<div class="ab" style="left:410px;top:910px">{faixas(TO, 260)}</div>
<div class="ab t" style="left:140px;width:800px;top:990px;text-align:center;font-size:36px">Parabéns! Passa aqui no seu mês que o primeiro chope é por nossa conta.</div>
{rodape()}'''

@post
def p09_vagas():
    vagas = ''.join(f'<div style="display:flex;align-items:center;gap:22px;margin-bottom:26px"><i style="width:18px;height:18px;background:{MA};transform:rotate(45deg)"></i><span style="font-size:48px;font-weight:600;text-transform:uppercase;letter-spacing:.04em">{v}</span></div>' for v in ['Garçom / Garçonete', 'Cozinheiro(a)', 'Auxiliar de cozinha', 'Caixa'])
    return TO, f'''
<div class="ab k" style="left:80px;top:100px;color:{CR}">Vem trabalhar com a gente</div>
<div class="ab h" style="left:80px;top:150px;color:{CR};font-size:104px">Estamos<br>contratando</div>
<div class="ab" style="left:80px;top:440px;width:920px;height:4px;background:{CR};opacity:.35"></div>
<div class="ab" style="left:80px;top:500px;color:{CR}">{vagas}</div>
<div class="ab" style="left:80px;top:930px;width:920px;padding:34px 40px;background:{CR};color:{TI}">
  <div class="k" style="font-size:22px">Mande seu currículo</div><div class="preco" style="font-size:58px;margin-top:10px">(00) 00000-0000</div></div>
{rodape(CR, 'rgba(246,239,227,.35)')}'''

@post
def p10_aviso():
    return CR, f'''
<div class="ab" style="left:80px;top:90px">{HOR('width:430px')}</div>
<div class="ab" style="left:80px;top:330px;width:920px;height:4px;background:{TI}"></div>
<div class="ab k" style="left:80px;top:390px;color:{TO}">Aviso</div>
<div class="ab h" style="left:80px;top:450px;font-size:112px;width:920px">Feriado com a casa aberta</div>
<div class="ab t" style="left:80px;top:840px;width:860px;font-size:40px">Nesta quinta, abrimos das 12h às 22h. Reserve sua mesa pelo WhatsApp.</div>
<div class="ab" style="left:80px;top:1060px">{faixas(MA, 360)}</div>
{rodape()}'''


# ------------------------------------------------------------------ STORIES 1080x1920 (texto fora dos 250px de cima e 340px de baixo)
STORIES = {}
def story(f): STORIES[f.__name__] = f; return f
def rod_s(cor=TI): return f'<div class="ab k" style="left:0;width:1080px;top:1520px;text-align:center;color:{cor};font-size:26px">{ARROBA}</div>'

@story
def s01_promocao():
    return TO, f"""
<div class="ab k" style="left:90px;top:270px;color:{CR}">Promoção da semana</div>
<div class="ab" style="left:90px;top:330px">{foto(900, 640)}</div>
<div class="ab h" style="left:90px;top:1030px;color:{CR};font-size:104px;width:900px">Balde com<br>5 long necks</div>
<div class="ab preco" style="left:90px;top:1270px;color:{MA};font-size:140px"><small>R$</small>49,90</div>
<div class="ab t" style="left:90px;top:1440px;color:{CR};font-size:28px;opacity:.85">Válido de segunda a quinta.</div>"""

@story
def s02_happy_hour():
    return TI, f"""
{sol(540, 760, 420, TO, MA, CR)}
<div class="ab" style="left:0;top:756px;width:1080px;height:3px;background:{CR}"></div>
<div class="ab k" style="left:0;width:1080px;top:280px;text-align:center;color:{MA}">Todo dia útil</div>
<div class="ab h" style="left:0;width:1080px;top:850px;text-align:center;color:{CR};font-size:170px">Happy<br>Hour</div>
<div class="ab preco" style="left:0;width:1080px;top:1200px;text-align:center;color:{CR};font-size:110px">17H · 20H</div>
<div class="ab t" style="left:0;width:1080px;top:1350px;text-align:center;color:{MA};font-size:42px;font-weight:500">Chope em dobro</div>
{rod_s(CR)}"""

@story
def s03_petisco_do_dia():
    return CR, f"""
<div class="ab" style="left:0;top:0">{foto(1080, 1100)}</div>
<div class="ab tag" style="left:90px;top:1060px;background:{TO};color:{CR}">Petisco do dia</div>
<div class="ab h" style="left:90px;top:1170px;font-size:84px;width:900px">Isca de tilápia</div>
<div class="ab t" style="left:90px;top:1290px;width:520px;font-size:32px;opacity:.8">Com molho tártaro da casa e limão.</div>
<div class="ab preco" style="right:90px;top:1290px;color:{TO};font-size:110px"><small>R$</small>39,90</div>
{rod_s()}"""

@story
def s04_horario():
    dias = [('Segunda', 'Fechado'), ('Terça a quinta', '17h às 00h'), ('Sexta', '17h às 02h'), ('Sábado', '12h às 02h'), ('Domingo', '12h às 22h')]
    linhas = ''.join(f"""<div style="display:flex;align-items:baseline;gap:18px;margin-bottom:46px"><span style="font-size:50px;font-weight:600;text-transform:uppercase">{d}</span>
<span style="flex:1;border-bottom:3px dotted rgba(246,239,227,.45);transform:translateY(-10px)"></span><span style="font-size:50px">{h}</span></div>""" for d, h in dias)
    return VE, f"""
<div class="ab" style="left:440px;top:270px">{SELO('width:200px')}</div>
<div class="ab h" style="left:0;width:1080px;top:520px;text-align:center;color:{CR};font-size:140px">Horários</div>
<div class="ab" style="left:390px;top:690px">{faixas(MA, 300)}</div>
<div class="ab" style="left:90px;top:820px;width:900px;color:{CR}">{linhas}</div>
{rod_s(CR)}"""

@story
def s05_endereco():
    return CR, f"""
<div class="ab" style="left:0;top:0">{foto(1080, 900, txt='COLOQUE A FOTO DA FACHADA')}</div>
<div class="ab" style="left:0;top:900px;width:1080px;height:16px;background:{TO}"></div>
<div class="ab k" style="left:90px;top:990px;color:{TO}">Onde estamos</div>
<div class="ab h" style="left:90px;top:1045px;font-size:80px;width:900px">Rua Exemplo, 123</div>
<div class="ab t" style="left:90px;top:1160px;font-size:42px">Bairro · Cidade</div>
<div class="ab tag" style="left:90px;top:1280px;background:{TI};color:{CR}">Toque no link para abrir no mapa</div>
{rod_s()}"""

@story
def s06_delivery():
    return MA, f"""
<div class="ab k" style="left:90px;top:280px">Também na sua casa</div>
<div class="ab h" style="left:90px;top:330px;font-size:150px">Tem<br>delivery</div>
<div class="ab" style="left:330px;top:640px">{img('tatu.png', 'width:420px')}</div>
<div class="ab" style="left:90px;top:1100px;width:900px;height:4px;background:{TI}"></div>
<div class="ab k" style="left:90px;top:1150px;font-size:24px">Peça pelo WhatsApp</div>
<div class="ab preco" style="left:90px;top:1195px;font-size:100px">(00) 00000-0000</div>
<div class="ab" style="left:90px;top:1350px;display:flex;gap:18px"><span class="tag" style="background:{TI};color:{CR}">iFood</span><span class="tag" style="background:{TI};color:{CR}">Aiqfome</span></div>"""

@story
def s07_inauguracao():
    return TI, f"""
<div class="ab" style="left:0;top:0;width:1080px;height:1920px;background:url('{U(os.path.join(A, 'mormaco-estampa-tinta-modulo.png'))}');background-size:540px;opacity:.16"></div>
<div class="ab" style="left:240px;top:280px">{LOGO('width:600px')}</div>
<div class="ab k" style="left:0;width:1080px;top:960px;text-align:center;color:{MA}">Vem aí</div>
<div class="ab h" style="left:0;width:1080px;top:1010px;text-align:center;color:{CR};font-size:124px">Inauguração</div>
<div class="ab preco" style="left:0;width:1080px;top:1180px;text-align:center;color:{MA};font-size:180px">00.00</div>
<div class="ab k" style="left:0;width:1080px;top:1400px;text-align:center;color:{CR};font-size:30px">Sábado · a partir das 18h</div>"""

@story
def s08_aniversariante():
    return CR, f"""
<div class="ab k" style="left:0;width:1080px;top:290px;text-align:center;color:{TO}">Aniversariante do mês</div>
<div class="ab" style="left:220px;top:380px;width:640px;height:640px;border-radius:50%;overflow:hidden;border:12px solid {TI};box-shadow:0 0 0 16px {MA}">{foto(640, 640)}</div>
<div class="ab h" style="left:0;width:1080px;top:1110px;text-align:center;font-size:120px">Nome Aqui</div>
<div class="ab" style="left:410px;top:1260px">{faixas(TO, 260)}</div>
<div class="ab t" style="left:140px;width:800px;top:1340px;text-align:center;font-size:38px">O primeiro chope do seu mês é por nossa conta.</div>"""

@story
def s09_vagas():
    vagas = ''.join(f'<div style="display:flex;align-items:center;gap:22px;margin-bottom:34px"><i style="width:20px;height:20px;background:{MA};transform:rotate(45deg)"></i><span style="font-size:54px;font-weight:600;text-transform:uppercase">{v}</span></div>' for v in ['Garçom / Garçonete', 'Cozinheiro(a)', 'Auxiliar de cozinha', 'Caixa'])
    return TO, f"""
<div class="ab k" style="left:90px;top:280px;color:{CR}">Vem trabalhar com a gente</div>
<div class="ab h" style="left:90px;top:330px;color:{CR};font-size:96px">Estamos<br>contratando</div>
<div class="ab" style="left:90px;top:610px;width:900px;height:4px;background:{CR};opacity:.35"></div>
<div class="ab" style="left:90px;top:690px;color:{CR}">{vagas}</div>
<div class="ab" style="left:90px;top:1210px;width:900px;padding:38px 44px;background:{CR}">
  <div class="k" style="font-size:22px">Mande seu currículo</div><div class="preco" style="font-size:64px;margin-top:10px">(00) 00000-0000</div></div>"""

@story
def s10_hoje_tem():
    return VE, f"""
<div class="ab" style="left:90px;top:280px">{HOR('width:520px;filter:drop-shadow(0 0 0 #0000)')}</div>
<div class="ab k" style="left:90px;top:560px;color:{MA}">Hoje tem</div>
<div class="ab h" style="left:90px;top:620px;color:{CR};font-size:150px;width:900px">Samba<br>ao vivo</div>
<div class="ab" style="left:90px;top:960px">{foto(900, 400, '#2E8C5A', 'COLOQUE A FOTO DO ARTISTA')}</div>
<div class="ab preco" style="left:90px;top:1400px;color:{MA};font-size:90px">A PARTIR DAS 20H</div>"""

# ------------------------------------------------------------------ DESTAQUES (capa 1080x1920, ícone no círculo central)
DEST = [('cardapio', 'Cardápio', 'copo', TO), ('promocoes', 'Promoções', 'sol', MA), ('horario', 'Horário', 'sol', VE),
        ('endereco', 'Endereço', 'coqueiro', TI), ('delivery', 'Delivery', 'copo', VE), ('eventos', 'Eventos', 'folha', TO)]
def destaques(pasta):
    os.makedirs(pasta, exist_ok=True); pdfs = []
    for slug, nome, el, bg in DEST:
        tom = 'tinta' if bg == MA else 'creme'; tc = TI if bg == MA else CR
        corpo = f"""<div class="ab" style="left:240px;top:660px;width:600px;height:600px;display:flex;align-items:center;justify-content:center">
{img(f'mormaco-{el}-{tom}.svg', 'max-width:500px;max-height:500px')}</div>"""
        html = os.path.join(T, f'dest_{slug}.html'); open(html, 'w', encoding='utf-8').write(doc(corpo, 1080, 1920, bg))
        render(html, 'ambos', escala=1)
        os.replace(html[:-5] + '.png', os.path.join(pasta, f'mormaco-destaque-{slug}.png')); pdfs.append(html[:-5] + '.pdf')
    out = pymupdf.open()
    for p in pdfs: out.insert_pdf(pymupdf.open(p))
    out.save(os.path.join(T, 'canva_destaques.pdf')); print('destaques', len(pdfs))

def perfil(pasta):
    os.makedirs(pasta, exist_ok=True)
    for slug, bg, corpo in [('selo-creme', CR, SELO('position:absolute;left:90px;top:90px;width:900px')),
                            ('selo-verde', VE, SELO('position:absolute;left:90px;top:90px;width:900px'))]:
        html = os.path.join(T, f'perfil_{slug}.html'); open(html, 'w', encoding='utf-8').write(doc(corpo, 1080, 1080, bg))
        render(html, 'png', escala=1); os.replace(html[:-5] + '.png', os.path.join(pasta, f'mormaco-perfil-{slug}.png'))
    print('perfil')


# ------------------------------------------------------------------ LINHA FOTO (séria, realista)
def ft(n): return os.path.join(A, 'fotos', n + '.jpg')
MARCA_TXT = lambda c=CR: f'<div style="color:{c};line-height:1"><div class="h" style="font-size:44px">Mormaço</div><div class="k" style="font-size:14px;letter-spacing:.42em;margin-top:8px">Bar e Petiscaria</div></div>'
def foto_vazia(w, h):
    foto(w, h, '#B9AE9E', cyf=.3, sf=.11); return os.path.join(A, f'foto_{w}x{h}_B9AE9E_30.png')
def foto_peca(w, h, base, n, kicker, titulo, texto='', preco='', extra='', tam=96):
    if n and h / w > 1.6 and os.path.exists(ft(n + '_story')): n = n + '_story'
    src = U(ft(n)) if n else U(foto_vazia(w, h))
    corpo = f"""<img class="foto ab" src="{src}" style="left:0;top:0;width:{w}px;height:{h}px;object-fit:cover">
<div class="ab" style="left:0;top:0;width:{w}px;height:{h}px;background:linear-gradient(180deg,rgba(20,16,12,.55) 0%,rgba(20,16,12,0) 22%,rgba(20,16,12,0) 38%,rgba(20,16,12,.88) 72%,rgba(20,16,12,.96) 100%)"></div>
<div class="ab" style="left:80px;top:{base['top']}px">{MARCA_TXT()}</div>
<div class="ab" style="left:80px;right:80px;bottom:{base['bottom']}px;color:{CR}">
  <div class="k" style="color:{MA};font-size:24px;display:flex;align-items:center;gap:18px"><i style="width:48px;height:2px;background:{MA}"></i>{kicker}</div>
  <div class="h" style="font-size:{tam}px;margin-top:22px">{titulo}</div>
  {f'<div class="t" style="font-size:32px;margin-top:22px;max-width:760px;opacity:.88;font-weight:300">{texto}</div>' if texto else ''}
  {f'<div class="preco" style="font-size:92px;color:{MA};margin-top:26px"><small>R$</small>{preco}</div>' if preco else ''}
  {extra}
</div>"""
    if base.get('rodape'): corpo += rodape(CR, 'rgba(246,239,227,.3)')
    return TI, corpo
HOR_LISTA = lambda fs=34: ''.join(f'<div style="display:flex;justify-content:space-between;font-size:{fs}px;padding:12px 0;border-bottom:1px solid rgba(246,239,227,.25)"><span style="font-weight:500;text-transform:uppercase;letter-spacing:.06em">{d}</span><span style="font-weight:300">{h}</span></div>' for d, h in [('Segunda', 'Fechado'), ('Terça a quinta', '17h às 00h'), ('Sexta', '17h às 02h'), ('Sábado', '12h às 02h'), ('Domingo', '12h às 22h')])
FOTO_PECAS = [  # exemplos com foto de IA primeiro, depois só a estrutura (foto para trocar)
    ('f01_exemplo_promocao', 'balde', 'Promoção da semana', 'Balde com 5 long necks', 'De segunda a quinta, enquanto durar o estoque.', '49,90', ''),
    ('f02_exemplo_happy_hour', 'chope', 'De terça a sexta · 17h às 20h', 'Happy hour', 'Chope em dobro e porções com 20% de desconto.', '', ''),
    ('f03_exemplo_petisco_do_dia', 'isca', 'Petisco do dia', 'Isca de tilápia', 'Empanada na hora, com molho tártaro da casa e limão.', '39,90', ''),
    ('f04_exemplo_ao_vivo', 'samba_real', 'Hoje · a partir das 20h', 'Samba ao vivo', 'Roda de samba com Nome do Artista. Entrada franca.', '', ''),
    ('f05_estrutura_horario', None, 'Funcionamento', 'Horários', '', '', 'LISTA'),
    ('f06_estrutura_endereco', None, 'Onde estamos', 'Rua Exemplo, 123', 'Bairro · Cidade. Na esquina com a Rua Tal, em frente à praça.', '', ''),
    ('f07_estrutura_delivery', None, 'Também na sua casa', 'Delivery', 'Peça pelo WhatsApp (00) 00000-0000 ou pelos apps. Terça a domingo, das 18h às 23h.', '', ''),
    ('f08_estrutura_inauguracao', None, 'Sábado, 00.00 · a partir das 18h', 'Inauguração', 'Venha conhecer a casa. Chope gelado, petisco quente e música boa.', '', ''),
    ('f09_estrutura_aniversariante', None, 'Aniversariante do mês', 'Nome Aqui', 'Parabéns! Passa aqui no seu mês que o primeiro chope é por nossa conta.', '', ''),
    ('f10_estrutura_vagas', None, 'Vem trabalhar com a gente', 'Estamos contratando', 'Garçom · Cozinheiro(a) · Auxiliar de cozinha · Caixa. Currículo pelo WhatsApp (00) 00000-0000.', '', ''),
]
def linha_foto(w, h, base, tam):
    d = {}
    for nome, n, k, t, tx, pr, ex in FOTO_PECAS:
        ex = f'<div style="margin-top:30px">{HOR_LISTA()}</div>' if ex == 'LISTA' else ex
        d[nome] = (lambda n=n, k=k, t=t, tx=tx, pr=pr, ex=ex: foto_peca(w, h, base, n, k, t, tx, pr, ex, tam))
    return d
POSTS_FOTO = linha_foto(1080, 1350, dict(top=80, bottom=150, rodape=True), 92)
STORIES_FOTO = linha_foto(1080, 1920, dict(top=270, bottom=420), 110)

# ------------------------------------------------------------------ geração
def gerar(grupo, pecas, w, h, pasta, so=None):
    pdfs = []
    for nome, f in pecas.items():
        if so and so not in nome: continue
        bg, corpo = f()
        html = os.path.join(T, f'{nome}.html'); open(html, 'w', encoding='utf-8').write(doc(corpo, w, h, bg))
        render(html, 'ambos', escala=1)
        os.makedirs(pasta, exist_ok=True)
        png = os.path.join(pasta, f'mormaco-{grupo}-{nome}.png'); os.replace(html[:-5] + '.png', png); pdfs.append(html[:-5] + '.pdf')
    if not so:
        out = pymupdf.open()
        for p in pdfs: out.insert_pdf(pymupdf.open(p))
        out.save(os.path.join(T, f'canva_{grupo}.pdf'))
    print(grupo, len(pdfs))

if __name__ == '__main__':
    qual = sys.argv[1] if len(sys.argv) > 1 else 'tudo'; so = sys.argv[2] if len(sys.argv) > 2 else None
    RS = os.path.join(R, '11 REDES SOCIAIS')
    if qual in ('posts', 'tudo'): gerar('post', POSTS, 1080, 1350, os.path.join(RS, 'Posts', 'Prévias'), so)
    if qual in ('stories', 'tudo'): gerar('story', STORIES, 1080, 1920, os.path.join(RS, 'Stories', 'Prévias'), so)
    if qual in ('destaques', 'tudo'): destaques(os.path.join(RS, 'Perfil e destaques', 'Capas de destaque'))
    if qual in ('foto', 'tudo'):
        gerar('post-foto', POSTS_FOTO, 1080, 1350, os.path.join(RS, 'Posts', 'Prévias'), so)
        gerar('story-foto', STORIES_FOTO, 1080, 1920, os.path.join(RS, 'Stories', 'Prévias'), so)
    if qual in ('perfil', 'tudo'): perfil(os.path.join(RS, 'Perfil e destaques', 'Foto de perfil'))
