import numpy as np
from PIL import Image
from scipy import ndimage as nd
def maior(m):
    lab, n = nd.label(m); 
    if n == 0: return m
    s = nd.sum(m, lab, range(1, n + 1)); return nd.binary_fill_holes(lab == (np.argmax(s) + 1))
def mascara(im, tipo):
    a = np.asarray(im.convert('RGB')).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(-1), a.min(-1); sat = (mx - mn) / (mx + 1)
    if tipo == 'claro': m = (sat < .3) & (mx > 70)
    else: m = (g > r + 4) & (g >= b - 12) & (sat > .1) & (mx > 18)
    m = nd.binary_opening(m, iterations=2); m = maior(m); m = nd.binary_closing(m, iterations=10 if tipo == 'claro' else 3)
    m = nd.binary_fill_holes(m)
    if tipo == 'claro': m = nd.binary_dilation(m, iterations=4)  # pega a borda/avesso da costura
    if tipo == 'claro': m = m | np.roll(m, 9, axis=0)  # barra dobrada embaixo
    if tipo == 'verde':  # sombra na lateral: preenche cada linha do peito para baixo
        for y in range(int(m.shape[0] * .19), m.shape[0]):
            xs = np.where(m[y])[0]
            if len(xs): m[y, xs.min():xs.max() + 1] = True
        from PIL import ImageDraw
        poly = Image.new('L', (m.shape[1], m.shape[0]), 0)
        ImageDraw.Draw(poly).polygon([(270, 560), (228, 945), (420, 945), (420, 560)], fill=1)  # borda esquerda na sombra (avental3)
        m |= np.asarray(poly).astype(bool)
    return m
if __name__ == '__main__':
    for n, t in [('camiseta1', 'claro'), ('avental3', 'verde'), ('cardapio3', 'claro')]:
        im = Image.open(f'assets/mock/{n}.png'); m = mascara(im, t)
        ys, xs = np.where(m); print(n, xs.min(), xs.max(), ys.min(), ys.max())
        Image.fromarray((m * 255).astype('uint8')).save(f'C:/Users/Wal/AppData/Local/Temp/claude/f147eab4ab517022/90bfa736-d69b-446b-8667-49f0ffaa18fe/scratchpad/m_{n}.png')
