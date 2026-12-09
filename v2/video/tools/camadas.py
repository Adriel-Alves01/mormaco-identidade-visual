# Separa a logo principal V2 (pôr do sol) em camadas transparentes para a animação de construção.
# Nada é redesenhado: tatu e textos saem do mesmo HTML da logo.
import re, base64, subprocess, tempfile, os, pathlib
src = open('../../logo/A_por_do_sol.html', encoding='utf-8').read()
b64 = re.search(r'href="data:image/png;base64,([^"]+)"', src).group(1)
open('../assets/tatu_logo.png', 'wb').write(base64.b64decode(b64))
head = src.split('<svg viewBox')[0].replace('background:#cfc8bb', 'background:transparent')
fonte = '<link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet">'
assert fonte in head
L = 'MORMAÇO'
def letra(i):
    sp = lambda c: ''.join(f'<tspan fill-opacity="{1 if j == i else 0}" stroke-opacity="{1 if j == i else 0}">{ch}</tspan>' for j, ch in enumerate(L))
    return (f'<text x="508" y="838" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="#1E1914">{sp(0)}</text>'
            f'<text x="500" y="830" text-anchor="middle" font-family="Alfa Slab One" font-size="150" letter-spacing="3" fill="#F6EFE3" stroke="#1E1914" stroke-width="8" paint-order="stroke">{sp(0)}</text>')
cam = {f'letra{i}': letra(i) for i in range(len(L))}
cam['subtitulo'] = '<text x="500" y="962" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="46" letter-spacing="8" fill="#F6EFE3">BAR E PETISCARIA</text>'
C = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
for nome, corpo in cam.items():
    html = head + f'<svg viewBox="0 0 1000 1100" width="1000" height="1100" xmlns="http://www.w3.org/2000/svg">{corpo}</svg></body></html>'
    f = pathlib.Path(f'_c_{nome}.html').resolve(); f.write_text(html, encoding='utf-8')
    out = pathlib.Path(f'../assets/{nome}.png').resolve()
    subprocess.run([C, '--headless=new', '--disable-gpu', f'--user-data-dir={tempfile.mkdtemp()}', '--hide-scrollbars',
        '--force-device-scale-factor=2', '--virtual-time-budget=6000', '--window-size=1000,1100',
        '--default-background-color=00000000', f'--screenshot={out}', f.as_uri()], capture_output=True)
    f.unlink(); print(nome, out.exists())
