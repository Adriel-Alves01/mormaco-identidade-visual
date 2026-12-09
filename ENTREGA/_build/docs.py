"""PDFs 01 LEIA-ME, 02 MANUAL DA MARCA e 03 APRESENTAÇÃO (páginas 1920x1080). python docs.py"""
import os, shutil, subprocess, tempfile, glob
from pathlib import Path
import pymupdf
from marca import C, FONTES, R, CORES, rgb, cmyk
from textos import *

B = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(B, '_tpl', 'docs'); I = os.path.join(T, 'img')
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
TO, MA, VE, CR, TI = C['tomate'], C['manga'], C['bandeira'], C['creme'], C['tinta']
P0, P1, P2 = C['poente']

# Chrome não abre file:// com "Ç", então as imagens da entrega são copiadas para _tpl/docs/img
IMGS = {
    'principal': 'assets/logo_A_por_do_sol.png', 'selo': 'assets/logo_B_selo.png', 'horizontal': 'assets/logo_C_horizontal.png',
    'umacor': 'assets/logo_D_umacor.png', 'verde': 'assets/logo_A_principal.png', 'camisa': 'assets/logo_A_camisa.png',
    'icone': R + '/05 ÍCONE E SELO/mormaco-icone-tatu.png', 'icone_c': R + '/05 ÍCONE E SELO/mormaco-icone-c.png',
    'tatu': R + '/06 MASCOTE/Pintura PNG/mormaco-tatu-pintura-1200px.png', 'traco': R + '/06 MASCOTE/Traço vetor/mormaco-tatu-traco-tinta.png',
    'est_tinta': R + '/08 GRAFISMOS E ESTAMPA/Estampa/mormaco-estampa-tinta-amostra.jpg',
    'est_verde': R + '/08 GRAFISMOS E ESTAMPA/Estampa/mormaco-estampa-verde-amostra.jpg',
    'est_verm': R + '/08 GRAFISMOS E ESTAMPA/Estampa/mormaco-estampa-vermelho-amostra.jpg',
    'est_creme': R + '/08 GRAFISMOS E ESTAMPA/Estampa/mormaco-estampa-creme-amostra.jpg',
    'cam': R + '/09 MOCKUPS/Camisetas/mormaco-camiseta-preta-logo-central.jpg',
    'avental': R + '/09 MOCKUPS/Aventais/mormaco-avental-verde-logo-central.jpg',
    'cardapio': R + '/09 MOCKUPS/Cardápios/mormaco-cardapio-vermelha.jpg',
    'copo': R + '/09 MOCKUPS/Copos/mormaco-copo-colorido.jpg', 'insta': R + '/09 MOCKUPS/mormaco-instagram.jpg',
    'site': R + '/12 EXTRA · SITE E SISTEMA FUTURO/mormaco-cardapio-digital-3-telas.jpg',
    'foto': 'assets/fotos/brinde.jpg',
}
for el in ('coqueiro', 'folha', 'sol', 'copo'):
    IMGS['g_' + el] = R + f'/08 GRAFISMOS E ESTAMPA/Elementos/mormaco-{el}-tinta.png'
    IMGS['gc_' + el] = R + f'/08 GRAFISMOS E ESTAMPA/Elementos/mormaco-{el}-colorido.png'


def preparar():
    os.makedirs(I, exist_ok=True)
    for k, p in IMGS.items():
        p = p if os.path.isabs(p) else os.path.join(B, p)
        if not os.path.exists(p):
            alt = glob.glob(os.path.join(os.path.dirname(p), '*' + os.path.splitext(p)[1]))
            if not alt: print('falta', p); continue
            p = sorted(alt)[0]
        shutil.copy(p, os.path.join(I, k + os.path.splitext(p)[1]))
    for i, f in enumerate(sorted(glob.glob(R + '/11 REDES SOCIAIS/Posts/Prévias/*.png'))[:6]):
        from PIL import Image
        im = Image.open(f).convert('RGB'); im.thumbnail((700, 900)); im.save(os.path.join(I, f'post_{i}.jpg'), quality=90)


