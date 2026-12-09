"""Mockups: aplica a marca nas cenas (assets/mock). python mockups.py [copo|camiseta|avental|cardapio|instagram|tudo]
Cores e logos vêm de cores.json / assets, então basta rodar de novo quando a cor final for escolhida."""
import os, sys, glob, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from marca import C, R
from mascaras import mascara

A = 'assets'; M = os.path.join(A, 'mock'); OUT = os.path.join(R, '09 MOCKUPS')
ALFA = os.path.join('fonts', 'AlfaSlabOne-Regular.ttf')
OSW = os.path.join(R, '07 FONTES E ESPECIFICAÇÕES', 'Fontes', 'Oswald', 'Oswald-SemiBold.ttf')
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
K = 2  # cenas trabalhadas em 2x
CORES_TECIDO = {'preta': '#1C1A18', 'branca': '#F3F0EA', 'verde': C['bandeira'], 'vermelha': C['tomate']}

def base(n):
    im = Image.open(os.path.join(M, n + '.png')).convert('RGB')
    return im.resize((im.width * K, im.height * K), Image.LANCZOS)
def logo(n, w):
    im = Image.open(os.path.join(A, n)).convert('RGBA')
    return im.resize((int(w * K), int(im.height * w * K / im.width)), Image.LANCZOS)

# ---------------------------------------------------------------- utilidades
def recolorir(im, m, cor):
    """Troca a cor do tecido mantendo dobras e textura (sombra relativa da foto)."""
    a = np.asarray(im).astype(float); L = a @ [.299, .587, .114]
    shade = L / np.median(L[m]); shade = np.clip(shade, .25, 1.8)
    alvo = hx(cor)
    k = .8 if alvo.mean() > 200 else 1.7  # realça dobras no tecido colorido
    novo = np.clip(alvo * (shade[..., None] ** k), 0, 255)
    mf = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))).astype(float)[..., None] / 255
    return Image.fromarray((a * (1 - mf) + novo * mf).astype('uint8')), shade

def estampar(bg, lg, cx, cy, shade=None, op=1.0):
    """Impressão sobre tecido/papel: a estampa herda as dobras da foto."""
    x, y = int(cx * K - lg.width / 2), int(cy * K - lg.height / 2)
    l = np.asarray(lg).astype(float) / 255; al = l[..., 3:] * op
    reg = np.asarray(bg.crop((x, y, x + lg.width, y + lg.height))).astype(float) / 255
    top = l[..., :3]
    if shade is not None:
        s = shade[y:y + lg.height, x:x + lg.width][..., None]; top = np.clip(top * s ** .7, 0, 1)
    out = reg * (1 - al) + top * al
    bg.paste(Image.fromarray((out * 255).astype('uint8')), (x, y)); return bg

