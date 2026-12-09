"""Mockup do cardápio digital no celular (FUTURAMENTE). python digital.py [so_mock]
Telas HTML -> PNG em _tpl/digital/, mockups em 12 EXTRA · SITE E SISTEMA FUTURO/."""
import os
from pathlib import Path
from marca import C, FONTES, R
from render import render

B = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(B, 'assets'); T = os.path.join(B, '_tpl', 'digital')
os.makedirs(T, exist_ok=True)
U = lambda p: Path(os.path.join(A, p)).as_uri()
CR, TO, MA, VE, TI = C['creme'], C['tomate'], C['manga'], C['bandeira'], C['tinta']
PO = C['poente']

CSS = f'''{FONTES}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:var(--w);height:var(--h);overflow:hidden;font-family:Oswald;color:{TI};background:{CR};-webkit-font-smoothing:antialiased}}
.h{{font-family:'Alfa Slab One';font-weight:400;line-height:1}}
.k{{font-weight:500;letter-spacing:.22em;text-transform:uppercase;font-size:10px}}
.ab{{position:absolute}} img{{display:block}}
.status{{height:46px;display:flex;justify-content:space-between;align-items:center;padding:0 28px 0 32px;font-weight:600;font-size:15px;letter-spacing:.02em}}
.status i{{display:inline-block;margin-left:5px;vertical-align:middle}}
.chip{{padding:8px 15px;border-radius:99px;font-size:13px;font-weight:500;letter-spacing:.06em;white-space:nowrap;border:1.5px solid rgba(30,25,20,.14)}}
.chip.on{{background:{TI};color:{CR};border-color:{TI}}}
.item{{display:flex;gap:13px;padding:12px;background:#fff;border-radius:18px;box-shadow:0 1px 0 rgba(30,25,20,.06),0 8px 22px -14px rgba(30,25,20,.35);margin-bottom:11px;align-items:center}}
.item .ft{{width:84px;height:84px;border-radius:13px;object-fit:cover;flex:none}}
.item b{{font-weight:600;font-size:16px;display:block;letter-spacing:.01em}}
.item p{{font-size:12px;font-weight:300;line-height:1.35;color:rgba(30,25,20,.62);margin:3px 0 7px}}
.preco{{font-family:'Alfa Slab One';font-size:16px;color:{TO}}} .preco small{{font-family:Oswald;font-weight:500;font-size:10px;margin-right:3px;vertical-align:3px}}
.mais{{width:34px;height:34px;border-radius:11px;background:{TO};color:{CR};display:grid;place-items:center;font-size:22px;font-weight:400;flex:none;align-self:flex-end}}
.tag{{display:inline-block;padding:3px 8px;border-radius:6px;font-size:9px;font-weight:600;letter-spacing:.16em;text-transform:uppercase}}
'''
def sinais(cor=TI):  # sinal, wi-fi, bateria
    return f'''<span><i style="width:17px;height:11px;background:linear-gradient(90deg,{cor} 0 3px,transparent 3px 5px,{cor} 5px 8px,transparent 8px 10px,{cor} 10px 13px,transparent 13px 15px,{cor} 15px);clip-path:polygon(0 100%,100% 0,100% 100%)"></i>
<i style="width:15px;height:11px;border-radius:15px 15px 0 0;background:radial-gradient(circle at 50% 100%,{cor} 0 2.5px,transparent 3px 5px,{cor} 5.5px 7.5px,transparent 8px 10px,{cor} 10.5px 13px,transparent 13.5px);clip-path:polygon(50% 100%,0 15%,100% 15%)"></i>
<i style="width:25px;height:12px;border:1.5px solid {cor};border-radius:4px;padding:1.5px;opacity:.95"><i style="display:block;width:75%;height:100%;background:{cor};border-radius:1.5px;margin:0"></i></i></span>'''
def status(cor=TI): return f'<div class="status" style="color:{cor}"><span>18:47</span>{sinais(cor)}</div>'
def faixas(w, cor=MA): return f'<div style="width:{w}px">' + ''.join(f'<i style="display:block;height:{h}px;background:{cor};margin-top:{g}px"></i>' for h, g in ((2, 0), (3.5, 4), (5.5, 4))) + '</div>'
def sol_svg(r, base=TO, fx=MA):
    return f'''<svg width="{2*r}" height="{r}" viewBox="0 0 {2*r} {r}" style="display:block"><defs><clipPath id="s{r}"><circle cx="{r}" cy="{r}" r="{r}"/></clipPath>
<linearGradient id="g{r}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PO[2]}"/><stop offset=".55" stop-color="{PO[1]}"/><stop offset="1" stop-color="{PO[0]}"/></linearGradient></defs>
<circle cx="{r}" cy="{r}" r="{r}" fill="url(#g{r})"/><g clip-path="url(#s{r})">''' + ''.join(
        f'<rect x="0" y="{r*y}" width="{2*r}" height="{r*h}" fill="{fx}"/>' for y, h in ((.55, .03), (.68, .05), (.82, .075))) + '</g></svg>'

