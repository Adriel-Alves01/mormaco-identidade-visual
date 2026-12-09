# Logo principal V2 com o círculo de trás como pôr do sol (igual à placa do fim do PDF).
a = open('A_principal.html', encoding='utf-8').read()
c = '<circle cx="500" cy="640" r="390" fill="#1E7F4A" stroke="#1E1914" stroke-width="8"/>'
assert c in a
faixas = ''.join(f'<rect x="0" y="{y}" width="1000" height="{h}" fill="#F2AE1C"/>' for y, h in ((520, 8), (556, 11), (596, 15)))
sol = f'''<defs><clipPath id="disco"><circle cx="500" cy="640" r="390"/></clipPath>
<linearGradient id="poente" gradientUnits="userSpaceOnUse" x1="0" y1="250" x2="0" y2="640"><stop offset="0.15" stop-color="#B8241A"/><stop offset="0.6" stop-color="#E0402A"/><stop offset="1" stop-color="#F58A2A"/></linearGradient></defs>
<circle cx="500" cy="640" r="390" fill="url(#poente)"/><g clip-path="url(#disco)">{faixas}</g>
<circle cx="500" cy="640" r="390" fill="none" stroke="#1E1914" stroke-width="8"/>'''
open('A_por_do_sol.html', 'w', encoding='utf-8').write(a.replace(c, sol))
