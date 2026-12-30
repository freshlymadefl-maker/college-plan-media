import numpy as np,random,math
from PIL import Image,ImageDraw,ImageFilter
random.seed(7);S=2;W,H=1080*S,1920*S
im=Image.new('RGB',(W,H),'#F3C684');d=ImageDraw.Draw(im)
def blob(cx,cy,r,k=.22,n=26,sx=1,sy=1,rot=0):
    ph=[random.uniform(0,6.28) for _ in range(3)];p=[]
    for i in range(n):
        a=i/n*6.283;q=r*(1+k*(.6*math.sin(2*a+ph[0])+.45*math.sin(3*a+ph[1])+.25*math.sin(5*a+ph[2])));x,y=q*math.cos(a)*sx,q*math.sin(a)*sy
        p.append((cx+x*math.cos(rot)-y*math.sin(rot),cy+x*math.sin(rot)+y*math.cos(rot)))
    return p
pts=[]
for _ in range(60000):
    x,y=random.uniform(0,W),random.uniform(0,H)
    if all((x-a)**2+(y-b)**2>(132*S)**2 for a,b in pts): pts.append((x,y))
for x,y in pts:
    r=random.uniform(40,52)*S;rot=random.uniform(0,3)
    d.polygon(blob(x,y,r,.16,sx=1.12,sy=.9,rot=rot),fill='#C9803F')
    a0=random.uniform(0,6.28);m=random.choice([3,3,4])
    for j in range(m):
        a=a0+j*6.283/m+random.uniform(-.15,.15);L=random.uniform(.5,.75)*6.283/m
        for t in np.linspace(-L/2,L/2,9):
            q=r*1.02;d.ellipse([x+q*math.cos(a+t)*1.05-(w:=(15-9*abs(t)/L)*S),y+q*math.sin(a+t)*.95-w,x+q*math.cos(a+t)*1.05+w,y+q*math.sin(a+t)*.95+w],fill='#2B2A3A')
for _ in range(900):
    x,y=random.uniform(0,W),random.uniform(0,H)
    if all((x-a)**2+(y-b)**2>(76*S)**2 for a,b in pts):
        d.polygon(blob(x,y,random.uniform(8,13)*S,.25,sx=1.2),fill='#2B2A3A');pts.append((x,y))
im=im.resize((1080,1920),Image.LANCZOS);a=np.asarray(im).astype(float)
l=np.asarray(Image.open('cut/plush_cream.png').convert('L').resize((1080,1920))).astype(float);a*=(1+(l/l.mean()-1)*1.2)[...,None]
Image.fromarray(a.clip(0,255).astype('uint8')).save('img/s_leopard.png')
