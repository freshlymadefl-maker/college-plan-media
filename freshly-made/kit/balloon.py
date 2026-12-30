# inflate lettering into foil balloons: height field from a Poisson solve, then studio reflections
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
import glob,os,cv2
from fontTools.ttLib import TTFont
def font(sz):
    p='fonts/kumbh800.ttf'
    if not os.path.exists(p):
        f=TTFont(glob.glob('fonts/fontsource-outfit-*/package/files/outfit-latin-800-normal.woff2')[0]);f.flavor=None;f.save(p)
    return ImageFont.truetype(p,sz)
PAL={'pink':[(70,4,44),(226,40,128),(255,120,190),(255,232,244)],'silver':[(52,54,70),(150,156,172),(214,218,230),(255,255,255)],'gold':[(74,38,4),(196,128,30),(246,200,96),(255,250,222)],'orchid':[(66,18,84),(186,90,204),(226,156,238),(255,240,255)]}
def letter(ch,sz=420,col='pink',seed=0,rot=0):
    rng=np.random.default_rng(seed+ord(ch));pad=70;F=font(sz);b=F.getbbox(ch)
    im=Image.new('L',(b[2]-b[0]+2*pad,b[3]-b[1]+2*pad));ImageDraw.Draw(im).text((pad-b[0],pad-b[1]),ch,255,font=F,stroke_width=12,stroke_fill=255)
    im=im.filter(ImageFilter.GaussianBlur(11)).point(lambda v:255 if v>127 else 0).rotate(rot,expand=True,resample=Image.BICUBIC)
    M=np.asarray(im).astype(float)/255;m=M>.5;h=np.zeros(m.shape)
    small=m[::3,::3];u=np.zeros(small.shape)
    for _ in range(1600):
        u=(np.roll(u,1,0)+np.roll(u,-1,0)+np.roll(u,1,1)+np.roll(u,-1,1)+1)/4*small
    u=nd.zoom(u,(m.shape[0]/u.shape[0],m.shape[1]/u.shape[1]),order=1);d=nd.distance_transform_edt(m)
    h=np.sqrt(np.maximum(u,0));h=h/h.max()*62
    H,W=m.shape;yy,xx=np.mgrid[0:H,0:W]
    # seam puckers: creases that start at the welded edge and fade toward the middle
    cs,_=cv2.findContours(m.astype('uint8'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    lab=np.full(m.shape,-1.0);depth=np.zeros(m.shape)
    for c in cs:
        n=len(c);t=np.arange(n);prof=np.zeros(n);k=0;pr=np.zeros(n)
        while k<n:
            w=rng.uniform(15,34);j=np.arange(n);dd=(j-k+n/2)%n-n/2
            g=np.exp(-(dd/(w*.27))**2);prof+=g*rng.uniform(.5,1);pr=np.maximum(pr,g*rng.uniform(18,46));k+=int(w)
        lab[c[:,0,1],c[:,0,0]]=prof;depth[c[:,0,1],c[:,0,0]]=pr
    _,ix=nd.distance_transform_edt(lab<0,return_indices=True)
    pv=lab[ix[0],ix[1]];pl=depth[ix[0],ix[1]]+9
    pv=nd.gaussian_filter(pv,1.8);pl=nd.gaussian_filter(pl,3)
    h=h-6.5*pv*np.exp(-(d/pl)**2)*(1-np.exp(-d/5))
    broad=nd.gaussian_filter(rng.standard_normal(m.shape),24);broad/=broad.std();h=h+broad*1.1*(1-np.exp(-d/22))
    h=np.where(m,h,0);h=nd.gaussian_filter(h,2.6)*m
    ny,nx=np.gradient(h);nz=.62;L=np.sqrt(nx**2+ny**2+nz**2);nx,ny,nz=-nx/L,-ny/L,nz/L
    # reflect view (0,0,1): environment by angle
    rx,ry,rz=2*nz*nx,2*nz*ny,2*nz*nz-1
    t=.40-.42*ry+.12*rx
    t+=.34*np.exp(-((ry+.62)/.13)**2)+.30*np.exp(-((ry+.05+.35*rx)/.07)**2)-.34*np.exp(-((ry-.28+.2*rx)/.15)**2)+.24*np.exp(-((ry-.80)/.10)**2)
    t+=.55*np.exp(-(((rx+.45)/.16)**2+((ry+.50)/.16)**2))
    t=np.where(d<6,.30+.25*(ry<0)+.10*np.sin(d),t);t-=.12*np.exp(-((d-8)/3)**2);t=t.clip(0,1)
    P=np.array(PAL[col])/255.;ks=[0,.38,.68,1]
    c=np.stack([np.interp(t,ks,P[:,k]) for k in range(3)],-1)
    a=nd.gaussian_filter(m.astype(float),1.0)
    return Image.fromarray((np.dstack([c,a]).clip(0,1)*255).astype('uint8'),'RGBA')
def word(w,sz=420,col='pink',seed=0,gap=-118):
    rng=np.random.default_rng(seed);L=[]
    for i,ch in enumerate(w): L.append((letter(ch,sz,col,seed+i,float(rng.uniform(-7,7))),int(rng.uniform(-16,16))) if ch!=' ' else None)
    W=sum((l[0].width+gap) if l else int(sz*.35) for l in L)+60;H=max(l[0].height for l in L if l)+60;o=Image.new('RGBA',(W+120,H),(0,0,0,0));x=20
    for l in L:
        if not l: x+=int(sz*.35);continue
        im,dy=l;sh=Image.new('RGBA',o.size,(0,0,0,0));sh.paste((30,5,25,105),(x+7,30+dy+13),im.split()[3]);o=Image.alpha_composite(o,sh.filter(ImageFilter.GaussianBlur(9)));q=Image.new('RGBA',o.size,(0,0,0,0));q.paste(im,(x,30+dy));o=Image.alpha_composite(o,q);x+=im.width+gap
    return o.crop(o.getbbox())
if __name__=='__main__':
    bg=Image.new('RGBA',(1500,1300),'#F9C9DF')
    y=20
    for w,c in (('POST','pink'),('IT','silver'),('BABE','gold')):
        i=word(w,360,c,3);bg.alpha_composite(i,(40,y));y+=400
    bg.convert('RGB').save('reel/bal.png')
