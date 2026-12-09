"""render.py arquivo.html [png|pdf|ambos] — usa o width/height do <body data-w data-h>."""
import sys, os, re, subprocess, tempfile
from pathlib import Path
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
def render(html, modo='ambos', escala=2):
    s = open(html, encoding='utf-8').read(); W, H = map(int, re.search(r'data-w="(\d+)" data-h="(\d+)"', s).groups())
    base = os.path.splitext(html)[0]; uri = Path(os.path.abspath(html)).as_uri(); d = tempfile.mkdtemp()
    if modo in ('png', 'ambos'):
        subprocess.run([CH, '--headless=new', '--disable-gpu', '--user-data-dir=' + os.path.join(d, 'a'), '--hide-scrollbars', f'--force-device-scale-factor={escala}', f'--window-size={W},{H}', '--virtual-time-budget=8000', '--screenshot=' + os.path.abspath(base + '.png'), uri], capture_output=True)
    if modo in ('pdf', 'ambos'):
        subprocess.run([CH, '--headless=new', '--disable-gpu', '--user-data-dir=' + os.path.join(d, 'b'), '--no-pdf-header-footer', '--virtual-time-budget=8000', '--print-to-pdf=' + os.path.abspath(base + '.pdf'), uri], capture_output=True)
if __name__ == '__main__':
    render(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'ambos')
