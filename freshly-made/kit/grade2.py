from PIL import Image,ImageEnhance,ImageFilter
import numpy as np
rng=np.random.default_rng(5)
def flash(i,n,cx=.5,cy=.5,z=1.,dark=1.,sat=1.1,vig=.5,vx=.5,vy=.45,w=1080,h=1350,duo=False):
    im=Image.open(f'ph/{i}.jpg').convert('RGB');W,H=im.size
    s=min(W/w,H/h)/z;cw,ch=w*s,h*s;x=min(max(cx*W-cw/2,0),W-cw);y=min(max(cy*H-ch/2,0),H-ch)
    im=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),Image.LANCZOS)
    a=np.asarray(ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(sat)).enhance(1.1)).astype(float)/255
    yy,xx=np.mgrid[0:h,0:w];d=np.hypot((xx/w-vx),(yy/h-vy)*1.1)
    a*=(1.08-vig*np.clip(d-.12,0,1)**1.25*1.5)[...,None].clip(.12,1.1)
    a=(a*.90+.055)*np.array([1.03,.99,.95])*dark
    g=np.asarray(Image.fromarray((rng.normal(.5,.17,(h,w)).clip(0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype(float)/255-.5
    a+=g[...,None]*.17
    if duo:
        m=np.clip((a.clip(0,1).mean(2)-.12)*1.12,0,1)[...,None]
        lo,mi,hi=np.array([38,8,58])/255,np.array([176,42,150])/255,np.array([255,190,235])/255
        a=np.where(m<.55,lo+(mi-lo)*m/.55,mi+(hi-mi)*(m-.55)/.45)*.86
    Image.fromarray((a.clip(0,1)*255).astype('uint8')).save(f'img/{n}.jpg',quality=89)
S=dict(w=1080,h=520,vig=.3)
flash(39954365,'v_mia',.5,.55,1,.98)
flash(19723517,'v_taco',.50,.68,1.6,1.08,vig=.3,vy=.55)
flash(10769433,'v_smoke',.5,.55,1,.9)
flash(4684383,'v_sweep',.5,.6,1,.98,sat=1.45,vig=.6,vy=.5)
flash(19650446,'v_mess',.5,.5,1.05,1.0,**S)
flash(9520626,'v_coffee',.45,.6,1.0,1.05,**S)
flash(22222997,'v_jeans',.5,.47,1.0,1.1,**S)
flash(15434305,'v_tacos',.55,.6,1.0,1.0,**S)
flash(12729603,'v_cheers',.5,.42,1.0,1.05,**S)
flash(5716209,'v_heels',.5,.5,1,.92,vy=.6)
flash(10477231,'v_pink',.52,.67,1.4,.98,vig=.3)
flash(10477141,'v_coupes',.5,.62,1,1.0,vig=.3,vy=.6)
flash(29554544,'v_cart',.5,.62,1,.9,vig=.6,vy=.5,duo=True)
flash(6236176,'v_gown',.55,.42,1.1,1.0,vig=.4,vy=.4)
flash(5716202,'v_party',.5,.62,1,.95,vy=.6)
flash(2876748,'v_fries',.34,.63,1.55,1.22,vig=.05)
flash(38665528,'v_red',.55,.485,1.7,1.18,vig=.3,vy=.6)
flash(31012861,'v_weights',.53,.48,1.4,1.2,vig=.05)
flash(13187713,'v_ripped',.50,.27,1.75,1.12,vig=.35)
flash(14050805,'v_pinkcoffee',.5,.25,1,1.2,vig=.05)
flash(5717646,'v_disco',.5,.45,1,1.05,vig=.5,vy=.6)
I=dict(w=640,h=480,vig=.3)
flash(5716198,'i_bal',.35,.3,1.2,1.1,**I)
flash(3946097,'i_caf',.55,.62,1.3,1.35,**I)
flash(5717649,'i_conf',.55,.5,1.2,1.15,**I)
flash(10477226,'i_candy',.35,.62,1.1,1.0,**I)
flash(31148886,'i_bao',.45,.55,1.25,1.05,**I)

flash(40904690,'v_leo',.5,.5,1.0,1.12,vig=.1)
flash(5922471,'v_cash',.52,.55,1.0,1.02,vig=.25)
flash(5922471,'i_leo',.74,.24,2.6,1.05,w=1080,h=812,vig=.2)
flash(39954365,'i_mart',.5,.40,1.7,1.05,w=1080,h=812,vig=.3)
flash(9502104,'i_fries',.55,.62,1.25,1.05,w=1080,h=812,vig=.3)
flash(5922480,'v_coat',.52,.60,1.36,1.08,sat=1.18,vig=.1)
