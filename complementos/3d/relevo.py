import cv2,numpy as np
N=1500
src=cv2.resize(cv2.imread('logo/entrega/B_selo.png'),(N,N),interpolation=cv2.INTER_AREA).astype(np.float32)
u=N/1000; yy,xx=np.mgrid[0:N,0:N]; r=np.hypot(xx-500*u,yy-500*u)/u
b,g,rr=src[...,0],src[...,1],src[...,2]
dark=(src.sum(2)<200)
cream=(rr>225)&(g>215)&(b>200)
green=(g>rr+40)&(g>b+20)
manga=(rr>200)&(g>140)&(g<200)&(b<90)
inside=(r<472)|((r<502)&~cream)
H=np.zeros((N,N),np.float32)
H[inside]=0.55
ring=(r<458)&(r>=355); H[ring]=0.5; H[(r>=355)&inside&cream]=0.78; H[ring&manga]=0.72
H[(r<355)&(r>=350)]=0.6
core=r<350
H[core&green]=0.12
tat=core&~green
tm=cv2.GaussianBlur(tat.astype(np.float32),(0,0),25)
H[tat]=0.32+0.22*tm[tat]
H[tat&dark]+=0.06
H+=inside*0.06*(1-(r/500)**2).clip(0)
H=cv2.GaussianBlur(H,(0,0),1.6)
gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=3)
k=14; n=np.dstack([-gx*k,-gy*k,np.ones_like(H)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
L=np.array([-0.55,-0.6,0.58]); L/=np.linalg.norm(L)
dif=(n@L).clip(0); hv=L+np.array([0,0,1]); hv/=np.linalg.norm(hv); spec=(n@hv).clip(0)**40
# sombra projetada interna (relevos altos sombreiam baixos)
sh=np.zeros_like(H)
for s in range(2,26,3):
    Hs=np.roll(np.roll(H,s,0),s,1); sh=np.maximum(sh,(Hs-H-s*0.004).clip(0))
occl=1-np.clip(sh*2.2,0,0.45)
def bg_and_drop(mask):
    bg=np.zeros((N,N,3),np.float32); grad=(1-0.35*np.hypot(xx-N/2,yy-N/2)/N)[...,None]
    bg[:]=np.array([46,52,60])[None,None,:]*grad   # BGR, parede escura quente
    d=cv2.GaussianBlur(np.roll(np.roll(mask.astype(np.float32),28,0),22,1),(0,0),22)
    return bg*(1-0.65*d[...,None])
def render(alb,specamt,name):
    sh_=alb*(0.32+0.78*dif[...,None])*occl[...,None]+255*specamt*spec[...,None]
    m=inside.astype(np.float32); m=cv2.GaussianBlur(m,(0,0),0.8)[...,None]
    out=bg_and_drop(inside)*(1-m)+sh_*m
    cv2.imwrite(f'complementos/3d/{name}.png',out.clip(0,255).astype(np.uint8)); return out.clip(0,255).astype(np.uint8)
alb=src.copy(); alb[dark&(r>=440)]=np.array([58,62,70]); A=render(alb,0.35,'selo_relevo_pintado')
# latao: cor unica, fundos mais escuros (patina)
lat=np.array([70,150,205],np.float32)[None,None,:]*(0.55+0.6*np.clip(H/0.8,0,1))[...,None]
render(lat,0.9,'selo_relevo_latao')
# madeira: tom de madeira com veios
grain=(0.85+0.15*np.sin(yy*0.09+1.5*np.sin(xx*0.004)+0.8*np.sin(yy*0.011)))[...,None]
wood=np.array([62,112,168],np.float32)[None,None,:]*grain*(0.6+0.55*np.clip(H/0.8,0,1))[...,None]
render(wood,0.15,'selo_relevo_madeira')
# perspectiva na parede
P=1500; s=np.float32([[0,0],[N,0],[N,N],[0,N]]); d=np.float32([[230,150],[1300,60],[1330,1440],[200,1330]])
M=cv2.getPerspectiveTransform(s,d)
wall=np.zeros((P,P,3),np.uint8); wall[:]=(40,46,54)
for y in range(0,P,90): cv2.line(wall,(0,y),(P,y),(34,39,46),3)
w=cv2.warpPerspective(A,M,(P,P)); mk=cv2.warpPerspective(inside.astype(np.uint8)*255,M,(P,P))
ds=cv2.GaussianBlur(np.roll(np.roll(mk,40,0),30,1).astype(np.float32)/255,(0,0),25)[...,None]
wall=(wall*(1-0.7*ds)).astype(np.uint8); mm=(cv2.GaussianBlur(mk,(0,0),1)/255.0)[...,None]
cv2.imwrite('complementos/3d/selo_relevo_parede.png',(wall*(1-mm)+w*mm).astype(np.uint8))
