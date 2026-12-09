# Teste rápido: tatu pequeno, todo preto, saindo do sol atrás de "MORMAÇO".
import re
exec(open('briefing.py', encoding='utf-8').read().split('pages={')[0])
bb0 = open(L + 'tatu_1cor_halo_body.txt').read().split(chr(10), 1)[0].split()
a1 = float(bb0[2]) / float(bb0[3])

import base64,cv2
_t=cv2.imread('tatu_traco_preto.png',cv2.IMREAD_UNCHANGED); a_tr=_t.shape[1]/_t.shape[0]
_b64=base64.b64encode(open('tatu_traco_preto.png','rb').read()).decode()
def tatu_preto(x, y, w, silhueta):
    if silhueta:
        return f'<image x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{w/a_tr:.0f}" href="data:image/png;base64,{_b64}"/>'
    bb, b = open(L + 'tatu_1cor_halo_body.txt').read().split(chr(10), 1)
    if silhueta:  # só o traço preto, sem o creme
        b = re.sub(r'<path[^>]*fill="#F[56]E[EF]E[23]"[^>]*/>', '', b)
    return f'<svg x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{w/a1:.0f}" viewBox="{bb}" preserveAspectRatio="xMidYMid meet">{b}</svg>'

def versao(silhueta, miolo):
    tw = 230; th = tw / (a_tr if silhueta else a1)
    return svg(1000, 760, f'''<rect width="1000" height="760" fill="{AM}"/>
<defs><clipPath id="top"><rect width="1000" height="322"/></clipPath></defs>
<g clip-path="url(#top)">{sol(500,322,218,18,TO)}<circle cx="500" cy="322" r="200" fill="{miolo}" stroke="{TI}" stroke-width="6"/>
{tatu_preto(500-tw/2-10, 322-th*0.84, tw, silhueta)}</g>
<g transform="translate(0,-320)">{placa(640)}</g>''')

head = '<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>@page{size:WWpx HHpx;margin:0}html,body{margin:0;width:WWpx;height:HHpx;overflow:hidden}</style></head><body>'
for n, s in {'C2_tatu_traco': versao(False, CR), 'C2_tatu_preto_sol_vermelho': versao(True, TO),
             'C2_tatu_preto_sol_creme': versao(True, CR), 'C2_tatu_preto_sol_turquesa': versao(True, TU)}.items():
    open(n + '.html', 'w', encoding='utf-8').write(head.replace('WW', '1000').replace('HH', '760') + s + '</body></html>')
