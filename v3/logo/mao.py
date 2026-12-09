# Separa as garras da mão livre (a que pende embaixo do copo) para elas ficarem por cima da placa, apoiadas na borda.
# Cada dedo foi traçado à mão, rente ao contorno escuro, na ampliação _t_*.png. Entre os dedos fica só a cor da placa:
# nada da camisa nem da sombra entre os dedos passa para cima da placa. O desenho não muda.
import cv2, numpy as np
BORDA = .84   # altura (fração do desenho) onde fica a borda de cima da placa
# (x0, y0, zoom da ampliação), dedos em pixels da ampliação
GARRAS = {'calango1B': ((426, 810, 6), [
    [(272,40),(412,40),(414,100),(418,150),(425,200),(432,250),(432,290),(430,330),(432,380),(431,440),(426,488),(420,500),(414,494),(408,450),(394,400),(375,350),(355,300),(335,260),(318,220),(300,170),(285,120)],
    [(502,40),(638,40),(641,100),(648,150),(665,185),(684,220),(689,260),(690,290),(689,340),(679,400),(663,460),(648,512),(640,520),(632,498),(612,440),(597,380),(591,312),(562,282),(532,252),(517,200),(511,170),(506,120)]]),
          'calango_novo': ((830, 1590, 3), [
    [(262,40),(394,40),(399,117),(410,180),(425,230),(435,270),(439,320),(438,370),(432,420),(418,452),(410,458),(403,445),(392,415),(380,385),(360,348),(338,305),(322,270),(312,235),(295,200),(282,150),(272,100)],
    [(432,40),(656,40),(660,117),(672,200),(684,260),(688,330),(679,400),(654,458),(642,478),(631,488),(620,474),(606,425),(591,375),(582,320),(566,280),(542,258),(540,235),(510,200),(478,160),(452,117)]])}
def mao(M):
    o = cv2.imread(M + '_halo.png', -1); H, W = o.shape[:2]
    (x0, y0, z), dedos = GARRAS[M]
    m = np.zeros((H, W), np.uint8); livre = np.zeros((H, W), bool)
    for i, d in enumerate(dedos):
        p = np.zeros((H, W), np.uint8)
        cv2.fillPoly(p, [(np.array([(x0 + x / z, y0 + y / z) for x, y in d]) * 8).astype(np.int32)], 255, cv2.LINE_AA, shift=3)
        m = np.maximum(m, p)
        if M == 'calango1B' and i == 0: livre |= p > 0   # dedo esquerdo da pintura já sai limpo; o filtro de cor comeria a pele
    # dentro do traçado, tira o que ainda for camisa (vermelho/laranja saturado); a pele e as unhas têm pouca saturação ou são verdes
    hsv = cv2.cvtColor(o[..., :3], cv2.COLOR_BGR2HSV); h, sa = hsv[..., 0].astype(int), hsv[..., 1].astype(int)
    camisa = ((h < 18) | (h > 168)) & (sa > 95) & (hsv[..., 2] > 70)
    if M == 'calango1B': camisa = ((h < 15) | (h > 168)) & (sa > 90) & (hsv[..., 2] > 95)   # pintura: a pele é cáqui (matiz ~24); o hachurado da camisa é laranja/marrom
    else: camisa |= (sa < 60) & (hsv[..., 2] > 200)                    # ilustrada: o creme das flores colado na ponta das unhas
    if M != 'calango1B': camisa = cv2.dilate(camisa.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    m[camisa & ~livre] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, cc, st, _ = cv2.connectedComponentsWithStats((m > 0).astype(np.uint8), connectivity=8)
    m[~np.isin(cc, [k for k in range(1, n) if st[k, 4] > 300])] = 0   # só os dedos, sem farelo
    f = (m > 0).astype(np.uint8); cv2.floodFill(f, None, (0, 0), 2); m[f == 0] = 255   # fecha furinhos dentro dos dedos
    yb = int(H * BORDA); m[:yb - int(H * .012)] = 0           # acima da placa nada muda (só cobre o filete da borda)
    out = np.zeros_like(o); out[..., :3] = o[..., :3]; out[..., 3] = m
    cv2.imwrite(M + '_mao.png', out)
    sh = np.zeros((H, W), np.float32); sh[yb:] = cv2.warpAffine(m.astype(np.float32), np.float32([[1, 0, W * .004], [0, 1, H * .008]]), (W, H))[yb:]
    sh = cv2.GaussianBlur(sh, (0, 0), W * .004) * .45
    so = np.zeros_like(o); so[..., :3] = (20, 25, 30); so[..., 3] = np.clip(sh, 0, 255).astype(np.uint8)
    cv2.imwrite(M + '_sombra.png', so)
    assert (m > 128).sum() > 0.0005 * H * W
if __name__ == '__main__':
    for M in GARRAS: mao(M)
