"""Pasta 07 FONTES E ESPECIFICAÇÕES: PDF de especificações técnicas, tokens para o site e ficha em texto. python spec.py"""
import os
from docs import *   # CSS, pg, cab, capa, escrever, im, preparar, cores e caminhos

O = os.path.join(R, '07 FONTES E ESPECIFICAÇÕES')
ALFA, OSW = "'Alfa Slab One'", 'Oswald'

# nome, fonte, peso, tamanho, entrelinha, espaçamento, caixa, exemplo
INSTA = [
    ('Título principal', ALFA, 400, '96–150 px', '0,95', '0', 'ALTA', 'Happy Hour', 120),
    ('Preço', ALFA, 400, '88–120 px (R$ = 38%)', '1,0', '0', '—', '<small style="font-size:.38em;vertical-align:.95em">R$</small>49,90', 100),
    ('Chamada / kicker', OSW, 500, '24–26 px', '1,2', '32%', 'ALTA', 'Todo dia útil', 26),
    ('Texto de apoio', OSW, 400, '30–40 px', '1,3', '0', 'normal', 'Chope em dobro e porção com 20% off', 34),
    ('Etiqueta (tag)', OSW, 600, '24 px', '1,0', '24%', 'ALTA', 'Promoção', 24),
    ('Rodapé (@ e WhatsApp)', OSW, 500, '26 px', '1,0', '12%', 'normal', '@mormacobar · (00) 00000-0000', 26),
]
IMPRESSO = [
    ('Capa do cardápio', ALFA, 400, '48–72 pt', '95%', '0', 'ALTA', 'Cardápio', 90),
    ('Título de seção', ALFA, 400, '22–28 pt', '100%', '0', 'ALTA', 'Petiscos', 52),
    ('Nome do prato', OSW, 600, '12–14 pt', '120%', '4%', 'ALTA', 'Isca de tilápia', 30),
    ('Descrição do prato', OSW, 300, '9–10 pt', '130%', '0', 'normal', 'Empanada na hora, com molho tártaro da casa e limão.', 24),
    ('Preço', ALFA, 400, '14–16 pt', '100%', '0', '—', '39,90', 36),
    ('Legenda / rodapé', OSW, 500, '7–8 pt (mínimo 7 pt)', '120%', '15%', 'ALTA', 'Preços em reais · Aceitamos Pix', 18),
]
SITE = [
    ('H1 · título da página', ALFA, 400, '40–56 px (celular 34 px)', '1,05', '0', 'ALTA', 'Mormaço', 56),
    ('H2 · seção', ALFA, 400, '28–32 px', '1,1', '0', 'ALTA', 'Mais pedidos', 32),
    ('H3 · item / card', OSW, 600, '18–20 px', '1,25', '2%', 'normal', 'Balde 6 Long Necks', 20),
    ('Texto', OSW, 400, '16–18 px', '1,5', '0', 'normal', 'Tirado na hora, colarinho cremoso.', 17),
    ('Botão', OSW, 600, '14–16 px', '1,0', '12%', 'ALTA', 'Ver pedido', 16),
    ('Legenda', OSW, 400, '13–14 px', '1,4', '2%', 'normal', 'Valores ilustrativos', 13),
]


def tabela(rows, unidade):
    cab_ = ''.join(f'<th style="text-align:left;font-weight:600;font-size:15px;letter-spacing:.16em;text-transform:uppercase;padding:0 18px 12px 0;opacity:.6">{h}</th>'
                   for h in ('Uso', 'Exemplo', 'Fonte · peso', f'Tamanho ({unidade})', 'Entrelinha', 'Espaçamento', 'Caixa'))
    lin = ''
    for nome, f, w, tam, ent, esp, cx, ex, px in rows:
        up = 'uppercase' if cx == 'ALTA' else 'none'
        tr = esp.replace('%', '') if esp not in ('0', '—') else '0'
        amostra = f'<div style="font-family:{f};font-weight:{w};font-size:{min(px, 64)}px;line-height:1;text-transform:{up};letter-spacing:{float(tr) / 100}em;white-space:nowrap;overflow:hidden;max-width:620px">{ex}</div>'
        fn = 'Alfa Slab One' if 'Alfa' in f else f'Oswald {w}'
        lin += f'''<tr style="border-top:2px solid rgba(30,25,20,.12)"><td style="padding:16px 18px 16px 0;font-size:21px;font-weight:600;width:250px">{nome}</td>
<td style="padding:16px 18px 16px 0;width:640px">{amostra}</td><td style="font-size:19px;padding-right:18px">{fn}</td><td style="font-size:19px;padding-right:18px">{tam}</td>
<td style="font-size:19px">{ent}</td><td style="font-size:19px">{esp}</td><td style="font-size:19px">{cx}</td></tr>'''
    return f'<table style="border-collapse:collapse;width:100%;margin-top:34px">{cab_}{lin}</table>'


