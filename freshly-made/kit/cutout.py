from rembg import remove,new_session
from PIL import Image,ImageFilter
import numpy as np
from scipy import ndimage as nd
s=new_session('isnet-general-use')
for n in ['bag','cup','fries','tacos','disco','cheers']:
    o=remove(Image.open(f'cut/{n}.png').convert('RGB'),session=s);a=np.asarray(o)[...,3]>110
    l,k=nd.label(a);
    if k>1: z=nd.sum(a,l,range(1,k+1));a=l==(1+int(np.argmax(z)))
    a=nd.binary_fill_holes(nd.binary_opening(a,iterations=2));r=max(8,int(min(a.shape)*.012));P=r+6
    a=np.pad(a,P);im=np.pad(np.asarray(o)[...,:3],((P,P),(P,P),(0,0)));d=nd.distance_transform_edt(~a);w=np.clip(r-d+.5,0,1);aa=nd.gaussian_filter(a.astype(float),.9)
    rgb=im*aa[...,None]+np.array([255,253,248])*(1-aa[...,None]);out=Image.fromarray(np.dstack([rgb,w*255]).astype('uint8'),'RGBA');out=out.crop(out.getbbox());out.save(f'cut/{n}_c.png')
