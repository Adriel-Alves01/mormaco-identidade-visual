import cv2,numpy as np,sys
L=np.load('labels.npy');cc=np.load('cc.npy')
hx=lambda h:np.array([int(h[i:i+2],16) for i in (5,3,1)],np.float32)
ink=(L==0)
def paint(p):
    base={0:'#1E1914',1:p['branco'],2:p['sombra'],3:p['pele'],4:p['casco']}
    reg={(2,5):p['chapeu'],(3,4,6,7,8,9,10):p['faixa'],(14,20,36,38):p['pele'],(18,25):p['rosa'],
         (26,):'#FFF8EC',(27,):'#F7C84A',(28,29):p['vidro'],(30,):p['chope'],(32,39):p['casco2'],(40,):p['casco']}
    out=np.zeros(L.shape+(3,),np.float32)
    for k,c in base.items(): out[L==k]=hx(c)
    for ids,c in reg.items():
        for i in ids: out[cc==i]=hx(c)
    return out
def shade(out,amt=.42,hi=.30):
    # volume: silhueta e regioes borradas viram mapa de altura; luz vinda de cima-esquerda
    fill=((~ink)&(cc!=1)).astype(np.float32)
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))
    reg=cv2.morphologyEx(fill,cv2.MORPH_CLOSE,k)  # ignora hachuras finas
    h=cv2.GaussianBlur((cc!=1).astype(np.float32),(0,0),70)+0.8*cv2.GaussianBlur(reg,(0,0),28)
    gy,gx=np.gradient(h)
    nz=0.012; n=np.sqrt(gx**2+gy**2+nz**2)
    lam=((-gx)*(-.6)+(-gy)*(-.6)+nz*.55)/n   # luz (-x,-y,z)
    lam=np.clip(lam,-1,1); lam=cv2.GaussianBlur(lam,(0,0),3)
    m=fill[...,None]
    dark=np.clip(-lam,0,1)[...,None]*amt; light=np.clip(lam,0,1)[...,None]*hi
    return out*(1-dark*m)+(255-out)*light*m
def save(out,bg,name):
    o=out.copy(); o[cc==1]=hx(bg); o=np.clip(o,0,255).astype(np.uint8)
    cv2.imwrite(f'var/{name}.png',o)
    a=np.where(cc==1,0,255).astype(np.uint8)
    cv2.imwrite(f'var/{name}_transp.png',cv2.merge([*cv2.split(np.clip(out,0,255).astype(np.uint8)),a]))
TATU=dict(branco='#FFF6E6',pele='#E8B987',sombra='#B9744A',casco='#9A6A45',casco2='#C4875A',rosa='#E07B6A',vidro='#E6F1EE',chope='#F2A916',chapeu='#F3DA92')
V={'v1_verde':({**TATU,'faixa':'#C8402A'},'#1E7F4A'),
   'v2_tomate':({**TATU,'faixa':'#1E7F4A','chapeu':'#F6E7B4'},'#C8402A'),
   'v3_manga':({**TATU,'faixa':'#C8402A','chope':'#E8901A'},'#F2AE1C'),
   'v4_petroleo':({**TATU,'faixa':'#F2AE1C'},'#0F4C5C')}
for n,(p,bg) in V.items():
    o=paint(p); save(o,bg,n); save(shade(o),bg,n+'_realista')