def lista(itens, cor=TO, fs=21):
    return ''.join(f'<div style="display:flex;gap:16px;padding:11px 0;border-top:2px solid rgba(30,25,20,.10);font-size:{fs}px"><span style="width:330px;flex:none;font-weight:600;color:{cor}">{a}</span><span style="font-weight:300;line-height:1.4">{b}</span></div>' for a, b in itens)


def pdf():
    rot = 'Especificações técnicas'; p = [capa('Especificações', 'Fontes, tamanhos de letra, cores, medidas e regras de produção')]; n = [1]
    def add(corpo, bg=CR, cor=TI): n[0] += 1; p.append(pg(corpo, rot, n[0], bg, cor))
    chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 ÁÃÂÇÉÊÍÓÕÚ áãâçéêíóõú R$ % & @ ! ?'
    pesos = ''.join(f'<div style="flex:1"><div style="font-family:Oswald;font-weight:{w};font-size:58px;line-height:1">Mormaço</div><div style="font-size:16px;letter-spacing:.14em;margin-top:8px;opacity:.6">{nm} · {w}</div></div>'
                    for w, nm in ((300, 'LIGHT'), (400, 'REGULAR'), (500, 'MEDIUM'), (600, 'SEMIBOLD'), (700, 'BOLD')))
    add(f'''<div class="k" style="color:{TO}">Fontes</div>
<div style="display:flex;gap:30px;margin-top:26px">
<div style="flex:1;background:#fff;border-radius:22px;padding:40px"><div style="font-size:18px;letter-spacing:.16em;color:{TO};font-weight:600">ALFA SLAB ONE · TÍTULOS</div>
<div class="h" style="font-size:120px;margin-top:10px">Aa Çç</div><div class="h" style="font-size:24px;line-height:1.5;margin-top:16px">{chars}</div>
<p style="font-size:18px;font-weight:300;margin-top:18px;line-height:1.4">Um peso só (Regular). Nome, títulos e preços. Sempre em caixa alta nos títulos, nunca em textos longos.</p></div>
<div style="flex:1.25;background:#fff;border-radius:22px;padding:40px"><div style="font-size:18px;letter-spacing:.16em;color:{TO};font-weight:600">OSWALD · APOIO, TEXTO E PREÇOS</div>
<div style="font-size:120px;font-weight:500;line-height:1;margin-top:10px">Aa Çç</div><div style="font-size:24px;line-height:1.5;margin-top:16px">{chars}</div>
<div style="display:flex;gap:10px;margin-top:22px">{pesos}</div></div></div>
<p style="font-size:19px;font-weight:300;margin-top:24px">As duas são gratuitas (licença SIL Open Font License): podem ser usadas em impressos, site, fachada e produtos, inclusive para venda. Arquivos na pasta <b style="font-weight:600">07 · Fontes</b>. Fonte de reserva, se não houver como instalar: <b style="font-weight:600">Arial Black</b> para títulos e <b style="font-weight:600">Arial Narrow</b> para texto.</p>''')
    add(f'''{cab('Hierarquia de texto · Instagram', 'Posts e stories (arte de 1080 px)')}{tabela(INSTA, 'px')}
<p style="font-size:18px;font-weight:300;margin-top:22px">Margem lateral de 80 px. Nos stories, deixem 250 px livres em cima e embaixo (área do nome do perfil e da caixa de resposta). No máximo 3 tamanhos de letra por peça.</p>''')
    add(f'''{cab('Hierarquia de texto · impressos', 'Cardápio, panfleto, cartaz')}{tabela(IMPRESSO, 'pt')}
<p style="font-size:18px;font-weight:300;margin-top:22px">Medidas para A4 (210 × 297 mm). Em A5, reduzam 20%; em cartaz A3, aumentem 40%. Texto nunca menor que 7 pt e nunca em creme fino sobre fundo amarelo.</p>''')
    add(f'''{cab('Hierarquia de texto · site e sistema', 'Cardápio digital, site e painel')}{tabela(SITE, 'px')}
<p style="font-size:18px;font-weight:300;margin-top:22px">Tudo isso já está pronto em código no arquivo <b style="font-weight:600">Para o site/mormaco-tokens.css</b> (cores, fontes e tamanhos). Basta o programador importar.</p>''')
    cs = ''.join(f'''<tr style="border-top:2px solid rgba(30,25,20,.12)"><td style="padding:14px 0;width:90px"><div style="width:64px;height:64px;border-radius:12px;background:{C[k]};border:2px solid rgba(30,25,20,.15)"></div></td>
<td style="font-size:23px;font-weight:600">{nome}</td><td style="font-size:21px">{C[k]}</td><td style="font-size:21px">{" · ".join(map(str, rgb(C[k])))}</td><td style="font-size:21px">{" · ".join(map(str, cmyk(C[k])))}</td><td style="font-size:21px">{pp}%</td><td style="font-size:18px;font-weight:300">{uso}</td></tr>''' for k, nome, uso, pp in CORES)
    th = ''.join(f'<th style="text-align:left;font-size:15px;letter-spacing:.16em;opacity:.6;padding-bottom:10px">{h}</th>' for h in ('', 'COR', 'HEX', 'RGB', 'CMYK', 'USO NA PEÇA', 'ONDE'))
    ok = [(CR, TI, 'Creme sobre tinta'), (TI, CR, 'Tinta sobre creme'), (CR, TO, 'Creme sobre tomate'), (CR, VE, 'Creme sobre verde'), (TI, MA, 'Tinta sobre manga'), (MA, TI, 'Manga sobre tinta')]
    no = [(MA, CR, 'Manga sobre creme'), (TO, VE, 'Tomate sobre verde'), (CR, MA, 'Creme sobre manga')]
    amostra = lambda c, b, t, x: f'<div style="flex:1;background:{b};border-radius:14px;padding:16px 18px;border:2px solid rgba(30,25,20,.12);position:relative"><div class="h" style="color:{c};font-size:34px">Aa</div><div style="color:{c};font-size:15px;margin-top:4px">{t}</div>{"" if x else f"<b style=\'position:absolute;right:12px;top:10px;color:{TO};font-size:22px\'>✕</b>"}</div>'
    add(f'''<div class="k" style="color:{TO}">Cores · códigos técnicos</div><table style="border-collapse:collapse;width:100%;margin-top:20px">{th}{cs}</table>
<div style="display:flex;gap:20px;margin-top:22px;align-items:center"><div style="width:360px;height:44px;border-radius:10px;background:linear-gradient(90deg,{P0},{P1},{P2})"></div><span style="font-size:19px">Degradê do pôr do sol: {P0} → {P1} → {P2} (de cima para baixo, só no sol)</span></div>
<div style="display:flex;gap:40px;margin-top:24px"><div style="flex:6"><div style="font-size:16px;letter-spacing:.16em;font-weight:600;margin-bottom:10px">COMBINAÇÕES DE TEXTO QUE FUNCIONAM</div><div style="display:flex;gap:12px">{"".join(amostra(c, b, t, 1) for c, b, t in ok)}</div></div>
<div style="flex:3"><div style="font-size:16px;letter-spacing:.16em;font-weight:600;margin-bottom:10px;color:{TO}">EVITEM (POUCO CONTRASTE)</div><div style="display:flex;gap:12px">{"".join(amostra(c, b, t, 0) for c, b, t in no)}</div></div></div>
<p style="font-size:17px;font-weight:300;margin-top:16px">O CMYK é referência; telas e papéis mudam a cor. Antes de tiragem grande (fachada, copo, camiseta), peçam prova de cor à gráfica e comparem com o HEX na tela.</p>''')
    minimo = [(a, f'{b} · {c}') for a, b, c in MANUAL['minimo']]
    fundos = [('Fundo creme ou claro', 'Logo principal colorida.'), ('Fundo tinta (escuro)', 'Logo principal ou selo. Uma cor em creme.'),
              ('Fundo verde ou vermelho', 'Selo ou versão uma cor em creme.'), ('Sobre foto', 'Só em área escura e lisa da foto; se não houver, usem uma tarja creme ou tinta atrás.'),
              ('Gravação, carimbo, laser', 'Versão uma cor (tinta ou creme). Nunca a colorida.')]
    add(f'''<div style="display:flex;gap:90px"><div style="flex:1">{cab('Logo · regras técnicas', 'Tamanho e fundo')}
<div style="margin-top:34px;font-size:16px;letter-spacing:.16em;font-weight:600">TAMANHO MÍNIMO (IMPRESSO · TELA)</div>{lista(minimo)}
<p style="font-size:18px;font-weight:300;margin-top:14px">{MANUAL["minimo_nota"]} Área livre em volta = X (altura das letras de MORMAÇO).</p></div>
<div style="flex:1"><div style="margin-top:150px;font-size:16px;letter-spacing:.16em;font-weight:600">QUAL VERSÃO EM CADA FUNDO</div>{lista(fundos)}</div></div>''')
    tela = [('Post do Instagram', '1080 × 1350 px (4:5) · PNG ou JPG'), ('Story / Reels', '1080 × 1920 px (9:16) · área segura 1080 × 1420'),
            ('Foto de perfil', '1080 × 1080 px · aparece em círculo (use o selo ou o ícone)'), ('Capa de destaque', '1080 × 1920 px · ícone no círculo central'),
            ('WhatsApp Business', 'Perfil 640 × 640 px · use o selo'), ('Favicon do site', '32 × 32 e 180 × 180 px (pasta 05)'),
            ('Cardápio digital / site', 'Imagens em WebP ou JPG até 300 KB · logo em SVG')]
    imp = [('Resolução', '300 dpi no tamanho final'), ('Modo de cor', 'CMYK para gráfica · RGB só para tela'), ('Sangria', '3 mm em cada lado · margem de segurança 5 mm'),
           ('Arquivo para gráfica', 'PDF/X-1a com fontes em curva (os PDF da pasta 04 já estão)'), ('Cardápio', 'A4 (210 × 297 mm) ou A5 · papel couché 250 g fosco ou laminado'),
           ('Copo', 'Serigrafia 1 cor: versão uma cor · colorido: adesivo/transfer com a principal'), ('Camiseta e avental', 'Silk até 4 cores ou DTF colorido · logo central 25–28 cm, peito 8–9 cm'),
           ('Bordado', 'Selo ou uma cor, mínimo 6 cm · o traço do tatu fecha abaixo disso'), ('Fachada / ACM / LED', 'Sempre vetor (SVG, PDF, AI) · aprovar prova de cor antes')]
    add(f'''{cab('Medidas e produção', 'Para não errar no arquivo')}<div style="display:flex;gap:70px;margin-top:30px">
<div style="flex:1"><div style="font-size:16px;letter-spacing:.16em;font-weight:600">TELA (REDES, SITE)</div>{lista(tela, TO, 19)}</div>
<div style="flex:1.15"><div style="font-size:16px;letter-spacing:.16em;font-weight:600">IMPRESSÃO E PRODUÇÃO</div>{lista(imp, TO, 19)}</div></div>''')
    nomes = [('mormaco-logo-principal.svg', 'marca · peça · versão'), ('-fundo-creme.jpg', 'já tem fundo; o PNG não tem'), ('-tinta / -creme', 'cor da versão de uma cor'),
             ('-texto-editavel.svg', 'texto vivo, precisa das fontes instaladas'), ('-1200px / -512px', 'tamanho em pixels')]
    add(f'''<div style="display:flex;gap:90px"><div style="flex:1">{cab('Arquivos', 'Como ler os nomes', MA)}<div style="margin-top:30px">{lista(nomes, MA)}</div></div>
<div style="flex:1">{cab('Formatos', 'Qual abrir', MA)}<div style="margin-top:30px">{lista(FORMATOS, MA)}</div></div></div>''', TI, CR)
    escrever('07_especificacoes', p, os.path.join(O, 'MORMAÇO · ESPECIFICAÇÕES TÉCNICAS.pdf'))


