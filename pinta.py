import cv2,numpy as np,vtracer
L=np.load('labels.npy');cc=np.load('cc.npy')
hx=lambda h:[int(h[i:i+2],16) for i in (5,3,1)]
PELE,SOMBRA,CASCO,CASCO2='#D8BC9A','#A98463','#9C8670','#B5A088'
base={0:'#1E1914',1:'#F4F1EA',2:SOMBRA,3:PELE,4:CASCO}   # vermelho->sombra, amarelo->pele, verde->casco
reg={(2,5):'#E6D3A8',(3,4,6,7,8,9,10):'#4A3326',(14,20,36):PELE,(18,25):'#C48E7E',
     (26,):'#FFF8EC',(27,):'#F0BE48',(28,29):'#E3ECEA',(30,):'#E3A21A',(32,):CASCO2,(38,):PELE,(39,):CASCO2,(40,):CASCO}
out=np.zeros(L.shape+(3,),np.uint8)
for k,c in base.items(): out[L==k]=hx(c)
for ids,c in reg.items():
    for i in ids: out[cc==i]=hx(c)
a=np.where(cc==1,0,255).astype(np.uint8)
cv2.imwrite('tatu_transp.png',cv2.merge([*cv2.split(out),a]))
out[cc==1]=hx('#F6EFE3'); cv2.imwrite('tatu.png',out)
vtracer.convert_file('tatu_transp.png','tatu.svg',vtracer.Config(filter_speckle=8,color_precision=8,layer_difference=8,path_precision=3))
cv2.imwrite('preview.png',cv2.resize(out,(out.shape[1]//4,out.shape[0]//4),interpolation=cv2.INTER_AREA))
