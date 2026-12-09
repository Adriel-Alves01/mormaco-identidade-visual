# Recorta o tatu de camisa florida da imagem do cliente (sem redesenhar): tira o fundo creme e o sol.
import cv2, numpy as np
im = cv2.imread('original.jpg'); H, W = im.shape[:2]
Y = 1138                                     # topo da placa
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); h, s, v = [hsv[..., i].astype(int) for i in range(3)]
creme = (s < 45) & (v > 200)
m = np.zeros((H + 2, W + 2), np.uint8)
bg = np.zeros((H, W), bool)
for p in [(10, 10), (W - 10, 10), (10, 900), (W - 10, 900)]:
    m[:] = 0; cv2.floodFill(im.copy(), m, p, 0, (10, 10, 10), (10, 10, 10), flags=8 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
    bg |= m[1:-1, 1:-1] > 0
sol = (s > 150) & (v > 150) & ((h < 30) | (h > 170))
fora = bg | sol; fora[Y:] = True
cand = (~fora).astype(np.uint8)
cand = cv2.morphologyEx(cand, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
# o contorno escuro do sol encosta no tatu: separa com abertura grande e recupera a borda fina só perto do núcleo
nucleo = cv2.morphologyEx(cand, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))
n, cc, st, _ = cv2.connectedComponentsWithStats(nucleo, connectivity=4)
k = 1 + np.argmax(st[1:, 4]); masc = (cc == k).astype(np.uint8)
masc = cv2.dilate(masc, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))) & cand
# fecha buracos (flores, chope, espuma)
f = masc.copy(); mm = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(f, mm, (5, 5), 1); masc = masc | (1 - f)
np.save('_masc.npy', masc)
prev = im.copy(); prev[masc == 0] = (prev[masc == 0] * .25 + np.array([160, 40, 160]) * .75).astype(np.uint8)
cv2.imwrite('_prev.jpg', cv2.resize(prev[:1200], (1000, 600)))
print(masc.sum())
# saída: tatu recortado (RGBA), com halo creme como na logo principal
masc = cv2.morphologyEx(masc, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
al = (cv2.GaussianBlur(masc.astype(np.float32), (0, 0), 1) * 255).astype(np.uint8)
ys, xs = np.where(masc > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
rgba = cv2.merge([*cv2.split(im), al])[y0:y1, x0:x1]
cv2.imwrite('tatu_florido.png', rgba)
p = 40; r = cv2.copyMakeBorder(rgba, p, 0, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
hl = cv2.dilate((r[..., 3] > 128).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
o = np.zeros_like(r); o[hl > 0] = (227, 239, 246, 255)
a = r[..., 3:] / 255.; o[..., :3] = (r[..., :3] * a + o[..., :3] * (1 - a)).astype(np.uint8)
cv2.imwrite('tatu_florido_halo.png', o)
assert rgba.shape[0] > 900 and rgba.shape[1] > 1200
print('recorte', rgba.shape)
