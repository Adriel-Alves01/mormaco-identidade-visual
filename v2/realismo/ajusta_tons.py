# Ajusta o realista 1: casco mais claro e suave, pele num tom próprio (quente, sem puxar pro verde),
# sem pontos brancos na cara. O traço preto e a luz/sombra da pintura são mantidos.
import cv2, numpy as np

src = cv2.imread('tatu2_realista_1.png')
cor = cv2.imread('../tatu2_cor.png', cv2.IMREAD_UNCHANGED)
ink = cv2.imread('../esboco_v2.jpg', 0) < 128
bgr = lambda h: np.array([int(h[i:i+2], 16) for i in (5, 3, 1)], np.uint8)
lab_of = lambda h: cv2.cvtColor(bgr(h)[None, None], cv2.COLOR_BGR2LAB)[0, 0].astype(float)
regiao = lambda h: (cor[..., :3] == bgr(h)).all(2) & (cor[..., 3] > 0) & ~ink

CASCO, PELE = regiao('#B4532E'), regiao('#E6B67F')
# a borda entre a cor e o traço (antialias) também entra, senão sobra um filete claro/amarelado
_k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
_resto = ~ink & ~(cor[..., 3] == 0) & ~CASCO & ~PELE
_outras = np.zeros_like(CASCO)
for h in ('#EED9A4', '#C8402A', '#E39482', '#F8E2A2', '#FFF8EC', '#EAF1EE', '#F2AE1C'):
    _outras |= regiao(h)
_livre = ~ink & ~_outras
PELE = PELE | (cv2.dilate(PELE.astype(np.uint8), _k).astype(bool) & _livre & ~CASCO)
CASCO = CASCO | (cv2.dilate(CASCO.astype(np.uint8), _k).astype(bool) & _livre & ~PELE)
lab = cv2.cvtColor(src, cv2.COLOR_BGR2LAB).astype(float)

def tingir(lab, m, alvo, contraste, var_cor, teto=255):
    """Leva a área m para o tom alvo, mantendo a luz e a sombra da pintura."""
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    t = lab_of(alvo)
    Lm = np.median(L[m])
    L2 = np.clip(t[0] + (L[m] - Lm) * contraste, 0, teto)
    a2 = t[1] + (a[m] - a[m].mean()) * var_cor
    b2 = t[2] + (b[m] - b[m].mean()) * var_cor
    out = lab.copy(); out[..., 0][m], out[..., 1][m], out[..., 2][m] = L2, a2, b2
    return out

def pele_limpa(lab, alvo):
    # pontos brancos: a luz da pele é suavizada (mediana) antes de tingir
    L = lab[..., 0].astype(np.uint8)
    Ls = cv2.medianBlur(L, 7).astype(float)
    claro = PELE & (lab[..., 0] > Ls + 18)          # só os pontinhos que saltam
    lab = lab.copy(); lab[..., 0][claro] = Ls[claro]
    return tingir(lab, PELE, alvo, contraste=0.55, var_cor=0.15, teto=lab_of(alvo)[0] + 22)

pele = '#F1C69F'   # bege rosado quente, diferente do casco
for nome, casco in (('A', '#D8956B'), ('B', '#E3A981'), ('C', '#CC8560')):
    l = tingir(lab, CASCO, casco, contraste=0.6, var_cor=0.4)
    l = pele_limpa(l, pele)
    out = cv2.cvtColor(np.clip(l, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    out[ink] = src[ink]                     # traço original intacto
    cv2.imwrite(f'tatu2_realista_1{nome}.png', out)
    t = cv2.imread('tatu2_realista_1_transp.png', cv2.IMREAD_UNCHANGED)
    cv2.imwrite(f'tatu2_realista_1{nome}_transp.png', cv2.merge([*cv2.split(out), t[..., 3]]))

if __name__ == '__main__':
    # checagem: a pele não pode puxar pro verde (a* acima do neutro) e o traço não muda
    o = cv2.imread('tatu2_realista_1A.png')
    lb = cv2.cvtColor(o, cv2.COLOR_BGR2LAB)[PELE].astype(float)
    assert lb[:, 1].mean() > 135, lb[:, 1].mean()
    assert (o[ink] == src[ink]).all()
    print('ok pele a*=%.1f b*=%.1f' % (lb[:, 1].mean(), lb[:, 2].mean()))
