"""preview.py out.png largura altura linhas...  cada linha: 'bg|img1.svg,img2.svg|altura'"""
import sys, os, subprocess, tempfile
out, W, Hh = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
from pathlib import Path
u = lambda p: Path(os.path.abspath(p)).as_uri()
import shutil
d = tempfile.mkdtemp(); cnt = [0]
def cp(p):
    cnt[0] += 1; q = os.path.join(d, f'{cnt[0]}{os.path.splitext(p)[1]}'); shutil.copy(p, q); return u(q)
rows = ''
for spec in sys.argv[4:]:
    bg, imgs, h = spec.split('|'); h = int(h)
    rows += f'<div style="display:flex;background:{bg};height:{h}px;align-items:center;justify-content:space-around">' + ''.join(f'<img src="{cp(i)}" style="max-height:{h-40}px;max-width:{W//max(1,len(imgs.split(",")))-30}px">' for i in imgs.split(',')) + '</div>'
hp = os.path.join(d, 'p.html')
open(hp, 'w', encoding='utf-8').write(f'<html><body style="margin:0;width:{W}px">{rows}</body></html>')
subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe', '--headless=new', '--disable-gpu', '--user-data-dir='+os.path.join(d,'u'), '--hide-scrollbars', f'--window-size={W},{Hh}', '--virtual-time-budget=6000', f'--screenshot={os.path.abspath(out)}', u(hp)], capture_output=True)
