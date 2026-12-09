# Recorta o calango 1B do fundo branco (o desenho não muda) e faz a versão com halo creme.
import cv2, numpy as np
im = cv2.imread('../pintura/calango_esboco1_pintura_B.png'); H, W = im.shape[:2]
branco = (im.min(2) > 228) & (im.max(2).astype(int) - im.min(2) < 22)
n, cc, st, _ = cv2.connectedComponentsWithStats(branco.astype(np.uint8), connectivity=4)
bordas = set(cc[0]) | set(cc[-1]) | set(cc[:, 0]) | set(cc[:, -1])
fundo = np.isin(cc, [k for k in bordas if k]) 
# bolsões brancos fechados (entre braço, rabo e camisa) também são fundo, menos a espuma do chope
fundo |= np.isin(cc, [k for k in range(1, n) if st[k, 4] > 1500 and not (500 <= st[k, 0] <= 680 and 470 <= st[k, 1] <= 560)])
m = (~fundo).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, cc, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8); m = (cc == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
al = (cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8) * 255).astype(np.uint8)
ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
rgba = cv2.merge([*cv2.split(im), al])[y0:y1, x0:x1]
cv2.imwrite('calango1B.png', rgba)
p = 30; r = cv2.copyMakeBorder(rgba, p, 0, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
hl = cv2.dilate((r[..., 3] > 128).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
o = np.zeros_like(r); o[hl > 0] = (227, 239, 246, 255)
a = r[..., 3:] / 255.; o[..., :3] = (r[..., :3] * a + o[..., :3] * (1 - a)).astype(np.uint8)
cv2.imwrite('calango1B_halo.png', o)
b = np.full(o.shape[:2] + (3,), (60, 120, 40), np.uint8); a2 = o[..., 3:] / 255.
cv2.imwrite('_h.jpg', cv2.resize((o[..., :3] * a2 + b * (1 - a2)).astype(np.uint8), None, fx=.6, fy=.6))
assert rgba.shape[0] > 800
print(rgba.shape, [ (k,st[k,:5].tolist()) for k in []])