def im(k, st=''):
    f = glob.glob(os.path.join(I, k + '.*'))[0]
    return f'<img src="{Path(f).as_uri()}" style="{st}">'


CSS = f'''{FONTES}
@page{{size:1920px 1080px;margin:0}}
*{{box-sizing:border-box}} html,body{{margin:0}}
body{{font-family:Oswald;color:{TI};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:1920px;height:1080px;position:relative;overflow:hidden;page-break-after:always;background:{CR};padding:110px 130px}}
.h{{font-family:'Alfa Slab One';font-weight:400;line-height:1.02}}
.k{{font-size:18px;font-weight:600;letter-spacing:.22em;text-transform:uppercase}}
.ab{{position:absolute}} p{{margin:0}}
.t{{font-size:27px;font-weight:300;line-height:1.5}}
.rod{{position:absolute;left:130px;right:130px;bottom:56px;display:flex;justify-content:space-between;font-size:15px;letter-spacing:.2em;text-transform:uppercase;opacity:.55}}
.fx i{{display:block;background:{MA}}}
.card{{background:#fff;border-radius:22px;display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative}}
.n{{font-family:'Alfa Slab One';color:{TO}}}
'''


def faixas(w=200, cor=MA):
    return f'<div class="fx" style="width:{w}px">' + ''.join(f'<i style="height:{h}px;margin-top:{g}px;background:{cor}"></i>' for h, g in ((4, 0), (7, 8), (11, 8))) + '</div>'


def sol(r, fx=True):
    fa = ''.join(f'<rect x="0" y="{y}" width="1000" height="{h}" fill="{MA}"/>' for y, h in ((520, 8), (556, 11), (596, 15))) if fx else ''
    return f'''<svg viewBox="110 250 780 390" width="{r * 2}" height="{r}"><defs><linearGradient id="pz" x1="0" y1="250" x2="0" y2="640" gradientUnits="userSpaceOnUse">
<stop offset=".15" stop-color="{P0}"/><stop offset=".6" stop-color="{P1}"/><stop offset="1" stop-color="{P2}"/></linearGradient>
<clipPath id="dz"><circle cx="500" cy="640" r="390"/></clipPath></defs><circle cx="500" cy="640" r="390" fill="url(#pz)"/><g clip-path="url(#dz)">{fa}</g></svg>'''


def pg(corpo, titulo_rod, n, bg=CR, cor=TI, extra=''):
    return f'<section class="pg" style="background:{bg};color:{cor};{extra}">{corpo}<div class="rod" style="color:{cor}"><span>Mormaço · {titulo_rod}</span><span>{n:02d}</span></div></section>'


def cab(kicker, titulo, cor=TO):
    return f'<div class="k" style="color:{cor}">{kicker}</div><div class="h" style="font-size:78px;margin-top:18px">{titulo}</div><div style="margin-top:28px">{faixas(170)}</div>'


def capa(titulo, sub, bg=TI):
    return f'''<section class="pg" style="background:{bg};color:{CR};padding:0">
<div class="ab" style="left:50%;bottom:-6px;margin-left:-620px;opacity:.95">{sol(620)}</div>
<div class="ab" style="left:0;right:0;top:110px;text-align:center"><div class="k" style="color:{MA}">Mormaço · Bar e Petiscaria</div>
<div class="h" style="font-size:120px;margin-top:22px">{titulo}</div><div class="t" style="margin-top:18px;opacity:.85">{sub}</div></div>
<div class="ab" style="left:50%;bottom:70px;margin-left:-330px;width:660px">{im('principal', 'width:660px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))')}</div>
</section>'''


