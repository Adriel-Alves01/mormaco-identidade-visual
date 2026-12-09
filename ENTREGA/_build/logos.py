"""Gera as logos a partir dos HTML aprovados da V2 trocando só as cores (cores.json). Saída: PNG transparente."""
import os, re, subprocess, tempfile, sys
from pathlib import Path
from marca import C, FONTES
SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'v2', 'logo'))
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
MAPA = {'#C8402A': 'tomate', '#F2AE1C': 'manga', '#1E7F4A': 'bandeira', '#F6EFE3': 'creme', '#1E1914': 'tinta'}
GRAD = ['#B8241A', '#E0402A', '#F58A2A']
def recolor(s):
    for h, k in MAPA.items(): s = re.sub(h, C[k], s, flags=re.I)
    for h, n in zip(GRAD, C['poente']): s = re.sub(h, n, s, flags=re.I)
    return s
def gerar(nome, saida, escala=3, fundo=None):
    s = open(os.path.join(SRC, nome + '.html'), encoding='utf-8').read()
    s = re.sub(r'<link href="https://fonts[^>]+>', '', s).replace('<style>', '<style>' + FONTES, 1)
    s = re.sub(r'body\{margin:0;background:#cfc8bb\}', 'body{margin:0;background:transparent}', s)
    if not fundo: s = re.sub(r'<rect width="\d+" height="\d+" fill="#F6EFE3"/>', '', s, count=1)
    s = re.sub(r'(<div style=")background:#F6EFE3;', r'\1', s)
    s = recolor(s)
    W, H = map(int, re.search(r'@page\{size:(\d+)px (\d+)px', s).groups())
    tmp = os.path.join(SRC, f'_gen_{nome}.html'); open(tmp, 'w', encoding='utf-8').write(s)
    d = tempfile.mkdtemp()
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--user-data-dir=' + d, '--hide-scrollbars', '--default-background-color=00000000',
                    f'--force-device-scale-factor={escala}', f'--window-size={W},{H}', '--virtual-time-budget=8000',
                    '--screenshot=' + os.path.abspath(saida), Path(tmp).as_uri()], capture_output=True)
    os.remove(tmp)
    from PIL import Image
    im = Image.open(saida); bb = im.getbbox(); im.crop(bb).save(saida)
if __name__ == '__main__':
    os.makedirs('assets', exist_ok=True)
    for n in ['A_por_do_sol', 'B_selo', 'C_horizontal', 'D_umacor', 'E_icones', 'A_camisa', 'A_principal']:
        gerar(n, f'assets/logo_{n}.png'); print(n)