def doc(nome, corpo, w, h, bg=CR):
    p = os.path.join(T, nome + '.html')
    open(p, 'w', encoding='utf-8').write(f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}:root{{--w:{w}px;--h:{h}px}}</style></head>
<body data-w="{w}" data-h="{h}" style="background:{bg}">{corpo}</body></html>''')
    return p

ITENS = [  # foto, posição do recorte, nome, descrição, preço, tag
    ('isca', '28% 62%', 'Isca de Peixe', 'Tilápia empanada, molho tártaro da casa e limão', '42,90', ('MAIS PEDIDO', TO, CR)),
    ('mesa', '50% 55%', 'Tábua Mormaço', 'Bolinhos, pastéis e linguiça acebolada para 4', '79,90', ('PARA A GALERA', VE, CR)),
    ('balde', '50% 55%', 'Balde 6 Long Necks', 'Gelado no ponto, escolha a marca', '54,90', None),
    ('chope', '52% 60%', 'Chope Pilsen 500 ml', 'Tirado na hora, colarinho cremoso', '14,90', ('HAPPY HOUR', MA, TI)),
]
def item(f, pos, n, d, p, tag):
    t = f'<span class="tag" style="background:{tag[1]};color:{tag[2]};margin-bottom:5px">{tag[0]}</span>' if tag else ''
    return f'''<div class="item"><img class="ft" src="{U('fotos/'+f+'.jpg')}" style="object-position:{pos}">
<div style="flex:1;min-width:0">{t}<b>{n}</b><p>{d}</p><span class="preco"><small>R$</small>{p}</span></div><div class="mais">+</div></div>'''

# ------------------------------------------------------------------ TELA 1: cardápio
def tela_cardapio():
    corpo = f'''<div style="position:relative;height:844px;overflow:hidden">
<div style="background:{TI};color:{CR};padding-bottom:62px;position:relative;overflow:hidden">
 {status(CR)}
 <div class="ab" style="right:-60px;top:70px;opacity:.95">{sol_svg(120)}</div>
 <div style="display:flex;align-items:center;gap:12px;padding:8px 22px 0;position:relative">
  <img src="{U('logo_B_selo.png')}" style="width:58px">
  <div><div class="h" style="font-size:25px;letter-spacing:.01em">MORMAÇO</div><div class="k" style="font-size:9px;opacity:.75;margin-top:4px">Bar e Petiscaria</div></div>
 </div>
 <div style="padding:22px 22px 0;position:relative">
  <div style="display:flex;gap:8px;align-items:center"><i style="width:8px;height:8px;border-radius:9px;background:#3ED37A;box-shadow:0 0 0 4px rgba(62,211,122,.2)"></i><span style="font-size:13px;font-weight:500;letter-spacing:.04em">Aberto agora · até 00h</span></div>
  <div class="h" style="font-size:30px;line-height:1.02;margin-top:12px">O que vai ser<br>hoje, <span style="color:{MA}">mesa 07</span>?</div>
 </div>
