# Tatu minúsculo em sombra (silhueta chapada) dentro do sol, atrás de MORMAÇO.
import base64, cv2
exec(open('briefing.py', encoding='utf-8').read().split('pages={')[0])
_t = cv2.imread('tatu_sombra_vazada.png', cv2.IMREAD_UNCHANGED); ar_s = _t.shape[1] / _t.shape[0]
_b = base64.b64encode(open('tatu_sombra_vazada.png', 'rb').read()).decode()
def versao(miolo, tw):
    th = tw / ar_s
    return svg(1000, 760, f'''<rect width="1000" height="760" fill="{AM}"/>
<defs><clipPath id="top"><rect width="1000" height="322"/></clipPath></defs>
<g clip-path="url(#top)">{sol(500,322,218,18,TO)}<circle cx="500" cy="322" r="200" fill="{miolo}" stroke="{TI}" stroke-width="6"/>
<image x="{500-tw/2:.0f}" y="{322-th+4:.0f}" width="{tw:.0f}" height="{th:.0f}" href="data:image/png;base64,{_b}"/></g>
<g transform="translate(0,-320)">{placa(640)}</g>''')
head = '<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>@page{size:1000px 760px;margin:0}html,body{margin:0;width:1000px;height:760px;overflow:hidden}</style></head><body>'
for n, s in {'C4_sombra_tatu_sol_vermelho': versao(TO, 125), 'C4_sombra_tatu_sol_amarelo': versao('#FFC93C', 125),
             'C4_sombra_tatu_sol_creme': versao(CR, 125)}.items():
    open(n + '.html', 'w', encoding='utf-8').write(head + s + '</body></html>')
