# Desenho traço por traço: o esboço vira uma lista de traços (esqueleto quebrado nas junções),
# percorridos por UMA caneta: contornos grossos primeiro, depois hachuras pelo vizinho mais próximo.
# Saída: assets/esboco_ordem.png (R,G = momento 16 bits; B = opacidade da tinta) e assets/esboco_ponta.json.
import numpy as np, cv2, json
from PIL import Image
from scipy import ndimage
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize
N = 1000
g = np.array(Image.open('../../esboco_v2.jpg').convert('L').resize((N, N), Image.LANCZOS)).astype(np.float32)
dark = np.clip((235 - g) / 185, 0, 1)
ink = dark > 0.08
esq = skeletonize(ink)
larg = ndimage.distance_transform_edt(ink)
viz = ndimage.convolve(esq.astype(np.uint8), np.ones((3, 3), np.uint8), mode='constant') - 1
ramos = esq & (viz <= 2)                       # tira as junções
n, lab = cv2.connectedComponents(ramos.astype(np.uint8), connectivity=8)
ys, xs = np.where(lab > 0); ls = lab[ys, xs]
ix = np.argsort(ls, kind='stable'); ys, xs, ls = ys[ix], xs[ix], ls[ix]
cortes = np.flatnonzero(np.diff(ls)) + 1
tracos = []
for py, px in zip(np.split(ys, cortes), np.split(xs, cortes)):
    if len(py) < 2:
        tracos.append(np.array([[py[0], px[0]]])); continue
    # ordena os pixels do ramo andando a partir de uma ponta
    pts = {(a, b) for a, b in zip(py, px)}
    def nb(p): return [(p[0] + dy, p[1] + dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx) and (p[0] + dy, p[1] + dx) in pts]
    ponta = next((p for p in pts if len(nb(p)) <= 1), next(iter(pts)))
    cam, vis, p = [ponta], {ponta}, ponta
    while True:
        nx = [q for q in nb(p) if q not in vis]
        if not nx: break
        p = nx[0]; cam.append(p); vis.add(p)
    resto = [q for q in pts if q not in vis]
    tracos.append(np.array(cam + resto))
L = np.array([len(t) for t in tracos])
W = np.array([larg[t[:, 0], t[:, 1]].mean() for t in tracos])
grosso = (L >= 30) & (W >= 1.8)
print('traços', len(tracos), 'contornos', grosso.sum())
def tour(ids, ini):
    ids = list(ids); ini = np.array(ini, float)
    ends = np.array([[tracos[i][0], tracos[i][-1]] for i in ids], float).reshape(-1, 2)
    tree = cKDTree(ends); feito = np.zeros(len(ids), bool); seq = []
    pos = ini
    for _ in range(len(ids)):
        k = 16
        while True:
            d, j = tree.query(pos, k=min(k, len(ends)))
            j = np.atleast_1d(j); ok = [q for q in j if not feito[q // 2]]
            if ok: q = ok[0]; break
            if k >= len(ends):
                q = None; break
            k *= 4
        f = q // 2; feito[f] = True
        t = tracos[ids[f]] if q % 2 == 0 else tracos[ids[f]][::-1]
        seq.append(t); pos = t[-1].astype(float)
    return seq
seq1 = tour(np.flatnonzero(grosso), (100, 400))
seq2 = tour(np.flatnonzero(~grosso), seq1[-1][-1])
# tempo: contornos 40% do desenho, hachuras 60%; cada traço custa seu comprimento + levantar a caneta
def tempos(seq, t0, t1):
    custo = np.array([len(t) + 4 for t in seq], float); c = np.concatenate([[0], np.cumsum(custo)]) / custo.sum()
    return [(t0 + (t1 - t0) * c[i], t0 + (t1 - t0) * (c[i] + len(t) / custo.sum())) for i, t in enumerate(seq)]
ordem_esq = np.full((N, N), np.inf)
pontos = []
for seq, (a, b) in ((seq1, (0, .4)), (seq2, (.4, 1))):
    for t, (s0, s1) in zip(seq, tempos(seq, a, b)):
        tt = np.linspace(s0, s1, len(t))
        ordem_esq[t[:, 0], t[:, 1]] = tt
        pontos += [(s, int(x), int(y)) for s, (y, x) in zip(tt, t)]
# junções e espessura da tinta herdam o momento do esqueleto mais próximo
_, (iy, ix2) = ndimage.distance_transform_edt(~np.isfinite(ordem_esq), return_indices=True)
order = ordem_esq[iy, ix2]; order[~ink] = np.inf
pontos.sort()
ps = np.array([p[0] for p in pontos]); pxy = np.array([[p[1], p[2]] for p in pontos])
S = 481; tip = []
for s in np.linspace(0, 1, S):
    j = min(np.searchsorted(ps, s), len(ps) - 1); tip.append(pxy[j].tolist())
o16 = np.where(np.isfinite(order), np.round(np.clip(order, 0, 1) * 65000), 65535).astype(np.uint32)
Image.fromarray(np.dstack([(o16 >> 8).astype(np.uint8), (o16 & 255).astype(np.uint8), np.round(dark * 255).astype(np.uint8)])).save('../assets/esboco_ordem.png')
json.dump(tip, open('../assets/esboco_ponta.json', 'w'))
pv = np.hstack([np.where(order <= s, 255 - dark * 255, 255).astype(np.uint8) for s in (.1, .25, .4, .6, .8)])
Image.fromarray(pv).resize((2000, 400)).save('_prev_ordem.png')