</div>
<div style="margin:-40px 18px 0;position:relative;border-radius:20px;overflow:hidden;height:132px;box-shadow:0 18px 30px -16px rgba(0,0,0,.55)">
 <img src="{U('fotos/brinde.jpg')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 46%">
 <div class="ab" style="inset:0;background:linear-gradient(90deg,rgba(30,25,20,.92) 0,rgba(30,25,20,.55) 55%,rgba(30,25,20,0))"></div>
 <div class="ab" style="left:18px;top:18px;color:{CR}">
  <span class="tag" style="background:{MA};color:{TI}">17h às 20h</span>
  <div class="h" style="font-size:24px;margin-top:9px;line-height:1">HAPPY HOUR</div>
  <div style="font-size:14px;font-weight:400;margin-top:5px;opacity:.9">Chope em dobro de seg. a sex.</div>
 </div>
</div>
<div style="display:flex;gap:8px;padding:18px 18px 4px;overflow:hidden">
 <span class="chip on">Petiscos</span><span class="chip">Chopes</span><span class="chip">Porções</span><span class="chip">Drinks</span><span class="chip">Sem álcool</span>
</div>
<div style="display:flex;justify-content:space-between;align-items:baseline;padding:14px 20px 10px"><span class="h" style="font-size:18px">Mais pedidos</span><span style="font-size:12px;font-weight:500;color:{TO};letter-spacing:.06em">VER TODOS</span></div>
<div style="padding:0 16px">{''.join(item(*i) for i in ITENS[:3])}</div>
<div class="ab" style="left:14px;right:14px;bottom:26px;height:62px;border-radius:20px;background:{TO};color:{CR};display:flex;align-items:center;padding:0 10px 0 12px;box-shadow:0 16px 30px -12px rgba(200,64,42,.75)">
 <div style="width:40px;height:40px;border-radius:13px;background:rgba(0,0,0,.18);display:grid;place-items:center;font-family:'Alfa Slab One';font-size:17px">2</div>
 <div style="flex:1;margin-left:12px;font-weight:600;font-size:16px;letter-spacing:.06em">VER PEDIDO</div>
 <div class="h" style="font-size:18px;margin-right:10px"><small style="font-family:Oswald;font-size:11px;vertical-align:4px;margin-right:3px">R$</small>57,80</div>
</div></div>'''
    return doc('tela1_cardapio', corpo, 390, 844)

# ------------------------------------------------------------------ TELA 2: prato
def tela_prato():
    op = lambda n, d, on: f'''<div style="display:flex;align-items:center;gap:12px;padding:13px 0;border-top:1px solid rgba(30,25,20,.09)">
<i style="width:20px;height:20px;border-radius:20px;border:2px solid {TO if on else 'rgba(30,25,20,.3)'};display:grid;place-items:center">{f'<i style="width:10px;height:10px;border-radius:10px;background:{TO}"></i>' if on else ''}</i>
<span style="flex:1;font-size:15px;font-weight:{500 if on else 400}">{n}</span><span style="font-size:13px;color:rgba(30,25,20,.55)">{d}</span></div>'''
    corpo = f'''<div style="position:relative;height:844px;overflow:hidden">
<img class="ab" src="{U('fotos/isca.jpg')}" style="left:0;top:0;width:390px;height:400px;object-fit:cover;object-position:30% 62%">
<div class="ab" style="left:0;top:0;width:390px;height:140px;background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,0))"></div>
<div class="ab" style="left:0;top:0;width:390px">{status(CR)}</div>
<div class="ab" style="left:18px;top:56px;width:40px;height:40px;border-radius:40px;background:rgba(246,239,227,.92);display:grid;place-items:center;font-size:20px;font-weight:500">‹</div>
<div class="ab" style="right:18px;top:56px;width:40px;height:40px;border-radius:40px;background:rgba(246,239,227,.92);display:grid;place-items:center;font-size:17px;color:{TO}">♥</div>
<div class="ab" style="left:0;right:0;top:360px;bottom:0;background:{CR};border-radius:28px 28px 0 0;padding:26px 22px 0">
 <div style="display:flex;gap:6px"><span class="tag" style="background:{TO};color:{CR}">Mais pedido</span><span class="tag" style="background:rgba(30,25,20,.08)">Serve 2</span></div>
 <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-top:12px">
  <div class="h" style="font-size:30px;line-height:1">Isca de<br>Peixe</div>
  <div class="preco" style="font-size:26px;margin-top:4px"><small style="font-size:12px">R$</small>42,90</div>
 </div>
 <p style="font-size:14px;font-weight:300;line-height:1.45;color:rgba(30,25,20,.7);margin-top:12px">Tiras de tilápia empanadas na hora, sequinhas por fora e macias por dentro. Acompanha molho tártaro da casa e limão.</p>
 <div class="k" style="margin-top:20px;color:rgba(30,25,20,.55)">Escolha o molho</div>
 <div style="margin-top:6px">{op('Tártaro da casa', 'incluso', True)}{op('Maionese de alho', 'incluso', False)}{op('Pimenta da casa', '+ R$ 3,00', False)}</div>
