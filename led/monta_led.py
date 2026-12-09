from icone import svg,W,R
ICON=lambda c1,c2,sw: svg(c1,c2,sw)
FILT='''<filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
<feGaussianBlur in="SourceGraphic" stdDeviation="3" result="b1"/><feGaussianBlur in="SourceGraphic" stdDeviation="12" result="b2"/><feGaussianBlur in="SourceGraphic" stdDeviation="30" result="b3"/>
<feMerge><feMergeNode in="b3"/><feMergeNode in="b2"/><feMergeNode in="b1"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'''
def parede(on):
    bg='#120f0c' if on else '#3a3530'
    return f'<rect width="1600" height="900" fill="{bg}"/>'
def tubo(on): return (W,R) if on else ('#d9d2c4','#b9a79f')
def op1(on):
    c1,c2=tubo(on); f='filter="url(#glow)"' if on else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900"><defs>{FILT}</defs>{parede(on)}
<g {f}><g transform="translate(110,150) scale(.82) translate(-120,-90)">{ICON(c1,c2,10)}</g>
<text x="1050" y="470" text-anchor="middle" font-family="Yellowtail" font-size="250" fill="{c1}">Mormaço</text>
<text x="1060" y="600" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="54" letter-spacing="18" fill="none" stroke="{c2}" stroke-width="3">BAR E PETISCARIA</text></g></svg>'''
def op2(on):
    c1,c2=tubo(on); f='filter="url(#glow)"' if on else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900"><defs>{FILT}</defs>{parede(on)}
<g {f}><g transform="translate(560,40) scale(.66) translate(-120,-90)">{ICON(c1,c2,13)}</g>
<text x="800" y="735" text-anchor="middle" font-family="Alfa Slab One" font-size="170" letter-spacing="10" fill="none" stroke="{c2}" stroke-width="5" stroke-linejoin="round">MORMAÇO</text>
<text x="800" y="835" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="48" letter-spacing="20" fill="{c1}">BAR E PETISCARIA</text></g></svg>'''
def op3(on):
    c1,c2=tubo(on); f='filter="url(#glow)"' if on else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900"><defs>{FILT}</defs>{parede(on)}
<g {f}><circle cx="800" cy="330" r="270" fill="none" stroke="{c2}" stroke-width="7"/>
<g transform="translate(565,110) scale(.62) translate(-120,-90)">{ICON(c1,c2,14)}</g>
<text x="800" y="790" text-anchor="middle" font-family="Yellowtail" font-size="190" fill="{c1}">Mormaço</text></g></svg>'''
head='<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500&family=Yellowtail&display=block" rel="stylesheet"><style>body{margin:0}</style></head><body>'
for n,fn in (('led1',op1),('led2',op2),('led3',op3)):
    for on in (True,False):
        open(f'{n}_{"aceso" if on else "apagado"}.html','w',encoding='utf-8').write(head+fn(on)+'</body></html>')
