import cv2,numpy as np
im=cv2.imread('original.png').astype(np.float32)
# palette in BGR: black, white, red, yellow, green
P=np.array([[20,20,20],[248,250,250],[72,80,226],[64,176,246],[100,140,10]],np.float32)
d=((im[:,:,None,:]-P[None,None])**2).sum(-1)
lab=d.argmin(-1)
# ponytail: pixels de cor finos (anti-aliasing entre preto e branco) viram preto
for k in (2,3,4):
    m=(lab==k).astype(np.uint8)
    keep=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    lab[(m==1)&(keep==0)]=0
S=4;H,W=lab.shape
probs=[]
for k in range(len(P)):
    m=(lab==k).astype(np.float32)
    m=cv2.GaussianBlur(m,(0,0),0.8)
    probs.append(cv2.resize(m,(W*S,H*S),interpolation=cv2.INTER_CUBIC))
L=np.argmax(np.stack(probs),0).astype(np.uint8)
np.save('labels.npy',L)
cv2.imwrite('limpo.png',P[L].astype(np.uint8))
# regions of white
wm=(L==1).astype(np.uint8)
n,cc,st,cen=cv2.connectedComponentsWithStats(wm,connectivity=4)
np.save('cc.npy',cc)
bg=cc[0,0]
vis=P[L].astype(np.uint8).copy()
rng=np.random.default_rng(1)
keep=[i for i in range(1,n) if i!=bg and st[i,4]>1500]
for i in keep:
    vis[cc==i]=rng.integers(120,255,3)
for i in keep:
    x,y=map(int,cen[i]); cv2.putText(vis,str(i),(x-20,y+12),cv2.FONT_HERSHEY_SIMPLEX,1.3,(0,0,0),4)
cv2.imwrite('regioes.png',cv2.resize(vis,(W*2,H*2)))
print(n,len(keep),bg)
