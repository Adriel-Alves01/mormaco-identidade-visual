# Recorta o esboço 1 e o calango novo do cliente (fundo branco) e faz a versão com halo creme. O desenho não muda.
import cv2, numpy as np
def recorta(src, nome, fecha, halo):
    im = cv2.imread(src); H, W = im.shape[:2]
    branco = (im.min(2) > 225) & (im.max(2).astype(int) - im.min(2) < 25)
    tinta = cv2.morphologyEx((~branco).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (fecha, fecha)))
    livre = (1 - tinta).astype(np.uint8)
    n, cc = cv2.connectedComponents(livre, connectivity=4)
    bordas = set(cc[0]) | set(cc[-1]) | set(cc[:, 0]) | set(cc[:, -1])
    m = (~np.isin(cc, [k for k in bordas if k])).astype(np.uint8)
    n, cc, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8); m = (cc == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    m = cv2.erode(m, np.ones((3, 3), np.uint8)) | (~branco & (m > 0))   # devolve o traço da borda que o fechamento engordou
    al = (cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8) * 255).astype(np.uint8)
    ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = cv2.merge([*cv2.split(im), al])[y0:y1, x0:x1]
    cv2.imwrite(nome + '.png', rgba)
    p = halo + 6; r = cv2.copyMakeBorder(rgba, p, 0, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    hl = cv2.dilate((r[..., 3] > 128).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (halo, halo)))
    o = np.zeros_like(r); o[hl > 0] = (227, 239, 246, 255)
    a = r[..., 3:] / 255.; o[..., :3] = (r[..., :3] * a + o[..., :3] * (1 - a)).astype(np.uint8)
    cv2.imwrite(nome + '_halo.png', o)
    b = np.full(o.shape[:2] + (3,), (60, 120, 40), np.uint8); a2 = o[..., 3:] / 255.
    cv2.imwrite('_' + nome + '.jpg', cv2.resize((o[..., :3] * a2 + b * (1 - a2)).astype(np.uint8), None, fx=600 / o.shape[1], fy=600 / o.shape[1]))
    assert rgba.shape[0] > H * .7, rgba.shape
    print(nome, rgba.shape)
recorta('../esbocos/esboco_calango_1.png', 'calango_esboco', 9, 25)   # traço do esboço: base da versão 1 cor
recorta('../novo/original.jpg', 'calango_novo', 9, 49)