def escrever(nome, paginas, saida):
    os.makedirs(T, exist_ok=True)
    h = os.path.join(T, nome + '.html'); pdf = os.path.join(T, nome + '.pdf')
    open(h, 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(paginas)}</body></html>')
    d = tempfile.mkdtemp()
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--user-data-dir=' + d, '--no-pdf-header-footer', '--virtual-time-budget=40000',
                    '--print-to-pdf=' + pdf, Path(h).as_uri()], capture_output=True)
    os.makedirs(os.path.dirname(saida), exist_ok=True); shutil.copy(pdf, saida)
    doc = pymupdf.open(pdf); print(nome, len(doc), 'páginas')
    for i in range(len(doc)): doc[i].get_pixmap(dpi=36).save(os.path.join(T, f'{nome}_{i + 1:02d}.png'))
    doc.close()


# ------------------------------------------------------------------ 01 LEIA-ME
def leia_me():
    rot = 'Leia-me'
    p = [capa('Leia-me', 'Como encontrar e usar os arquivos da marca')]
    p.append(pg(f'''{cab('Antes de tudo', 'Bem-vindos à<br>marca do Mormaço')}
<p class="t" style="margin-top:50px;width:1000px;font-size:34px">{LEIA_ME_INTRO}</p>
<div class="ab" style="right:130px;top:200px;width:520px">{im('selo', 'width:520px')}</div>''', rot, 2))
    linhas = ''.join(f'''<div style="display:flex;gap:22px;padding:15px 0;border-top:2px solid rgba(30,25,20,.12)">
<span class="n" style="font-size:30px;width:56px;flex:none">{n}</span><div><div style="font-size:23px;font-weight:600;letter-spacing:.06em">{t}</div>
<div style="font-size:18px;font-weight:300;line-height:1.4;opacity:.8;margin-top:3px">{d}</div></div></div>''' for n, t, d in PASTAS)
    p.append(pg(f'''<div class="k" style="color:{TO}">O que tem em cada pasta</div>
<div style="columns:2;column-gap:80px;margin-top:30px">{linhas}</div>''', rot, 3))
    q = ''.join(f'''<div style="display:flex;gap:40px;padding:22px 0;border-top:2px solid rgba(30,25,20,.12)"><div style="width:620px;font-size:25px;font-weight:600">{a}</div>
<div style="font-size:25px;font-weight:300">{b}</div></div>''' for a, b in QUAL_ARQUIVO)
    f = ''.join(f'<div style="background:#fff;border-radius:16px;padding:22px 24px;flex:1"><div class="h" style="font-size:34px;color:{TO}">{a}</div><div style="font-size:18px;font-weight:300;margin-top:8px;line-height:1.35">{b}</div></div>' for a, b in FORMATOS)
    p.append(pg(f'''{cab('Qual arquivo usar', 'Cada uso tem seu formato')}
<div style="margin-top:40px">{q}</div><div style="display:flex;gap:18px;margin-top:40px">{f}</div>''', rot, 4))
    cu = ''.join(f'<div style="display:flex;gap:18px;margin-top:22px"><i style="width:14px;height:14px;border-radius:14px;background:{MA};flex:none;margin-top:13px"></i><span class="t">{c}</span></div>' for c in CUIDADOS)
    p.append(pg(f'''<div style="display:flex;gap:110px">
<div style="flex:1">{cab('Fontes', 'Instalem antes<br>de editar', MA)}<p class="t" style="margin-top:40px">{FONTES_INSTALAR}</p>
<div style="display:flex;gap:40px;margin-top:40px"><div class="h" style="font-size:64px">Aa</div><div style="font-size:64px;font-weight:500">Aa</div></div>
<div style="display:flex;gap:56px;font-size:17px;letter-spacing:.15em;text-transform:uppercase;opacity:.7"><span>Alfa Slab One</span><span>Oswald</span></div></div>
<div style="flex:1">{cab('Cuidados', 'Três combinados', MA)}<div style="margin-top:28px">{cu}</div>
<p class="t" style="margin-top:60px;opacity:.8">Qualquer dúvida, falem comigo.<br><b style="font-weight:600">{ASSINATURA}</b></p></div></div>''', rot, 5, TI, CR))
    escrever('01_leia_me', p, os.path.join(R, '01 LEIA-ME', 'MORMAÇO · LEIA-ME.pdf'))