def tokens():
    import shutil
    d = os.path.join(O, 'Para o site'); os.makedirs(os.path.join(d, 'fonts'), exist_ok=True)
    shutil.copy(os.path.join(B, 'fonts', 'AlfaSlabOne-Regular.ttf'), os.path.join(d, 'fonts'))
    shutil.copy(os.path.join(B, 'fonts', 'Oswald-VF.ttf'), os.path.join(d, 'fonts'))
    css = f'''/* Mormaço · Bar e Petiscaria — tokens da marca para site e sistema.
   As fontes já estão em ./fonts ao lado deste arquivo: copiem a pasta junto. */
@font-face {{ font-family: "Alfa Slab One"; src: url("fonts/AlfaSlabOne-Regular.ttf") format("truetype"); font-display: swap; }}
@font-face {{ font-family: "Oswald"; src: url("fonts/Oswald-VF.ttf") format("truetype"); font-weight: 200 700; font-display: swap; }}

:root {{
  /* cores */
  --mormaco-tomate: {TO};
  --mormaco-manga: {MA};
  --mormaco-verde: {VE};
  --mormaco-creme: {CR};
  --mormaco-tinta: {TI};
  --mormaco-poente: linear-gradient(180deg, {P0} 15%, {P1} 60%, {P2} 100%);

  /* fontes */
  --font-titulo: "Alfa Slab One", "Arial Black", serif;
  --font-texto: "Oswald", "Arial Narrow", sans-serif;

  /* tamanhos */
  --fs-h1: clamp(34px, 5vw, 56px);
  --fs-h2: clamp(26px, 3vw, 32px);
  --fs-h3: 20px;
  --fs-texto: 17px;
  --fs-botao: 15px;
  --fs-legenda: 13px;

  --raio: 16px;
}}

body {{ font-family: var(--font-texto); font-weight: 400; font-size: var(--fs-texto); line-height: 1.5; color: var(--mormaco-tinta); background: var(--mormaco-creme); }}
h1, h2 {{ font-family: var(--font-titulo); font-weight: 400; text-transform: uppercase; }}
h1 {{ font-size: var(--fs-h1); line-height: 1.05; }}
h2 {{ font-size: var(--fs-h2); line-height: 1.1; }}
h3 {{ font-family: var(--font-texto); font-weight: 600; font-size: var(--fs-h3); line-height: 1.25; letter-spacing: .02em; }}
.preco {{ font-family: var(--font-titulo); color: var(--mormaco-tomate); }}
.kicker {{ font-weight: 500; text-transform: uppercase; letter-spacing: .32em; font-size: var(--fs-legenda); color: var(--mormaco-tomate); }}
.botao {{ font-weight: 600; font-size: var(--fs-botao); text-transform: uppercase; letter-spacing: .12em; background: var(--mormaco-tomate); color: var(--mormaco-creme); border-radius: var(--raio); padding: 14px 22px; border: 0; }}
small, .legenda {{ font-size: var(--fs-legenda); letter-spacing: .02em; }}
'''
    open(os.path.join(d, 'mormaco-tokens.css'), 'w', encoding='utf-8').write(css)
    import json
    json.dump({'cores': {k: C[k] for k in ('tomate', 'manga', 'bandeira', 'creme', 'tinta')} | {'poente': C['poente']},
               'fontes': {'titulo': 'Alfa Slab One', 'texto': 'Oswald'},
               'tamanhos_px': {'h1': '34-56', 'h2': '26-32', 'h3': 20, 'texto': 17, 'botao': 15, 'legenda': 13}},
              open(os.path.join(d, 'mormaco-tokens.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)


def ficha():
    linhas = ['MORMAÇO · BAR E PETISCARIA — FICHA TÉCNICA RÁPIDA', '', 'FONTES', '  Alfa Slab One (títulos, nome, preços) · Oswald 300–700 (apoio, texto)', '',
              'CORES']
    linhas += [f'  {nome:<15} HEX {C[k]}  RGB {" ".join(map(str, rgb(C[k])))}  CMYK {" ".join(map(str, cmyk(C[k])))}' for k, nome, _, _ in CORES]
    linhas += [f'  Degradê do sol  {" → ".join(C["poente"])}', '']
    for t, rows in (('INSTAGRAM (px)', INSTA), ('IMPRESSOS (pt)', IMPRESSO), ('SITE (px)', SITE)):
        linhas += [t] + [f'  {nome:<24} {("Alfa Slab One" if "Alfa" in f else f"Oswald {w}"):<14} {tam:<24} entrelinha {ent:<5} espaç. {esp:<4} caixa {cx}' for nome, f, w, tam, ent, esp, cx, _, _ in rows] + ['']
    linhas += ['IMPRESSÃO', '  300 dpi · CMYK · sangria 3 mm · margem 5 mm · PDF/X-1a com fontes em curva', '',
               'TAMANHO MÍNIMO DA LOGO'] + [f'  {a}: {b} / {c}' for a, b, c in MANUAL['minimo']]
    open(os.path.join(O, 'mormaco-ficha-tecnica.txt'), 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')


if __name__ == '__main__':
    preparar(); pdf(); tokens(); ficha()
