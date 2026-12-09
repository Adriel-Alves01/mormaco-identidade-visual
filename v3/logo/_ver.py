import cv2, numpy as np
from mao import GARRAS
for M in GARRAS:
    c = cv2.imread('_t_' + M + '.png')
    for d in GARRAS[M][1]: cv2.polylines(c, [np.array(d, np.int32)], True, (255, 0, 255), 1)
    cv2.imwrite('_v_' + M + '.png', c)
