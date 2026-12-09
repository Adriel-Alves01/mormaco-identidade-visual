# Sol vermelho de pôr do sol com o tatu: sombra escura (vazada) ou em traço.
import base64, cv2
exec(open('briefing.py', encoding='utf-8').read().split('pages={')[0])
def img(f):
    t = cv2.imread(f, cv2.IMREAD_UNCHANGED)
    return t.shape[1] / t.shape[0], base64.b64encode(open(f, 'rb').read()).decode()
def versao(arquivo, tw):
    if arquivo == 'vetor':  # traço preto com miolo creme (vetor do logo)
        bb, b = open(L + 'tatu_1cor_halo_body.txt').read().split(chr(10), 1)
        v = bb.split(); th = tw * float(v[3]) / float(v[2])
        desenho = f'<svg x="{500-tw/2-8:.0f}" y="{322-th+4:.0f}" width="{tw:.0f}" height="{th:.0f}" viewBox="{bb}">{b}</svg>'
    else:
        ar, b = img(arquivo); th = tw / ar
        _, m = img('tatu_sombra.png')  # silhueta cheia: tapa as faixas atrás do tatu
        x, y = 500 - tw/2, 322 - th + 4
        desenho = (f'<mask id="sil" style="mask-type:alpha"><image x="{x:.0f}" y="{y:.0f}" width="{tw:.0f}" height="{th:.0f}" href="data:image/png;base64,{m}"/></mask>'
                   f'<rect x="{x-5:.0f}" y="{y-5:.0f}" width="{tw+10:.0f}" height="{th+10:.0f}" fill="url(#poente)" mask="url(#sil)"/>'
                   f'<image x="{x:.0f}" y="{y:.0f}" width="{tw:.0f}" height="{th:.0f}" href="data:image/png;base64,{b}"/>')
    faixas = ''.join(f'<rect x="290" y="{y}" width="420" height="{h}" fill="{AM}"/>' for y, h in ((262, 5), (280, 7), (300, 9)))
    return svg(1000, 760, f'''<rect width="1000" height="760" fill="{AM}"/>
<defs><clipPath id="top"><rect width="1000" height="322"/></clipPath>
<clipPath id="disco"><circle cx="500" cy="322" r="200"/></clipPath>
<linearGradient id="poente" gradientUnits="userSpaceOnUse" x1="0" y1="130" x2="0" y2="322"><stop offset="0.15" stop-color="#B8241A"/><stop offset="0.6" stop-color="#E0402A"/><stop offset="1" stop-color="#F58A2A"/></linearGradient></defs>
<g clip-path="url(#top)">{sol(500,322,218,18,TO)}<circle cx="500" cy="322" r="200" fill="url(#poente)"/>
<g clip-path="url(#disco)">{faixas}</g><circle cx="500" cy="322" r="200" fill="none" stroke="{TI}" stroke-width="6"/>
{desenho}</g>
<g transform="translate(0,-320)">{placa(640)}</g>''')
head = '<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>@page{size:1000px 760px;margin:0}html,body{margin:0;width:1000px;height:760px;overflow:hidden}</style></head><body>'
for n, s in {'C5_por_do_sol_sombra_frente': versao('tatu_sombra_vazada.png', 150),}.items():
    open(n + '.html', 'w', encoding='utf-8').write(head + s + '</body></html>')