# ------------------------------------------------------------------ 02 MANUAL
def manual():
    rot = 'Manual da marca'; M = MANUAL; p = [capa('Manual da marca', 'Regras de uso da identidade visual')]; n = [1]
    def add(corpo, bg=CR, cor=TI): n[0] += 1; p.append(pg(corpo, rot, n[0], bg, cor))
    sumario = ['Conceito', 'Versões da logo', 'Área de proteção e tamanho mínimo', 'O que evitar', 'Cores', 'Tipografia', 'Mascote', 'Grafismos e estampa', 'Aplicações', 'Redes sociais']
    add(f'''{cab('Apresentação', 'Para que serve<br>este manual')}<p class="t" style="margin-top:46px;width:1000px;font-size:31px">{M["apresentacao"]}</p>
<div class="ab" style="right:130px;top:150px;width:460px">{''.join(f'<div style="display:flex;gap:20px;padding:10px 0;border-top:2px solid rgba(30,25,20,.12);font-size:22px"><span class="n" style="width:44px">{i + 2:02d}</span>{s}</div>' for i, s in enumerate(sumario))}</div>''')
    cc = ''.join(f'<div style="margin-top:30px"><div class="h" style="font-size:36px;color:{TO}">{a}</div><p style="font-size:23px;font-weight:300;line-height:1.45;margin-top:8px">{b}</p></div>' for a, b in M['conceito'])
    add(f'''<div style="width:860px">{cab('Conceito', 'O fim de tarde<br>virou marca')}{cc}</div>
<div class="ab" style="right:110px;top:150px;width:760px">{im('principal', 'width:760px')}</div>''')
    vs = dict(M['versoes']); cards = [('principal', 'Principal'), ('selo', 'Selo'), ('horizontal', 'Horizontal'), ('umacor', 'Tipográfica'), ('icone', 'Ícone')]
    nomes = {'umacor': 'Uma cor'}
    add(f'''{cab('Versões da logo', 'Uma marca, cinco formatos')}<div style="display:flex;gap:22px;margin-top:50px">{''.join(f"""<div style="flex:1"><div class="card" style="height:330px;padding:30px">{im(k, 'max-width:100%;max-height:100%')}</div>
<div style="font-size:25px;font-weight:600;margin-top:18px">{nomes.get(k, t)}</div><div style="font-size:18px;font-weight:300;line-height:1.4;opacity:.8;margin-top:4px">{vs.get(t, '')}</div></div>""" for k, t in cards)}</div>
<div style="display:flex;gap:22px;margin-top:30px;align-items:center"><div class="card" style="width:200px;height:120px;background:{VE};padding:14px">{im('verde', 'max-height:100%')}</div>
<div class="card" style="width:200px;height:120px;padding:14px">{im('camisa', 'max-height:100%')}</div><p style="font-size:19px;font-weight:300;width:900px;line-height:1.4">Variações aprovadas (pasta 04 · 5 Variações): fundo verde e o tatu de camisa florida, para camisetas, eventos e peças especiais. A principal continua sendo a do pôr do sol.</p></div>''')
    x = 84
    add(f'''<div style="display:flex;gap:110px"><div style="width:760px">{cab('Proteção e tamanho', 'Deixem a marca respirar')}
<p class="t" style="margin-top:40px">{M["protecao"]}</p>
<div style="margin-top:40px">{''.join(f'<div style="display:flex;padding:14px 0;border-top:2px solid rgba(30,25,20,.12);font-size:23px"><span style="flex:1;font-weight:600">{a}</span><span style="width:200px">{b}</span><span style="width:120px;opacity:.7">{c}</span></div>' for a, b, c in M['minimo'])}</div>
<p style="font-size:20px;font-weight:300;margin-top:18px;opacity:.8">{M["minimo_nota"]}</p></div>
<div style="position:relative;width:740px;height:780px;margin-top:20px">
<div class="ab" style="inset:0;border:3px dashed {TO};border-radius:6px"></div>
<div class="ab" style="left:{x}px;right:{x}px;top:{x}px;bottom:{x}px;display:flex;align-items:center;justify-content:center">{im('principal', 'max-width:100%;max-height:100%')}</div>
{''.join(f'<div class="ab n" style="{s};font-size:30px">X</div>' for s in ('left:30px;top:50%;margin-top:-20px', 'right:30px;top:50%;margin-top:-20px', 'left:50%;top:22px', 'left:50%;bottom:22px'))}</div></div>''')
    tf = ['transform:scaleX(1.45) scaleY(.75)', 'transform:rotate(-18deg)', 'filter:hue-rotate(150deg)', 'filter:drop-shadow(14px 14px 0 #00b4ff) drop-shadow(0 0 18px #ff00d4)', '', '', 'opacity:.55;filter:grayscale(1)', '']
    def errado(i, e):
        if i == 4: dentro = f'<div class="ab" style="inset:0">{im("foto", "width:100%;height:100%;object-fit:cover")}</div>{im("umacor", "max-height:80%;position:relative;filter:brightness(.4)")}'
        elif i == 5: dentro = f'<div style="background:{TO};border:5px solid {TI};padding:6px 26px;font:700 58px Arial;color:{CR};font-style:italic">Mormaço</div>'
        elif i == 6: dentro = f'<div style="display:flex;align-items:center;gap:10px">{im("tatu", "height:190px")}<div class="h" style="font-size:40px;color:{TO}">MORMAÇO</div></div>'
        elif i == 7: dentro = im('camisa', 'max-height:88%')
        else: dentro = im('principal', 'max-height:80%;max-width:80%;' + tf[i])
        return f'''<div><div class="card" style="height:250px">{dentro}<svg class="ab" style="right:14px;top:14px" width="46" height="46" viewBox="0 0 46 46"><circle cx="23" cy="23" r="21" fill="{TO}"/><path d="M14 14L32 32M32 14L14 32" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg></div>
<div style="font-size:21px;font-weight:500;margin-top:12px">{e}</div></div>'''
    add(f'''{cab('O que evitar', 'Não façam isso com a logo')}<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px 26px;margin-top:40px">{''.join(errado(i, e) for i, e in enumerate(M['erros']))}</div>''')
    cs = ''.join(f'''<div style="flex:1"><div style="height:330px;border-radius:20px;background:{C[k]};border:{"2px solid rgba(30,25,20,.15)" if k == "creme" else "none"}"></div>
<div style="font-size:28px;font-weight:600;margin-top:18px;text-transform:uppercase;letter-spacing:.06em">{nome}</div><div style="font-size:17px;font-weight:300;opacity:.8">{uso}</div>
<div style="font-size:19px;margin-top:14px;line-height:1.55"><b>HEX</b> {C[k]}<br><b>RGB</b> {" ".join(map(str, rgb(C[k])))}<br><b>CMYK</b> {" ".join(map(str, cmyk(C[k])))}</div></div>''' for k, nome, uso, _ in CORES)
    barra = ''.join(f'<i style="flex:{pp};background:{C[k]};display:flex;align-items:center;padding-left:14px;font-size:17px;font-weight:600;color:{TI if k in ("creme", "manga") else CR}">{pp}%</i>' for k, _, _, pp in CORES)
    add(f'''<div class="k" style="color:{TO}">Cores</div><div style="display:flex;gap:24px;margin-top:30px">{cs}</div>
<div style="display:flex;height:50px;border-radius:10px;overflow:hidden;margin-top:36px;border:2px solid rgba(30,25,20,.12)">{barra}</div>
<div style="display:flex;gap:40px;margin-top:26px;align-items:center"><div style="width:420px;height:46px;border-radius:10px;background:linear-gradient(90deg,{P0},{P1},{P2})"></div>
<p style="font-size:19px;font-weight:300;line-height:1.4;flex:1">Degradê do pôr do sol ({P0} → {P1} → {P2}): só no sol da logo e em fundos de destaque. {M["cores_nota"]}</p></div>''')
    tp = ''.join(f'''<div style="flex:1;background:#fff;border-radius:24px;padding:50px"><div style="font-size:20px;letter-spacing:.18em;text-transform:uppercase;color:{TO};font-weight:600">{u}</div>
<div style="font-family:{"'Alfa Slab One'" if i == 0 else "Oswald"};font-size:{110 if i == 0 else 120}px;font-weight:{400 if i == 0 else 500};margin-top:18px;line-height:1">{"MORMAÇO" if i == 0 else "Bar e Petiscaria"}</div>
<div style="font-family:{"'Alfa Slab One'" if i == 0 else "Oswald"};font-size:30px;margin-top:22px;letter-spacing:.04em">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>0123456789 · R$ 42,90</div>
<div style="font-size:26px;font-weight:600;margin-top:30px">{f}</div><p style="font-size:21px;font-weight:300;line-height:1.45;margin-top:6px">{d}</p></div>''' for i, (f, u, d) in enumerate(M['tipografia']))
    add(f'''<div class="k" style="color:{TO}">Tipografia</div><div style="display:flex;gap:30px;margin-top:30px">{tp}</div>''')
    add(f'''<div style="width:640px">{cab('Mascote', 'O tatu do Mormaço')}<p class="t" style="margin-top:40px">{M["mascote"]}</p></div>
<div class="ab" style="right:560px;top:170px;width:520px;height:720px;display:flex;align-items:center">{im('tatu', 'width:520px')}</div>
<div class="ab" style="right:130px;top:170px;width:400px;height:720px;background:#fff;border-radius:24px;display:flex;align-items:center;padding:30px">{im('traco', 'width:100%')}</div>''')
    gs = ''.join(f'<div class="card" style="width:200px;height:220px;padding:26px">{im("g_" + e, "max-width:100%;max-height:100%")}</div>' for e in ('coqueiro', 'folha', 'sol', 'copo'))
    es = ''.join(f'<div style="flex:1;height:330px;border-radius:20px;overflow:hidden">{im(k, "width:100%;height:100%;object-fit:cover")}</div>' for k in ('est_tinta', 'est_verde', 'est_verm', 'est_creme'))
    add(f'''<div style="display:flex;gap:60px"><div style="width:720px">{cab('Grafismos e estampa', 'Apoio com o mesmo traço')}<p class="t" style="margin-top:36px">{M["grafismos"]}</p></div>
<div style="display:flex;gap:18px;margin-top:30px">{gs}</div></div><div style="display:flex;gap:22px;margin-top:60px">{es}</div>''')
    ap = ''.join(f'<div style="border-radius:18px;overflow:hidden;height:{h}px">{im(k, "width:100%;height:100%;object-fit:cover")}</div>' for k, h in (('cam', 380), ('cardapio', 380), ('copo', 380), ('avental', 380)))
    add(f'''<div class="k" style="color:{TO}">Aplicações</div><div class="h" style="font-size:64px;margin-top:14px">A marca no dia a dia do bar</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-top:50px">{ap}</div>
<p style="font-size:21px;font-weight:300;margin-top:30px">Todas as versões (12 camisetas, 12 aventais, 5 capas de cardápio e copos) estão na pasta 09.</p>''')
    rr = ''.join(f'<div style="margin-top:26px"><div style="font-size:26px;font-weight:600;color:{MA}">{a}</div><p style="font-size:22px;font-weight:300;line-height:1.45;margin-top:4px">{b}</p></div>' for a, b in M['redes'])
    posts = sorted(glob.glob(os.path.join(I, 'post_*.jpg')))[:4]
    add(f'''<div style="width:640px">{cab('Redes sociais', 'Instagram com cara<br>de Mormaço', MA)}{rr}</div>
<div class="ab" style="right:130px;top:150px;display:grid;grid-template-columns:repeat(2,330px);gap:20px">{''.join(f'<img src="{Path(f).as_uri()}" style="width:330px;border-radius:14px">' for f in posts)}</div>''', TI, CR)
    p.append(f'''<section class="pg" style="background:{TO};color:{CR};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
{im('selo', 'width:460px;filter:drop-shadow(0 24px 30px rgba(0,0,0,.35))')}<div class="t" style="margin-top:50px;font-size:30px">Dúvidas sobre o uso da marca? Falem comigo antes de produzir.</div>
<div class="k" style="margin-top:20px">{ASSINATURA}</div></section>''')
    escrever('02_manual', p, os.path.join(R, '02 MANUAL DA MARCA', 'MORMAÇO · MANUAL DA MARCA.pdf'))


