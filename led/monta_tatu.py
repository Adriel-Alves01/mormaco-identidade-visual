from monta_geo import FILT,nome,sub,cena,cores,head
def img(n,on,x,y,w,h): return f'<image filter="url(#gg)" href="{n}_{"on" if on else "off"}.png" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def t1(on):
    a,b=cores(on); w=600; h=w*500/1256
    return img('ia_perfil',on,800-w/2,440-h,w,h)+nome(800,620,190,a)+sub(812,720,46,b)
def t2(on):
    a,b=cores(on); w=640; h=w*373/1155
    return img('ia_sol',on,800-w/2,430-h,w,h)+nome(800,620,190,a)+sub(812,720,46,b)
def t3(on):
    a,b=cores(on); w=300
    return img('ia_perfil',on,1020,416-w*500/1256+14,w,w*500/1256)+nome(800,560,200,a)+sub(812,665,48,b)
for n,fn in (('tatu1',t1),('tatu2',t2),('tatu3',t3)):
    for on in (True,False):
        open(f'{n}_{"aceso" if on else "apagado"}.html','w',encoding='utf-8').write(head+cena(fn(on),on)+'</body></html>')
