"""Base compartilhada: cores, fontes (@font-face) e utilidades."""
import json, os
B = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(B, '..', 'MORMAÇO · IDENTIDADE VISUAL')
C = json.load(open(os.path.join(B, '..', 'cores.json'), encoding='utf-8'))
F = os.path.join(R, '07 FONTES E ESPECIFICAÇÕES', 'Fontes')
from pathlib import Path
def _u(p): return Path(os.path.abspath(p)).as_uri()
FONTES = f"""@font-face{{font-family:'Alfa Slab One';src:url('{_u(B+'/fonts/AlfaSlabOne-Regular.ttf')}')}}
@font-face{{font-family:'Oswald';font-weight:200 700;src:url('{_u(B+'/fonts/Oswald-VF.ttf')}')}}"""
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def cmyk(h):
    r, g, b = [v / 255 for v in rgb(h)]; k = 1 - max(r, g, b)
    if k >= 1: return (0, 0, 0, 100)
    return tuple(round(100 * v) for v in ((1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k))
CORES = [  # chave, nome, uso, proporção
    ('creme', 'Creme', 'Fundos, respiro, letra sobre cor', 40),
    ('tomate', 'Tomate', 'Placa, destaque, chamadas', 25),
    ('manga', 'Manga', 'Sol, chope, detalhes de luz', 15),
    ('bandeira', 'Verde Bandeira', 'Faixa, selos, fundos alternativos', 10),
    ('tinta', 'Tinta', 'Contorno, textos, fundo noturno', 10)]
