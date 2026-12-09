from geo import *
FILT='''<filter id="t" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur in="SourceGraphic" stdDeviation="6" result="b"/><feGaussianBlur in="SourceGraphic" stdDeviation="18" result="c"/><feComponentTransfer in="c" result="c2"><feFuncA type="linear" slope=".55"/></feComponentTransfer><feMerge><feMergeNode in="c2"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter><filter id="g" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur in="SourceGraphic" stdDeviation="2.5" result="a"/><feGaussianBlur in="SourceGraphic" stdDeviation="10" result="b"/><feGaussianBlur in="SourceGraphic" stdDeviation="28" result="c"/><feMerge><feMergeNode in="c"/><feMergeNode in="b"/><feMergeNode in="a"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'''
def cores(on): return (W,R) if on else ('#d8d1c3','#a8574b')
def nome(x,y,size,c,anchor='middle'): return f'<text x="{x}" y="{y}" text-anchor="{anchor}" filter="url(#tt)" font-family="Alfa Slab One" font-size="{size}" letter-spacing="{size*0.06:.0f}" fill="{c}">MORMAÇO</text>'
def sub(x,y,size,c,anchor='middle'): return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Oswald" font-weight="500" filter="url(#gg)" font-size="{size}" letter-spacing="{size*0.4:.0f}" fill="{c}">BAR E PETISCARIA</text>'
def cena(conteudo,on):
    bg='#120f0c' if on else '#3b3631'
    f='filter="url(#g)"' if on else ''
    conteudo=conteudo.replace('url(#tt)','url(#t)' if on else 'none').replace('url(#gg)','url(#g)' if on else 'none')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900"><defs>{FILT}</defs><rect width="1600" height="900" fill="{bg}"/>{conteudo.replace('<text','<text') if False else ''}<g>{conteudo}</g></svg>'
def c1(on):
    a,b=cores(on)
    return f'<g filter="url(#gg)" transform="translate(800,300) scale(1.15)">{chapeu_oculos(a,b)}</g>'+nome(800,640,190,a)+sub(812,740,46,b)
def c2(on):
    a,b=cores(on)
    return f'<g filter="url(#gg)" transform="translate(800,360) scale(1.25)">{sol(a,b)}</g>'+nome(800,580,190,a)+sub(812,680,46,b)
def c3(on):
    a,b=cores(on)
    return f'<g filter="url(#gg)" transform="translate(300,450) scale(1.1)">{ce(a,b)}</g>'+nome(520,505,150,a,'start')+sub(528,595,44,b,'start')
head='<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500&display=block" rel="stylesheet"><style>body{margin:0}</style></head><body>'
for n,fn in (('geo1',c1),('geo2',c2),('geo3',c3)):
    for on in (True,False):
        open(f'{n}_{"aceso" if on else "apagado"}.html','w',encoding='utf-8').write(head+cena(fn(on),on)+'</body></html>')
