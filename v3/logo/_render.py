# Renderiza HTMLs da pasta em PNG (Chrome headless, escala 3). Uso: python _render.py <sz.txt>
import sys, subprocess, tempfile, pathlib
C = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
for l in open(sys.argv[1], encoding='utf-8'):
    n, W, H = l.split()
    f = pathlib.Path(n + '.html').resolve(); out = pathlib.Path(n + '.png').resolve()
    subprocess.run([C, '--headless=new', '--disable-gpu', f'--user-data-dir={tempfile.mkdtemp()}', '--hide-scrollbars', '--force-device-scale-factor=3',
                    '--virtual-time-budget=6000', f'--window-size={W},{H}', f'--screenshot={out}', f.as_uri()], capture_output=True)
    print(n, out.exists())