# ------------------------------------------------------------------ 03 APRESENTAÇÃO
def apresentacao():
    rot = 'Apresentação'; p = [capa('Mormaço', 'Bar e Petiscaria · apresentação da identidade visual', TI)]; n = [1]
    def add(corpo, bg=CR, cor=TI): n[0] += 1; p.append(pg(corpo, rot, n[0], bg, cor))
    con = MANUAL['conceito']
    add(f'''<div class="ab" style="left:50%;bottom:-6px;margin-left:-560px;opacity:.9">{sol(560)}</div>
<div style="text-align:center;margin-top:80px"><div class="k" style="color:{MA}">{con[0][0]}</div><div class="h" style="font-size:150px;margin-top:20px">Mormaço</div>
<p class="t" style="font-size:36px;width:1150px;margin:36px auto 0">{con[0][1]}</p></div>''', TI, CR)
    add(f'''<div style="width:760px">{cab(con[1][0], 'Um cliente que<br>chegou cedo')}<p class="t" style="margin-top:40px;font-size:32px">{con[1][1]}</p></div>
<div class="ab" style="right:120px;top:90px;width:700px">{im('tatu', 'width:700px')}</div>''')
    add(f'''<div style="display:flex;gap:90px;align-items:center;height:100%;margin-top:-40px"><div style="width:820px">{im('principal', 'width:820px')}</div>
<div style="flex:1">{''.join(f'<div style="margin-top:40px"><div class="h" style="font-size:44px;color:{TO}">{a}</div><p class="t" style="margin-top:10px">{b}</p></div>' for a, b in con[2:])}</div></div>''')
    add(f'''<div class="k" style="color:{TO}">Cores</div><div class="h" style="font-size:70px;margin-top:14px">A paleta do fim de tarde</div>
<div style="display:flex;gap:0;margin-top:60px;height:420px;border-radius:24px;overflow:hidden;border:2px solid rgba(30,25,20,.15)">{''.join(f'<div style="flex:{pp};background:{C[k]};display:flex;align-items:flex-end;padding:26px;color:{TI if k in ("creme", "manga") else CR}"><div><div style="font-size:26px;font-weight:600;text-transform:uppercase">{nome}</div><div style="font-size:20px">{C[k]}</div></div></div>' for k, nome, _, pp in CORES)}</div>
<p class="t" style="margin-top:40px;width:1300px">{MANUAL["cores_nota"]}</p>''')
    add(f'''<div class="k" style="color:{TO}">Versões</div><div class="h" style="font-size:70px;margin-top:14px">Funciona do letreiro ao favicon</div>
<div style="display:flex;gap:24px;margin-top:60px;align-items:stretch">{''.join(f'<div class="card" style="flex:{fl};height:500px;padding:40px;{bgc}">{im(k, "max-width:100%;max-height:100%")}</div>' for k, fl, bgc in (('principal', 1.3, ''), ('selo', 1.1, ''), ('verde', 1.1, f'background:{TI}'), ('icone', .7, '')))}</div>''')
    gr = ''.join(f'<div style="flex:1;height:100%">{im("gc_" + e, "width:100%;height:100%;object-fit:contain")}</div>' for e in ('coqueiro', 'folha', 'sol', 'copo'))
    add(f'''<div style="display:flex;gap:60px;height:100%"><div style="width:620px">{cab('Grafismos', 'Coqueiro, folha,<br>sol e copo', MA)}<p class="t" style="margin-top:36px">{MANUAL["grafismos"]}</p>
<div style="display:flex;gap:20px;height:260px;margin-top:50px">{gr}</div></div>
<div style="flex:1;border-radius:24px;overflow:hidden;height:820px">{im('est_verm', 'width:100%;height:100%;object-fit:cover')}</div></div>''', TI, CR)
    big = lambda k: f'<div style="border-radius:22px;overflow:hidden;height:100%">{im(k, "width:100%;height:100%;object-fit:cover")}</div>'
    add(f'''<div class="k" style="color:{TO}">Aplicações</div><div class="h" style="font-size:64px;margin-top:14px">Na mesa, no balcão e no uniforme</div>
<div style="display:grid;grid-template-columns:1.25fr 1fr 1fr;grid-template-rows:310px 310px;gap:22px;margin-top:40px">
<div style="grid-row:span 2">{big('cam')}</div>{big('copo')}{big('cardapio')}{big('avental')}{big('insta')}</div>''')
    posts = sorted(glob.glob(os.path.join(I, 'post_*.jpg')))[:4]
    add(f'''<div style="width:560px">{cab('Redes sociais', 'Pronto para postar', MA)}<p class="t" style="margin-top:36px">Posts, stories, capas de destaque e foto de perfil, todos em modelo editável no Canva. É só trocar foto e texto.</p></div>
<div class="ab" style="right:130px;top:330px;display:flex;gap:20px">{''.join(f'<img src="{Path(f).as_uri()}" style="width:270px;border-radius:14px">' for f in posts)}</div>''', TI, CR)
    add(f'''<div class="k" style="color:{TO}">Extra · Próximo passo</div><div class="h" style="font-size:70px;margin-top:14px">Site / Sistema futuro</div>
<p class="t" style="margin-top:24px;width:1400px">Quando vocês quiserem um site com sistema integrado, com cardápio digital, pedidos pela mesa e plataforma de gestão financeira, este é o caminho. Aqui vai uma demonstração prévia do visual.</p>
<div style="margin-top:40px;border-radius:24px;overflow:hidden;height:560px;background:{TI}">{im('site', 'width:100%;height:100%;object-fit:contain')}</div>''')
    p.append(f'''<section class="pg" style="background:{TI};color:{CR};padding:0">
<div class="ab" style="left:50%;bottom:-6px;margin-left:-620px">{sol(620)}</div>
<div class="ab" style="left:0;right:0;top:150px;text-align:center"><div class="h" style="font-size:170px">Saúde!</div>
<div class="t" style="margin-top:30px;font-size:32px">Obrigado pela confiança. Que o Mormaço seja o fim de tarde preferido da cidade.</div>
<div class="k" style="margin-top:36px;color:{MA}">{ASSINATURA}</div></div></section>''')
    escrever('03_apresentacao', p, os.path.join(R, '03 APRESENTAÇÃO', 'MORMAÇO · APRESENTAÇÃO.pdf'))


if __name__ == '__main__':
    preparar(); leia_me(); manual(); apresentacao()