</div>
<div class="ab" style="left:0;right:0;bottom:0;padding:14px 16px 30px;background:linear-gradient(rgba(246,239,227,0),{CR} 30%);display:flex;gap:10px;align-items:center">
 <div style="height:58px;border-radius:18px;background:#fff;display:flex;align-items:center;gap:16px;padding:0 16px;font-size:20px;font-weight:500;box-shadow:0 6px 16px -10px rgba(0,0,0,.4)"><span style="opacity:.45">–</span><span class="h" style="font-size:18px">1</span><span style="color:{TO}">+</span></div>
 <div style="flex:1;height:58px;border-radius:18px;background:{TO};color:{CR};display:flex;align-items:center;justify-content:space-between;padding:0 20px;font-weight:600;letter-spacing:.06em;font-size:15px;box-shadow:0 14px 26px -12px rgba(200,64,42,.8)"><span>ADICIONAR</span><span class="h" style="font-size:17px;letter-spacing:0">R$ 42,90</span></div>
</div></div>'''
    return doc('tela2_prato', corpo, 390, 844)

# ------------------------------------------------------------------ TELA 0: abertura (pôr do sol)
def tela_abertura():
    import redes as r
    y = 210  # 1080x2340 = proporção da tela do celular
    corpo = f"""{r.sol(540, 760 + y, 420, TO, MA, CR)}
<div class="ab" style="left:0;top:{756 + y}px;width:1080px;height:3px;background:{CR}"></div>
<div class="ab h" style="left:0;width:1080px;top:{880 + y}px;text-align:center;color:{CR};font-size:150px">Mormaço</div>
<div class="ab k" style="left:0;width:1080px;top:{1080 + y}px;text-align:center;color:{MA};font-size:44px;letter-spacing:.3em">Bar e Petiscaria</div>
<div class="ab k" style="left:0;width:1080px;top:{1520 + y}px;text-align:center;color:{CR};font-size:26px">{r.ARROBA}</div>"""
    p = os.path.join(T, 'tela0_abertura.html'); open(p, 'w', encoding='utf-8').write(r.doc(corpo, 1080, 2340, TI)); return p

# ------------------------------------------------------------------ mockups (tela verde -> tela)
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
OUT = os.path.join(R, '12 EXTRA · SITE E SISTEMA FUTURO')

def _persp(dst, src):
    A_, B_ = [], []
    for (x, y), (u, v) in zip(dst, src):
        A_ += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B_ += [u, v]
    return np.linalg.solve(np.array(A_, float), np.array(B_, float)).tolist()

def telas_verdes(bg):
    """Componentes verdes (maior primeiro): (máscara, cantos TL,TR,BR,BL)."""
    a = np.asarray(bg).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (g > 60) & (g > r + 28) & (g > b + 22)
    m = nd.binary_closing(nd.binary_opening(m, iterations=2), iterations=14); m = nd.binary_fill_holes(m)
    lab, n = nd.label(m); tam = nd.sum(m, lab, range(1, n + 1)); res = []
    for i in np.argsort(-tam)[:2]:
        if tam[i] < 2000: continue
        mi = lab == i + 1; ys, xs = np.where(mi); c = np.array([xs.mean(), ys.mean()])
        q = [np.array(p, float) for p in ((xs[np.argmin(xs + ys)], ys[np.argmin(xs + ys)]), (xs[np.argmax(xs - ys)], ys[np.argmax(xs - ys)]),
                                         (xs[np.argmax(xs + ys)], ys[np.argmax(xs + ys)]), (xs[np.argmin(xs - ys)], ys[np.argmin(xs - ys)]))]
        area = .5 * abs(sum(q[i][0] * q[i - 3][1] - q[i - 3][0] * q[i][1] for i in range(4)))
        if area < .8 * tam[i]:  # tela inclinada (celular deitado): caixa orientada pelos eixos principais
            P = np.stack([xs, ys], 1) - c; _, _, vt = np.linalg.svd(P[::7], full_matrices=False); u, v = vt[0], vt[1]
            if u[0] < 0: u = -u
            if v[1] < 0: v = -v
            pu, pv = P @ u, P @ v
            nu, nv = pu / np.ptp(pu), pv / np.ptp(pv); Q = np.stack([xs, ys], 1).astype(float)
            q = [Q[np.argmin(nu + nv)], Q[np.argmax(nu - nv)], Q[np.argmax(nu + nv)], Q[np.argmin(nu - nv)]]
        q = [c + (p - c) * 1.035 for p in q]  # cobre o arredondado dos cantos
        res.append((mi, q))
    return res

def encaixar(bg, mi, q, tela, girar=0, brilho=.92):
    t = Image.open(tela).convert('RGB')
    if girar: t = t.rotate(girar, expand=True)
    W, H = t.size; coef = _persp(q, [(0, 0), (W, 0), (W, H), (0, H)])
    w = t.transform(bg.size, Image.PERSPECTIVE, coef, Image.BICUBIC).filter(ImageFilter.GaussianBlur(.6))
    wa = np.asarray(w).astype(float) * brilho
    ys, xs = np.where(mi); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    gy = np.zeros(mi.shape); yy, xx = np.mgrid[0:mi.shape[0], 0:mi.shape[1]]
    gl = np.clip(1 - ((xx - x0) / (x1 - x0 + 1) + (yy - y0) / (y1 - y0 + 1)) * 1.4, 0, 1) * 22  # reflexo do vidro
    wa = np.clip(wa + gl[..., None], 0, 255)
    mm = np.asarray(Image.fromarray((nd.binary_dilation(mi, iterations=2) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))).astype(float)[..., None] / 255
    out = np.asarray(bg).astype(float) * (1 - mm) + wa * mm
    return Image.fromarray(out.astype('uint8'))

def mockups():
    os.makedirs(OUT, exist_ok=True); K = 2
    def base(n):
        im = Image.open(os.path.join(A, 'mock', n + '.png')).convert('RGB'); return im.resize((im.width * K, im.height * K), Image.LANCZOS)
    for cena, tela, nome in [('celular2', 'tela0_abertura', 'cardapio-digital-celular-0-abertura'), ('celular1', 'tela1_cardapio', 'cardapio-digital-celular-1'), ('celular2', 'tela2_prato', 'cardapio-digital-celular-2')]:
        b = base(cena); (mi, q), *_ = telas_verdes(b)
        encaixar(b, mi, q, os.path.join(T, tela + '.png')).save(os.path.join(OUT, f'mormaco-{nome}.jpg'), quality=93)
    for t in ('tela1_cardapio', 'tela2_prato'):
        Image.open(os.path.join(T, t + '.png')).convert('RGB').save(os.path.join(OUT, f'mormaco-tela-{t.split("_",1)[1]}.jpg'), quality=95)
    print('mockups ok')


# ------------------------------------------------------------------ capa do extra (1920x1080, PNG + PDF)
def capa():
    from textos import ASSINATURA
    cel = lambda t, rot, dy: f'''<div style="width:262px;height:566px;border-radius:42px;background:#0c0a08;padding:11px;box-shadow:0 40px 80px -30px rgba(0,0,0,.8),inset 0 0 0 2px #3a3530;transform:rotate({rot}deg) translateY({dy}px);flex:none">