def nome(w, cor_nome, cor_sub):
    """Assinatura tipográfica MORMAÇO / BAR E PETISCARIA, w em px da cena."""
    W = int(w * K); f = ImageFont.truetype(ALFA, 200); t = 'MORMAÇO'
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); s = W / d0.textlength(t, font=f); f = ImageFont.truetype(ALFA, int(200 * s))
    f2 = ImageFont.truetype(OSW, max(8, int(f.size * .3))); t2 = 'BAR  E  PETISCARIA'
    im = Image.new('RGBA', (W, int(f.size * 1.75)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((0, 0), t, font=f, fill=tuple(hx(cor_nome).astype(int)) + (255,))
    sp = f2.size * .55; tw = sum(d.textlength(c, font=f2) for c in t2) + sp * (len(t2) - 1); x = (W - tw) / 2
    for c in t2: d.text((x, f.size * 1.22), c, font=f2, fill=tuple(hx(cor_sub).astype(int)) + (255,)); x += d.textlength(c, font=f2) + sp
    return im

def mono_branco(n, w):
    """Versão uma cor para serigrafia branca no vidro: tinta vira branco, creme vira vidro."""
    lg = logo(n, w); a = np.asarray(lg).astype(float)
    L = a[..., :3] @ [.299, .587, .114] / 255
    al = a[..., 3] * np.clip((0.75 - L) / 0.5, 0, 1)
    out = np.dstack([np.full(L.shape, 250.), np.full(L.shape, 248.), np.full(L.shape, 242.), al])
    return Image.fromarray(out.astype('uint8'))

def curvar(lg, graus=58):
    """Enrola a arte num cilindro (copo): comprime e escurece nas laterais."""
    a = np.asarray(lg).astype(float); h, w = a.shape[:2]; t = np.radians(graus)
    s = np.linspace(-1, 1, w); u = np.arcsin(np.clip(s * np.sin(t), -1, 1)) / t
    src = np.clip(((u + 1) / 2 * (w - 1)).round().astype(int), 0, w - 1)
    out = a[:, src]; out[..., 3] *= np.clip(np.cos(np.arcsin(s * np.sin(t))) ** .6, 0, 1)
    return Image.fromarray(out.astype('uint8'))

def salvar(im, *partes):
    p = os.path.join(OUT, *partes); os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p, quality=92); return p

# ---------------------------------------------------------------- peças
def versoes_roupa(cena, tipo_mask, pos, pasta, prefixo):
    """pos: dict com centro/peito/nome -> (cx, cy, largura) nas coordenadas da cena original."""
    src = Image.open(os.path.join(M, cena + '.png')).convert('RGB')
    m = np.asarray(Image.fromarray((mascara(src, tipo_mask) * 255).astype('uint8')).resize((src.width * K, src.height * K))) > 127
    b = base(cena); n = 0
    for cor_nome, cor in CORES_TECIDO.items():
        im, sh = recolorir(b, m, cor); escuro = cor_nome != 'branca'
        cx, cy, w = pos['centro']; v = estampar(im.copy(), logo('logo_A_por_do_sol.png', w), cx, cy, sh)
        salvar(v, pasta, f'{prefixo}-{cor_nome}-logo-central.jpg')
        cx, cy, w = pos['peito']; v = estampar(im.copy(), logo('logo_B_selo.png', w), cx, cy, sh)
        salvar(v, pasta, f'{prefixo}-{cor_nome}-logo-peito.jpg')
        cx, cy, w = pos['nome']
        cn, cs = (C['creme'], C['manga'] if cor_nome in ('preta', 'verde') else C['creme']) if escuro else (C['tinta'], C['tomate'])
        v = estampar(im.copy(), nome(w, cn, cs), cx, cy, sh)
        salvar(v, pasta, f'{prefixo}-{cor_nome}-nome.jpg'); n += 3
    print(pasta, n)

def camisetas():
    versoes_roupa('camiseta1', 'claro', {'centro': (568, 340, 250), 'peito': (690, 235, 78), 'nome': (568, 300, 290)}, 'Camisetas', 'mormaco-camiseta')

def aventais():
    versoes_roupa('avental3', 'verde', {'centro': (450, 400, 200), 'peito': (508, 250, 66), 'nome': (450, 330, 210)}, 'Aventais', 'mormaco-avental')

def cardapios():
    src = Image.open(os.path.join(M, 'cardapio3.png')).convert('RGB')
    m = mascara(src, 'claro'); ys, xs = np.where(m)
    # cantos da capa: extremos de x+y e x-y
    pts = np.stack([xs, ys], 1); c = [pts[np.argmin(xs + ys)], pts[np.argmax(xs - ys)], pts[np.argmax(xs + ys)], pts[np.argmin(xs - ys)]]
    b = base('cardapio3'); a = np.asarray(b).astype(float); L = a @ [.299, .587, .114]
    mk = np.asarray(Image.fromarray((m * 255).astype('uint8')).resize(b.size)) > 127
    shade = np.clip(L / np.median(L[mk]), .3, 1.3)
    CW, CH = 700, 1000
    capas = [('creme', C['creme'], C['tinta']), ('verde', C['bandeira'], C['creme']), ('vermelha', C['tomate'], C['creme']),
             ('preta', '#1C1A18', C['creme']), ('amarela', C['manga'], C['tinta'])]
    for nomec, fundo, txt in capas:
        cap = Image.new('RGBA', (CW, CH), tuple(hx(fundo).astype(int)) + (255,)); d = ImageDraw.Draw(cap)
        d.rectangle([28, 28, CW - 28, CH - 28], outline=tuple(hx(txt).astype(int)) + (150,), width=3)
        lg = Image.open(os.path.join(A, 'logo_A_por_do_sol.png')).convert('RGBA'); lg = lg.resize((430, int(430 * lg.height / lg.width)), Image.LANCZOS)
        cap.alpha_composite(lg, ((CW - lg.width) // 2, 200))
        f = ImageFont.truetype(OSW, 40); t = 'C A R D Á P I O'
        d.text(((CW - d.textlength(t, font=f)) / 2, CH - 150), t, font=f, fill=tuple(hx(txt).astype(int)) + (255,))
        # perspectiva: capa -> quadrilátero detectado
        dst = [(p[0] * K, p[1] * K) for p in c]
        coef = _persp(dst, [(0, 0), (CW, 0), (CW, CH), (0, CH)])
        warp = cap.transform(b.size, Image.PERSPECTIVE, coef, Image.BICUBIC)
        w = np.asarray(warp).astype(float); al = w[..., 3:] / 255 * mk[..., None]
        top = np.clip(w[..., :3] * shade[..., None], 0, 255)
        out = a * (1 - al) + top * al
        salvar(Image.fromarray(out.astype('uint8')), 'Cardápios', f'mormaco-cardapio-capa-{nomec}.jpg')
    print('cardapios', len(capas))

def _persp(dst, src):
    """coeficientes para Image.transform (mapeia saída->entrada)."""
    A_, B_ = [], []
    for (x, y), (u, v) in zip(dst, src):
        A_ += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B_ += [u, v]
    return np.linalg.solve(np.array(A_, float), np.array(B_, float)).tolist()

def _no_vidro(b0, lg, cx, cy, op=1.0):
    """Cola a arte no vidro e devolve por cima as gotas/brilhos da foto (alta frequência)."""
    v = b0.copy(); x, y = int(cx * K - lg.width / 2), int(cy * K - lg.height / 2)
    v.paste(lg, (x, y), lg.split()[3].point(lambda p: int(p * op)))
    a = np.asarray(b0).astype(float); hp = a - np.asarray(b0.filter(ImageFilter.GaussianBlur(6))).astype(float)
    al = np.zeros(a.shape[:2]); al[y:y + lg.height, x:x + lg.width] = np.asarray(lg.split()[3]) / 255 * op
    out = np.asarray(v).astype(float) + hp * .9 * al[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype('uint8'))

def copos():
    b0 = base('copo3')
    salvar(_no_vidro(b0, curvar(mono_branco('logo_D_umacor.png', 250)), 447, 640), 'Copos', 'mormaco-copo-serigrafia-branca.jpg')
    salvar(_no_vidro(b0, curvar(logo('logo_A_por_do_sol.png', 230)), 447, 640, .97), 'Copos', 'mormaco-copo-colorido.jpg')
    print('copos 2')

def instagram():
    b = base('celular2'); a = np.asarray(b).astype(int)
    g = (a[..., 1] > 80) & (a[..., 1] > a[..., 0] + 40) & (a[..., 1] > a[..., 2] + 40)
    ys, xs = np.where(g); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    t = Image.open(glob.glob(os.path.join(R, '11 REDES SOCIAIS', 'Stories', 'Prévias', '*s02_happy_hour*'))[0]).convert('RGB')
    s = max((x1 - x0) / t.width, (y1 - y0) / t.height); t = t.resize((int(t.width * s) + 1, int(t.height * s) + 1), Image.LANCZOS)
    t = t.crop(((t.width - (x1 - x0)) // 2, 0, (t.width - (x1 - x0)) // 2 + (x1 - x0), y1 - y0))
    mm = Image.fromarray((g[y0:y1, x0:x1] * 255).astype('uint8')).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.5))
    b.paste(t, (x0, y0), mm); salvar(b, 'mormaco-instagram.jpg'); print('instagram')

if __name__ == '__main__':
    q = sys.argv[1] if len(sys.argv) > 1 else 'tudo'
    for n, f in [('copo', copos), ('camiseta', camisetas), ('avental', aventais), ('cardapio', cardapios), ('instagram', instagram)]:
        if q in (n, 'tudo'): f()
