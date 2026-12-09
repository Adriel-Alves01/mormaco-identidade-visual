"""Estampa contínua (tile que emenda nos 4 lados) com os grafismos. python estampa.py"""
import json, os, math, sys
sys.path.insert(0, os.path.dirname(__file__)); import vetor, pymupdf
from grafismos import EL, NOMES, C, O, TI, CR, MA, TO, VE
T = 2400                     # lado do módulo
S = 500                      # tamanho de cada elemento
CW = {  # nome: (fundo, traço, preenchimento sol/copo)
    'creme': (CR, TI, MA), 'verde': (VE, CR, None), 'vermelho': (TO, CR, None), 'tinta': (TI, MA, None)}
pos = []
n = 4; g = T / n
for j in range(n):
    for i in range(n):
        x = i * g + g / 2 + (g / 2 if j % 2 else 0); y = j * g + g / 2
        el = NOMES[(i + j) % 4]; rot = [-16, 10, -7, 14, -11, 5, 18, -4][(i * 3 + j * 5) % 8]
        sc = [1.0, 0.82, 0.92][(i + 2 * j) % 3]; fl = (i * j + j) % 2 and el in ('coqueiro', 'folha')
        pos.append((x % T, y + [0, 40, -30, 25][(i + j * 2) % 4], el, rot, sc, fl))
def tf(el, x, y, rot, sc=1, fl=False):
    e = EL[el]; k = S * sc / max(e['W'], e['H']); r = math.radians(rot); c, s_ = math.cos(r) * k, math.sin(r) * k
    cx, cy = e['W'] / 2, e['H'] / 2; f = -1 if fl else 1
    a, b, cc, d = c * f, s_ * f, -s_, c
    return (a, b, cc, d, x - (a * cx + cc * cy), y - (b * cx + d * cy))
os.makedirs(O + 'Estampa', exist_ok=True)
for nome, (bg, linha, fill) in CW.items():
    L = []
    for x, y, el, rot, sc, fl in pos:
        for dx in (-T, 0, T):
            for dy in (-T, 0, T):
                X, Y = x + dx, y + dy
                if -S < X < T + S and -S < Y < T + S:
                    m = tf(el, X, Y, rot, sc, fl); e = EL[el]
                    if fill and e['fill']: L += [(e['sil'], bg, m), (e['fill'], fill, m)]
                    L.append((e['ink'], linha, m))
    base = O + f'Estampa/mormaco-estampa-{nome}'
    vetor.todos(base, L, T, T, bg=bg)
    pix = pymupdf.open(base + '.pdf')[0].get_pixmap(matrix=pymupdf.Matrix(2000 / T, 2000 / T)); pix.save(base + '-modulo.png')
    # amostra 3x3 para ver a emenda
    from PIL import Image
    t = Image.open(base + '-modulo.png'); a = Image.new('RGB', (t.width * 3, t.height * 3))
    for i in range(3):
        for j in range(3): a.paste(t, (i * t.width, j * t.height))
    a.resize((3000, 3000)).save(base + '-amostra.jpg', quality=90)
print('ok')
