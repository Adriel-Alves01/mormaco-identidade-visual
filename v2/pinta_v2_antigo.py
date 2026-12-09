# Pinta o esboço V2 por baixo do traço (o traço preto não é alterado).
# Zonas = polígonos aproximados; cada área branca fechada pega a cor da zona que mais ocupa.
import cv2, numpy as np

src = cv2.imread('esboco_v2.jpg', cv2.IMREAD_GRAYSCALE)
ink = src < 128
H, W = src.shape
hx = lambda h: [int(h[i:i+2], 16) for i in (5, 3, 1)]

PELE, PELE2, CASCO, CASCO2 = '#E6B67F', '#DC8A45', '#B4532E', '#CC6A3A'
CHAPEU, FAIXA, CAMISA, ROSA = '#EED9A4', '#C8402A', '#C8402A', '#E39482'
UNHA = '#F8E2A2'
CREME, COPO, CHOPE = '#FFF8EC', '#EAF1EE', '#F2AE1C'

# (cor, polígono) — pintados em ordem; os de baixo sobrescrevem os de cima
Z = [
 (CHAPEU, [(280,820),(300,700),(420,600),(555,520),(560,390),(640,290),(760,235),(940,200),(1050,230),(1130,370),(1300,350),(1450,370),(1530,420),(1510,490),(1420,560),(1300,620),(1050,560),(900,560),(780,580),(720,620),(650,700),(600,800),(560,880),(480,940),(330,920)]),
 (FAIXA,  [(600,520),(760,460),(1000,370),(1130,365),(1140,405),(1000,425),(760,510),(600,565)]),
 (CASCO,  [(150,1300),(250,1050),(380,950),(560,940),(560,1500),(700,1560),(760,1840),(560,1850),(350,1770),(170,1620)]),
 (CASCO2, [(420,960),(600,920),(800,980),(900,1100),(950,1280),(860,1330),(720,1330),(640,1520),(520,1500),(420,1300)]),
 (CASCO2, [(560,700),(720,640),(760,800),(820,960),(700,1000),(560,980)]),
 (PELE,   [(720,620),(850,620),(1000,640),(1240,760),(1400,780),(1410,850),(1330,880),(1200,880),(1260,1000),(1220,1060),(1100,1040),(960,1020),(820,960),(740,880),(700,760)]),
 (CASCO2, [(780,560),(900,540),(1060,550),(1130,570),(1050,600),(850,640),(760,640)]),
 (CASCO2, [(980,650),(1110,660),(1230,790),(1200,830),(1080,800),(980,720)]),
 (PELE,   [(540,600),(600,580),(700,640),(720,700),(690,760),(620,740),(560,660)]),
 (ROSA,   [(570,615),(620,612),(680,670),(660,720),(600,680)]),
 (CREME,  [(820,630),(1000,610),(1270,560),(1300,600),(1240,700),(1100,760),(980,820),(880,800),(820,720)]),
 (ROSA,   [(1300,790),(1400,780),(1410,850),(1330,870)]),
 (ROSA,   [(1080,960),(1230,930),(1260,1000),(1200,1040),(1110,1010)]),
 (CAMISA, [(880,1000),(1010,1000),(1050,1150),(1000,1300),(900,1250),(900,1100)]),
 (CAMISA, [(560,1520),(700,1290),(860,1300),(900,1330),(1000,1330),(960,1450),(900,1560),(780,1560),(640,1560)]),
 (CAMISA, [(900,1560),(1100,1550),(1300,1620),(1310,1800),(1000,1830),(820,1810),(800,1650)]),
 (PELE2,  [(1000,1330),(1060,1280),(1200,1100),(1300,1040),(1400,1100),(1420,1270),(1320,1330),(1260,1480),(1150,1580),(920,1580),(900,1450)]),
 (CASCO,  [(560,1500),(820,1560),(840,1860),(560,1860)]),
 (COPO,   [(1430,800),(1770,790),(1760,1330),(1500,1340)]),
 (CHOPE,  [(1470,900),(1730,880),(1720,1290),(1520,1300)]),
 (CREME,  [(1430,760),(1760,760),(1760,890),(1430,890)]),
 (PELE,   [(1360,1000),(1420,940),(1520,1000),(1560,1300),(1450,1330),(1360,1260)]),
 (UNHA,   [(1490,975),(1645,985),(1645,1040),(1490,1035)]),
 (UNHA,   [(1500,1050),(1660,1075),(1660,1135),(1500,1120)]),
 (UNHA,   [(1480,1140),(1660,1150),(1660,1215),(1480,1205)]),
]
zona = np.zeros((H, W), np.int32)
cores = [CREME]
for i, (c, p) in enumerate(Z, 1):
    cv2.fillPoly(zona, [np.array(p, np.int32)], i); cores.append(c)

# silhueta: tudo que está dentro do contorno externo do traço
m = cv2.morphologyEx(ink.astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
sil = np.zeros_like(m); cv2.drawContours(sil, [c for c in cs if cv2.contourArea(c) > 5000], -1, 255, -1)
sil = sil > 0

# áreas brancas fechadas → cor da zona majoritária
n, cc = cv2.connectedComponents((~ink & sil).astype(np.uint8), connectivity=4)
lab = np.bincount(cc.ravel() * (len(cores)) + zona.ravel(), minlength=n * len(cores)).reshape(n, len(cores))
lab[:, 0] = np.where(lab[:, 1:].sum(1) == 0, lab[:, 0], 0)  # fora de zona só se não houver outra
maj = lab.argmax(1)
pal = np.array([hx(c) for c in cores], np.uint8)
out = np.zeros((H, W, 3), np.uint8)
area = ~ink & sil
out[area] = pal[maj[cc[area]]]
out[ink] = hx('#1E1914')
alpha = (sil | ink).astype(np.uint8) * 255
alpha[~sil] = 0
cv2.imwrite('tatu2_cor.png', cv2.merge([*cv2.split(out), alpha]))

# versão 1 cor (traço preto sobre creme) e halos
um = np.full((H, W, 3), hx(CREME), np.uint8); um[ink] = hx('#1E1914')
halo = cv2.dilate(sil.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))) > 0
for nome, img in (('tatu2_halo', out), ('tatu2_1cor_halo', um)):
    o = np.zeros((H, W, 4), np.uint8); o[halo] = hx('#F6EFE3') + [255]
    o[sil, :3] = img[sil]; o[sil, 3] = 255
    cv2.imwrite(nome + '.png', o)
cv2.imwrite('tatu2_1cor.png', cv2.merge([*cv2.split(um), alpha]))

# prévia com as zonas por cima (para conferir)
ov = cv2.cvtColor(src, cv2.COLOR_GRAY2BGR); ov2 = ov.copy()
ov2[zona > 0] = pal[zona[zona > 0]]
cv2.imwrite('_zonas.png', cv2.resize(cv2.addWeighted(ov, .5, ov2, .5, 0), (1000, 1000)))
prev = np.full((H, W, 3), (200, 200, 200), np.uint8); prev[alpha > 0] = out[alpha > 0]
cv2.imwrite('_prev.png', cv2.resize(prev, (1000, 1000), interpolation=cv2.INTER_AREA))
