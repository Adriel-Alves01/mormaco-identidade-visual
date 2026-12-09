# Camisa florida no tatu realista 1A: vermelho com flores amarelas e folhas verdes,
# sombreado pela luz da pintura. O traço preto original fica por cima, intacto.
import cv2, numpy as np
src = cv2.imread('tatu2_realista_1A.png')
tr = cv2.imread('tatu2_realista_1A_transp.png', -1)
ink = cv2.imread('../esboco_v2.jpg', 0) < 128
m = (cv2.imread('_mask_camisa2.png', 0) > 0) & ~ink
m = m & (tr[..., 3] > 0)
bgr = lambda h: tuple(int(h[i:i+2], 16) for i in (5, 3, 1))
H, W = ink.shape
pad = np.zeros((H, W, 3), np.uint8); pad[:] = bgr('#C8402A')
rng = np.random.default_rng(7)
for _ in range(260):                                   # folhas
    x, y = rng.integers(0, W), rng.integers(0, H); a = rng.integers(0, 180)
    cv2.ellipse(pad, (int(x), int(y)), (34, 13), int(a), 0, 360, bgr('#2E8B57'), -1, cv2.LINE_AA)
for _ in range(170):                                   # flores de 5 pétalas
    x, y = int(rng.integers(0, W)), int(rng.integers(0, H)); r = int(rng.integers(30, 44)); a0 = rng.uniform(0, 72)
    cor = bgr('#F5C230') if rng.random() < .75 else bgr('#FFF1D0')
    for k in range(5):
        t = np.deg2rad(a0 + 72 * k)
        cv2.ellipse(pad, (int(x + r * .6 * np.cos(t)), int(y + r * .6 * np.sin(t))), (r // 2 + 3, r // 3 + 2), int(np.rad2deg(t)), 0, 360, cor, -1, cv2.LINE_AA)
    cv2.circle(pad, (x, y), r // 4, bgr('#E0782A'), -1, cv2.LINE_AA)
L = cv2.cvtColor(src, cv2.COLOR_BGR2LAB)[..., 0].astype(float)
L = cv2.GaussianBlur(L, (0, 0), 3)
luz = np.clip(1 + (L - np.median(L[m])) / 255 * 0.9, .62, 1.18)[..., None]
out = src.copy()
out[m] = np.clip(pad.astype(float) * luz, 0, 255).astype(np.uint8)[m]
out[ink] = src[ink]
cv2.imwrite('tatu2_camisa.png', out)
cv2.imwrite('tatu2_camisa_transp.png', cv2.merge([*cv2.split(out), tr[..., 3]]))
assert (out[ink] == src[ink]).all()   # traço intacto
cv2.imwrite('_camisa_prev.png', cv2.resize(out, (800, 800), interpolation=cv2.INTER_AREA))
