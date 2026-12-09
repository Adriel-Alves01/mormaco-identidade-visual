"""Grafismos (coqueiro, folha, sol, copo) em vetor + estampa. Cores vêm de ../cores.json."""
import json, os, sys, numpy as np, vtracer, cv2
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(__file__)); import vetor
B = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(os.path.join(B, '..', 'cores.json'), encoding='utf-8'))
TI, CR, MA, TO, VE = C['tinta'], C['creme'], C['manga'], C['tomate'], C['bandeira']
O = os.path.join(B, '..', 'MORMAÇO · IDENTIDADE VISUAL', '08 GRAFISMOS E ESTAMPA') + '/'
T = os.path.join(B, '_tmp'); os.makedirs(T, exist_ok=True)
src = cv2.imread(os.path.join(B, 'elementos_4k.png')); H, W = src.shape[:2]
NOMES = ['coqueiro', 'folha', 'sol', 'copo']
def trace(mask, name):
    p = os.path.join(T, name + '.png'); Image.fromarray(np.where(mask, 0, 255).astype(np.uint8)).save(p)
    c = vtracer.Config.bw(); c.filter_speckle = 6; c.corner_threshold = 60; c.path_precision = 2
    c.convert_file(p, p[:-4] + '.svg'); return vetor.paths(p[:-4] + '.svg')
EL = {}
for k, (r, c) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
    q = src[r*H//2:(r+1)*H//2, c*W//2:(c+1)*W//2]
    g = cv2.cvtColor(q, cv2.COLOR_BGR2GRAY); sat = cv2.cvtColor(q, cv2.COLOR_BGR2HSV)[..., 1]
    ink = g < 115
    fill = (sat > 70) & ~ink
    sil = ndi.binary_fill_holes(ndi.binary_dilation(ink | fill, iterations=22))
    ys, xs = np.where(sil); p = 30
    y0, y1, x0, x1 = ys.min()-p, ys.max()+p, xs.min()-p, xs.max()+p
    cr = lambda m: m[y0:y1, x0:x1]
    n = NOMES[k]; EL[n] = dict(ink=trace(cr(ink), n+'_ink'), fill=trace(cr(fill), n+'_fill') if cr(fill).sum() > 500 else [],
                               sil=trace(cr(sil), n+'_sil'), W=x1-x0, H=y1-y0, m=(cr(ink), cr(fill), cr(sil)))
def variantes(n):
    e = EL[n]
    return {'tinta': [(e['ink'], TI)], 'creme': [(e['ink'], CR)],
            'colorido': [(e['sil'], CR), (e['fill'], MA), (e['ink'], TI)] if e['fill'] else [(e['sil'], CR), (e['ink'], TI)]}
def png(svgp, out, w, h):
    os.system(f'bash "{B}/rsvg.sh" "{svgp}" "{out}" {w} {h} transparent >/dev/null 2>&1')
if __name__ == '__main__':
    os.makedirs(O + 'Elementos', exist_ok=True)
    for n in NOMES:
        e = EL[n]
        for v, L in variantes(n).items():
            vetor.todos(O + f'Elementos/mormaco-{n}-{v}', L, e['W'], e['H'])
            hx = lambda c: [int(c[k:k+2], 16) for k in (1, 3, 5)]
            ink, fill, sil = e['m']; im = np.zeros(ink.shape + (4,), np.uint8)
            for msk, col in ([(ink, TI)] if v == 'tinta' else [(ink, CR)] if v == 'creme' else [(sil, CR), (fill, MA), (ink, TI)]):
                im[msk, :3] = hx(col); im[msk, 3] = 255
            Image.fromarray(im).save(O + f'Elementos/mormaco-{n}-{v}.png', optimize=True)
    json.dump({n: dict(W=int(EL[n]['W']), H=int(EL[n]['H'])) for n in NOMES}, open(os.path.join(T, 'dims.json'), 'w'))
    print('ok', {n: (EL[n]['W'], EL[n]['H'], len(EL[n]['ink']), len(EL[n]['fill'])) for n in NOMES})
