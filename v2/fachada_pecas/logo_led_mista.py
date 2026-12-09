# Logo principal V2 em LED, versão mista:
# tatu, sol e placa impressos em ACM recortado (desenho intacto, luz por trás à noite);
# neon só no contorno do sol, nas 3 faixas do pôr do sol e no nome MORMAÇO (letra caixa acesa).
import base64, json
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
LOGO = b64('../logo/A_por_do_sol_transp.png')
SIL = json.load(open('tatu_linhas.json'))['sil'][0]
PLACA = 'M60,640 H940 L940,640 L970,670 V890 L940,920 H60 L30,890 V670 Z'
FITA = 'M120,900 H880 L850,945 L880,990 H120 L150,945 Z'
NOME = 'x="500" y="830" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3"'
FUNDOS = {'ACM vermelho': ('#D0302A', '#2B0E0C'), 'ACM preto': ('#1C1A19', '#0B0A0A')}

def peca(i, noite):
    f = lambda nome: f'filter="url(#{nome}{i})"'
    tubo = f('glow') if noite else f('sombra')
    neon_sol, neon_faixa = ('#FF8A3A', '#FFD35A') if noite else ('#F4B68A', '#F6DFA0')
    defs = f'''<defs>
<filter id="glow{i}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9" result="b"/><feGaussianBlur in="SourceGraphic" stdDeviation="2" result="c"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="c"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="sombra{i}"><feDropShadow dx="2" dy="3" stdDeviation="1.5" flood-color="#000" flood-opacity=".45"/></filter>
<filter id="halo{i}" x="-25%" y="-25%" width="150%" height="150%"><feMorphology in="SourceAlpha" operator="dilate" radius="8" result="d"/><feGaussianBlur in="d" stdDeviation="24" result="g"/>
<feFlood flood-color="#FFB45A"/><feComposite in2="g" operator="in"/></filter>
<filter id="escuro{i}"><feComponentTransfer><feFuncR type="linear" slope=".42"/><feFuncG type="linear" slope=".38"/><feFuncB type="linear" slope=".36"/></feComponentTransfer></filter>
<mask id="livre{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1100"><rect width="1000" height="1100" fill="#fff"/>
<svg x="200" y="116" width="600" height="639" viewBox="215 170 1580 1683"><path d="{SIL}" fill="#000" stroke="#000" stroke-width="90" stroke-linejoin="round"/></svg>
<path d="{PLACA}" fill="#000" stroke="#000" stroke-width="24"/><path d="{FITA}" fill="#000" stroke="#000" stroke-width="20"/></mask>
<clipPath id="disco{i}"><circle cx="500" cy="640" r="384"/></clipPath></defs>'''
    logo = f'<image href="data:image/png;base64,{LOGO}" width="1000" height="1100"/>'
    corpo = (f'<g {f("halo")}>{logo}</g><g {f("escuro")}>{logo}</g>' if noite else f'<g {f("sombra")}>{logo}</g>')
    faixas = ''.join(f'<line x1="0" x2="1000" y1="{y}" y2="{y}"/>' for y in (524, 561.5, 603.5))
    neon = f'''<g mask="url(#livre{i})" fill="none" stroke-linecap="round" {tubo}>
<circle cx="500" cy="640" r="390" stroke="{neon_sol}" stroke-width="9"/>
<g clip-path="url(#disco{i})" stroke="{neon_faixa}" stroke-width="7">{faixas}</g></g>'''
    letra = (f'<text {NOME} fill="#FFF4DC" stroke="#1E1914" stroke-width="8" paint-order="stroke" {f("glow")}>MORMAÇO</text>' if noite else '')
    return defs + corpo + neon + letra

def painel(i, cor, noite):
    return f'<svg viewBox="-80 -60 1160 1220" width="470" height="494" style="background:{cor};display:block">{peca(i, noite)}</svg>'

linhas, i = [], 0
for nome, (dia, noite) in FUNDOS.items():
    cels = []
    for n, c in ((0, dia), (1, noite)):
        i += 1; cels.append(f'<figure>{painel(i, c, n)}<figcaption>{nome} · {"aceso à noite" if n else "de dia"}</figcaption></figure>')
    linhas.append(f'<div class="lin">{"".join(cels)}</div>')
html = f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet">
<style>html,body{{overflow:hidden}}body{{margin:0;background:#EAE3D8;font-family:Oswald;color:#1E1914;width:1600px}}.w{{padding:36px 40px;display:grid;grid-template-columns:1fr 470px 470px;gap:20px 24px;align-items:start}}
.lin{{display:contents}}figure{{margin:0}}figcaption{{font-size:15px;color:#6b5f52;margin-top:6px}}h1{{font-size:28px;margin:0 0 6px;letter-spacing:.5px}}
.txt{{grid-row:span 2;font-size:17px;line-height:1.4;color:#3a322b}}.txt b{{color:#C8402A}}.txt li{{margin-bottom:8px}}</style></head><body><div class="w">
<div class="txt"><h1>Logo em LED · versão mista</h1>
<p>O desenho do tatu fica inteiro, do jeito que está na logo principal. O LED entra só no que é simples de fazer em neon.</p>
<ul><li><b>ACM recortado e impresso:</b> tatu, sol, placa e faixa verde. À noite recebem luz por trás, que contorna a peça.</li>
<li><b>Neon flex laranja:</b> o contorno do sol.</li><li><b>Neon flex amarelo:</b> as 3 faixas do pôr do sol.</li>
<li><b>Letra caixa com LED:</b> o nome MORMAÇO acende de frente.</li></ul>
<p>São 2 cores de neon, mais a luz branca quente das letras e do fundo. Na quina de 1,5 m, a peça fica com cerca de 1,3 m de altura.</p></div>
{"".join(linhas)}</div></body></html>'''
open('logo_led_mista.html', 'w', encoding='utf-8').write(html)