<div style="width:100%;height:100%;border-radius:36px;overflow:hidden;position:relative"><img src="{Path(os.path.join(T, t + '.png')).as_uri()}" style="width:100%;height:100%;object-fit:cover;object-position:top">
<i style="position:absolute;left:50%;top:9px;width:76px;height:21px;margin-left:-38px;border-radius:20px;background:#0c0a08"></i></div></div>'''
    li = lambda t: f'<div style="display:flex;gap:16px;align-items:center;margin-top:16px"><i style="width:10px;height:10px;background:{MA};border-radius:10px;flex:none"></i><span style="font-size:23px;font-weight:300">{t}</span></div>'
    corpo = f'''<div style="position:relative;width:1920px;height:1080px;overflow:hidden;background:{TI};color:{CR}">
<div class="ab" style="right:-140px;bottom:-10px;opacity:.08">{sol_svg(620)}</div>
<div class="ab" style="left:120px;top:120px;width:760px">
 <div class="k" style="font-size:17px;color:{MA}">Extra · Próximo passo</div>
 <div class="h" style="font-size:96px;line-height:.98;margin-top:26px">Site / Sistema<br><span style="color:{MA}">futuro</span></div>
 <div style="margin-top:34px">{faixas(220)}</div>
 <p style="font-size:27px;font-weight:300;line-height:1.5;margin-top:36px;opacity:.9">Quando vocês quiserem um site com sistema integrado, com cardápio digital, pedidos pela mesa e plataforma de gestão financeira, este é o caminho. Aqui vai uma demonstração prévia do visual.</p>
 <div style="margin-top:26px">{li('Cardápio digital pelo QR Code da mesa')}{li('Pedido direto para a cozinha e conta na palma da mão')}{li('Gestão financeira, caixa e relatórios')}{li('Site com agenda, eventos e reservas')}</div>
