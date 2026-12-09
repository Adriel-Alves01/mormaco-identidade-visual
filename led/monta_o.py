from monta_geo import FILT,head,cores
# (crop w,h, diametro da bola, base da bola, x esquerdo da bola) por ícone
ICS={'ia_o1':(928,685,652,668,4),'ia_o2':(1016,762,700,757,4)}
def cena(n,on):
    a,b=cores(on); bg='#120f0c' if on else '#3b3631'
    W,H,D,BOT,XL=ICS[n]
    S=172; base=500; d=0.86*S; k=d/D
    return f'''<svg id="s" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900"><defs>{FILT}</defs>
<rect width="1600" height="900" fill="{bg}"/>
<g id="grp">
<text id="w" x="0" y="{base}" font-family="Alfa Slab One" font-size="{S}" letter-spacing="{S*0.05:.0f}" fill="{a}" filter="{'url(#t)' if on else 'none'}">MORMAÇ</text>
<image id="ic" href="{n}_{'on' if on else 'off'}_g.png" width="{W*k:.1f}" height="{H*k:.1f}" y="{base-BOT*k+S*0.012:.1f}" filter="{'url(#g)' if on else 'none'}"/>
</g>
<text id="sub" x="800" y="{base+110}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="48" letter-spacing="19" fill="{b}" filter="{'url(#g)' if on else 'none'}">BAR E PETISCARIA</text>
<script>
document.fonts.ready.then(()=>{{
 const w=document.getElementById('w').getComputedTextLength();
 const ic=document.getElementById('ic'); ic.setAttribute('x', w + {S*0.09:.1f} - {XL*k:.1f});
 const bb=document.getElementById('grp').getBBox();
 document.getElementById('grp').setAttribute('transform','translate('+(800-bb.width/2-bb.x)+',0)');
}});
</script></svg>'''
for n in ICS:
    for on in (True,False):
        open(f'{n}_{"aceso" if on else "apagado"}.html','w',encoding='utf-8').write(head+cena(n,on)+'</body></html>')
