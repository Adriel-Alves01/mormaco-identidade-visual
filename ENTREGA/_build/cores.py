"""Ficha de cores: PDF/PNG, .ase (Adobe) e .txt."""
import os, struct
from marca import *
from render import render
O = os.path.join(R, '07 FONTES E ESPECIFICAÇÕES', 'Cores') + '/'
cards = ''; barra = ''.join(f'<i style="flex:{p};background:{C[k]}"><b style="color:{"#1E1914" if sum(rgb(C[k]))>500 else "#F6EFE3"}">{p}%</b></i>' for k, nome, uso, p in CORES)
for k, nome, uso, p in CORES:
    h = C[k]; r, g, b = rgb(h); c, m, y, kk = cmyk(h); claro = sum(rgb(h)) > 500
    cards += f'''<div class="c"><div class="sw" style="background:{h}"></div>
<h3>{nome}</h3><p class="u">{uso}</p><dl><dt>HEX</dt><dd>{h.upper()}</dd><dt>RGB</dt><dd>{r} {g} {b}</dd><dt>CMYK</dt><dd>{c} {m} {y} {kk}</dd></dl></div>'''
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTES}
@page{{size:1600px 1000px;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{width:1600px;height:1000px;background:{C['creme']};font-family:Oswald;color:{C['tinta']};padding:80px 90px;display:flex;flex-direction:column}}
header{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid {C['tinta']};padding-bottom:22px}}
h1{{font-family:'Alfa Slab One';font-size:54px;font-weight:400;letter-spacing:1px}} header p{{font-size:18px;letter-spacing:5px;font-weight:500}}
.row{{display:grid;grid-template-columns:repeat(5,1fr);gap:22px;margin-top:44px;flex:1}} .c{{display:flex;flex-direction:column;min-width:0}} .bar{{display:flex;height:64px;margin-top:40px;border:1px solid rgba(30,25,20,.15)}} .bar i{{display:flex;align-items:center;padding-left:16px}} .bar b{{font-size:20px;font-weight:600;font-style:normal}} .lb{{font-size:14px;letter-spacing:4px;font-weight:500;margin-top:36px}}
.sw{{flex:1;border-radius:2px;display:flex;align-items:flex-end;padding:18px;font-size:30px;font-weight:600;{'' }border:1px solid rgba(30,25,20,.15)}}
h3{{font-size:26px;font-weight:600;margin-top:20px;text-transform:uppercase;letter-spacing:2px}} .u{{font-size:15px;font-weight:400;opacity:.75;margin-top:4px;height:40px}}
dl{{display:grid;grid-template-columns:64px 1fr;font-size:16px;margin-top:10px;row-gap:3px}} dt{{font-weight:600;letter-spacing:1px}} dd{{font-weight:400}}
footer{{margin-top:34px;font-size:14px;letter-spacing:1px;opacity:.7;font-weight:400}}
</style></head><body data-w="1600" data-h="1000"><header><h1>Paleta</h1><p>MORMAÇO · BAR E PETISCARIA</p></header>
<div class="row">{cards}</div><p class="lb">PROPORÇÃO DE USO</p><div class="bar">{barra}</div>
<footer>A barra mostra quanto de cada cor aparece numa peça típica. CMYK é referência para impressão: antes de rodar tiragem grande, peça prova de cor à gráfica.</footer></body></html>'''
open(O + 'mormaco-paleta.html', 'w', encoding='utf-8').write(html); render(O + 'mormaco-paleta.html'); os.remove(O + 'mormaco-paleta.html')
# Adobe Swatch Exchange
def ase(path):
    blocks = b''
    for k, nome, _, _ in CORES:
        n = ('Mormaço ' + nome + '\0').encode('utf-16-be'); r, g, b = [v / 255 for v in rgb(C[k])]
        body = struct.pack('>H', len(n) // 2) + n + b'RGB ' + struct.pack('>fffH', r, g, b, 2)
        blocks += struct.pack('>HI', 1, len(body)) + body
    open(path, 'wb').write(b'ASEF' + struct.pack('>HHI', 1, 0, len(CORES)) + blocks)
ase(O + 'mormaco-paleta.ase')
open(O + 'mormaco-cores.txt', 'w', encoding='utf-8').write('MORMAÇO · CORES OFICIAIS\n\n' + '\n'.join(
    f"{nome:<16} HEX {C[k].upper()}   RGB {' '.join(map(str, rgb(C[k])))}   CMYK {' '.join(map(str, cmyk(C[k])))}   ({p}% de uso)" for k, nome, _, p in CORES) +
    '\n\nFontes: Alfa Slab One (nome e títulos) · Oswald (apoio, textos, preços).\n')
print('ok')
