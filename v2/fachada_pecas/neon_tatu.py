# Tatu para neon flex: pega o traço simplificado (tirado do esboço, sem redesenhar),
# reduz a uma linha central, corta rebarbas curtas e redesenha como "mangueira" de espessura única.
import cv2, numpy as np
from skimage.morphology import skeletonize
a = np.load('_led_simples.npy').astype(bool)
K = np.ones((3, 3), np.uint8)

def grau(sk):
    return cv2.filter2D(sk.astype(np.uint8), -1, K, borderType=cv2.BORDER_CONSTANT) - sk

def poda(sk, L):
    for _ in range(3):
        g = grau(sk) * sk
        junc = cv2.dilate(((g >= 3) & sk).astype(np.uint8), K).astype(bool)
        seg = sk & ~junc
        n, cc, st, _ = cv2.connectedComponentsWithStats(seg.astype(np.uint8), connectivity=8)
        ponta = (g == 1) & sk
        tem = np.bincount(cc[ponta], minlength=n) > 0
        curto = (st[:, 4] < L) & tem; curto[0] = False
        sk = sk & ~curto[cc]
        sk = skeletonize(sk)
    return sk

def neon(esp, L=60, minimo=250):
    m = cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 4) > .5          # tira o serrilhado antes do esqueleto
    sk = poda(skeletonize(m), L)
    n, cc, st, _ = cv2.connectedComponentsWithStats(sk.astype(np.uint8), connectivity=8)
    sk = (st[:, 4] >= minimo)[cc] & sk; sk[cc == 0] = False
    t = cv2.dilate(sk.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (esp, esp)))
    return (cv2.GaussianBlur(t.astype(np.float32), (0, 0), esp / 5) > .5).astype(np.uint8)

if __name__ == '__main__':
    t = neon(16)
    assert t.shape == a.shape and 0.01 < t.mean() < 0.2
    np.save('_neon16.npy', t)
    cv2.imwrite('_neon_ver.png', cv2.resize(255 - t * 255, (800, 800), interpolation=cv2.INTER_AREA))
    print('ok', t.mean())
