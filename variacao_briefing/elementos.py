# Recorta os 4 elementos (coqueiro, folha, sol, copo) e monta cores e padrão na paleta do briefing.
import cv2,numpy as np
src=cv2.imread('elementos/ia_1.jpg'); H,W=src.shape[:2]
hx=lambda h:np.array([int(h[i:i+2],16) for i in (5,3,1)],np.float32)  # BGR
AM,AM2,TO,TU,CR,TI=map(hx,['#F6B41E','#E79A0C','#E0402A','#13A39A','#FFF4E0','#1E1914'])
names=['coqueiro','folha','sol','copo']; icons={}
for k,(r,c) in enumerate([(0,0),(0,1),(1,0),(1,1)]):
    q=src[r*H//2:(r+1)*H//2, c*W//2:(c+1)*W//2]
    g=cv2.cvtColor(q,cv2.COLOR_BGR2GRAY).astype(np.float32)
    ink=np.clip((200-g)/120,0,1)                         # traço
    sat=cv2.cvtColor(q,cv2.COLOR_BGR2HSV)[...,1].astype(np.float32)/255
    fill=np.clip((sat-0.25)*3,0,1)*(1-ink)               # áreas coloridas (sol, chope)
    m=(ink+fill)>0.1; ys,xs=np.where(m); pad=12
    sl=(slice(max(ys.min()-pad,0),ys.max()+pad),slice(max(xs.min()-pad,0),xs.max()+pad))
    icons[names[k]]=(ink[sl],fill[sl],q[sl])
def paint(name,line,fillc,bg,size=420):
    ink,fill,_=icons[name]; h,w=ink.shape; s=size/max(h,w)
    ink=cv2.resize(ink,(int(w*s),int(h*s))); fill=cv2.resize(fill,(int(w*s),int(h*s)))
    out=np.zeros((size,size,3),np.float32)+bg; y0=(size-ink.shape[0])//2; x0=(size-ink.shape[1])//2
    reg=out[y0:y0+ink.shape[0],x0:x0+ink.shape[1]]
    if fillc is not None: reg[:]=reg*(1-fill[...,None])+fillc*fill[...,None]
    reg[:]=reg*(1-ink[...,None])+line*ink[...,None]
    return out
for n in names:  # PNG transparente do traço, para uso livre
    ink,fill,_=icons[n]; a=(np.clip(ink+fill,0,1)*255).astype(np.uint8)
    col=np.zeros(ink.shape+(3,),np.float32)+TI; col=col*(1-fill[...,None])+AM*fill[...,None]
    cv2.imwrite(f'elementos/{n}.png',np.dstack([col.astype(np.uint8),a]))
# folha de elementos: 3 combinações
rows=[]
for line,fillc,bg in [(TI,AM,CR),(TI,CR,AM),(CR,AM,TU),(AM,CR,TO)]:
    rows.append(np.hstack([paint(n,line,fillc,bg) for n in names]))
cv2.imwrite('E_elementos.png',np.vstack(rows).astype(np.uint8))
# padrão: elementos espalhados em turquesa e vermelho sobre amarelo
P=np.zeros((1400,2400,3),np.float32)+AM; rng=np.random.default_rng(7)
cell=300
for j in range(-1,1400//cell+1):
    for i in range(-1,2400//cell+1):
        n=names[(i+2*j)%4]; c=[TU,TO,TI][(i+j)%3]
        t=paint(n,c,CR if n in('sol','copo') else None,AM,size=210)
        M=cv2.getRotationMatrix2D((105,105),float(rng.uniform(-18,18)),1)
        t=cv2.warpAffine(t,M,(210,210),borderMode=cv2.BORDER_CONSTANT,borderValue=AM.tolist())
        x=i*cell+(cell//2 if j%2 else 0)+40; y=j*cell+45
        xs,ys=max(x,0),max(y,0); xe,ye=min(x+210,2400),min(y+210,1400)
        if xe>xs and ye>ys: P[ys:ye,xs:xe]=t[ys-y:ye-y,xs-x:xe-x]
cv2.imwrite('F_padrao_tropical.png',P.astype(np.uint8))