</div>
<div class="ab" style="left:120px;bottom:70px;font-size:16px;letter-spacing:.16em;text-transform:uppercase;opacity:.55">Demonstração visual · pratos e valores ilustrativos · {ASSINATURA}</div>
<div class="ab" style="left:965px;top:250px;display:flex;gap:26px;align-items:flex-start">{cel('tela0_abertura', -4, 40)}{cel('tela1_cardapio', 0, 0)}{cel('tela2_prato', 4, 40)}</div>
</div>'''
    p = doc('capa_extra', corpo, 1920, 1080, TI); render(p, 'ambos', 1)
    import shutil
    from PIL import Image
    Image.open(p[:-5] + '.png').convert('RGB').save(os.path.join(OUT, '00 SITE E SISTEMA FUTURO · APRESENTAÇÃO.jpg'), quality=94)
    shutil.copy(p[:-5] + '.pdf', os.path.join(OUT, '00 SITE E SISTEMA FUTURO · APRESENTAÇÃO.pdf'))


def quadro():
    """Os 3 celulares lado a lado num quadro só."""
    from PIL import Image
    ims = [Image.open(os.path.join(OUT, f'mormaco-cardapio-digital-celular-{n}.jpg')) for n in ('0-abertura', '1', '2')]
    W, H = 1296, 1728; out = Image.new('RGB', (W * 3 + 160, H + 80), TI)
    for i, (im, cx) in enumerate(zip(ims, (.46, .40, .46))):
        s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x = int(min(max(im.width * cx - W / 2, 0), im.width - W)); y = (im.height - H) // 2
        out.paste(im.crop((x, y, x + W, y + H)), (40 + i * (W + 40), 40))
    out.save(os.path.join(OUT, 'mormaco-cardapio-digital-3-telas.jpg'), quality=92)


if __name__ == '__main__':
    import sys
    if 'so_mock' not in sys.argv:
        for f in (tela_abertura, tela_cardapio, tela_prato):
            p = f(); render(p, 'png', 1 if 'abertura' in p else 3)
    mockups(); quadro(); capa()
