import re,os
from PIL import Image
from playwright.sync_api import sync_playwright
import numpy as np
# cutout of gold heels
if not os.path.exists('cut/heels_c.png'):
    from rembg import remove,new_session
    from scipy import ndimage as nd
    s=new_session('isnet-general-use');im=Image.open('ph/5922472.jpg').convert('RGB');W,H=im.size
    im=im.crop((int(W*.1),int(H*.45),int(W*.9),int(H*.92)));o=remove(im,session=s);a=np.asarray(o)[...,3]>110
    a=nd.binary_opening(a,iterations=2);r=16;P=r+6;a=np.pad(a,P);x=np.pad(np.asarray(o)[...,:3],((P,P),(P,P),(0,0)));d=nd.distance_transform_edt(~a);w=np.clip(r-d+.5,0,1);aa=nd.gaussian_filter(a.astype(float),.9)
    rgb=x*aa[...,None]+np.array([255,253,248])*(1-aa[...,None]);z=Image.fromarray(np.dstack([rgb,w*255]).astype('uint8'),'RGBA');z.crop(z.getbbox()).save('cut/heels_c.png')
g=open('grade2.py').read()
exec(g[:g.index("S=dict(w=1080")])
S=dict(w=1080,h=1920)
flash(10477141,'s_pink',.5,.52,1.0,1.06,sat=1.15,vig=.1,**S)
flash(39954365,'s_dirty',.42,.42,1.55,1.02,sat=1.15,w=1080,h=960,vig=.15)
flash(35524529,'s_esp',.5,.42,1.2,1.25,sat=1.15,w=1080,h=960,vig=.1)
flash(5922480,'s_leo',.325,.635,6.6,1.25,sat=1.2,w=1080,h=1080,vig=.05)
src=open('render.py').read();F='file:///home/claude/fm/fonts/';css=eval('f'+re.search(r'css=f("""(?:.|\n)*?""")',src).group(1))
from logo import logo
gg=open('gen2.py').read();LOGO=None
I='#2B2A3A';N='#E6FF5C';O='#DD93E6';C='#FFF8EA';PK='#FFB7CC';B='#9AB8C2'
q=lambda p:f'file:///home/claude/fm/{p}'
def bx(x,y,sz,t,c,f='b',r=0,ctr=False):
    st=f"font:900 {sz}px/1.02 'Inter Tight';letter-spacing:{-sz*.045:.1f}px;padding:4px 26px 16px 22px" if f=='b' else f"font:italic 600 {sz}px/1.05 'Libre Caslon Condensed';letter-spacing:{-sz*.018:.1f}px;padding:0 28px 18px 26px"
    pos='left:50%;transform:translateX(-50%) ' if ctr else f'left:{x}px;transform:'
    return f'<div style="position:absolute;top:{y}px;{pos}rotate({r}deg);background:{c};color:{I};white-space:nowrap;{st}">{t}</div>'
def im(p,x,y,w,h=None,ex=''): return f'<img src="{q(p)}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;{f"height:{h}px;" if h else ""}{ex}">'
SH='filter:drop-shadow(0 14px 18px rgba(43,42,58,.32));'
P={}
P['Story 1 What Do You Sell']=im('img/s_pink.jpg',0,0,1080,1920)+bx(0,330,170,'Okay,',C,ctr=1)+bx(0,520,146,'what do you sell?',N,'s',ctr=1)+bx(0,1420,72,'reply and tell me.',C,ctr=1)+bx(0,1520,84,'I’m nosy.',O,'s',ctr=1)
P['Story 2 Martini']=im('img/s_dirty.jpg',0,0,1080,960)+im('img/s_esp.jpg',0,960,1080,960)+bx(60,290,130,'Dirty',C)+bx(60,440,140,'martini',N,'s')+bx(60,1390,130,'Espresso',C)+bx(60,1540,140,'martini',O,'s')+bx(0,910,74,'pick one. reply with your order.',C,'s',-2,ctr=1)
P['Story 3 New Carousel']=im('cut/plush_orch.png',0,0,1080,1920,'object-fit:cover;')+bx(0,270,150,'New post.',C,ctr=1)+bx(0,440,98,'your face can stay home.',N,'s',ctr=1)+f'<div style="position:absolute;left:210px;top:640px;width:660px;height:825px;transform:rotate(-4deg);border:18px solid #fffdf8;box-shadow:0 20px 40px rgba(43,42,58,.35);box-sizing:border-box;background:url({q("play/fc.png")}) center/cover"></div>'+bx(0,1545,76,'it’s on the page. go save it.',C,'s',ctr=1)
mini=lambda f,x,y,r:f'<div style="position:absolute;left:{x}px;top:{y}px;width:230px;height:288px;transform:rotate({r}deg);border:12px solid #fffdf8;box-shadow:0 10px 20px rgba(43,42,58,.35);box-sizing:border-box;background:url({q(f)}) center/cover"></div>'
def cov(bg,b): return f'<div style="position:absolute;inset:0;background:{bg};background-size:cover;background-position:center"></div><div style="position:absolute;left:0;top:420px;width:1080px;height:1080px">{b}</div>'
u=lambda p:f'url({q(p)})'
P['Highlight Services']=cov(u('cut/plush_orch.png'),im('cut/cup_c.png',310,200,520,None,SH))
P['Highlight Client Love']=cov(u('img/s_plushpink.png'),im('cut/cheers_c.png',250,170,800,None,SH))
P['Highlight Templates']=cov(u('cut/plush_cream.png'),'<div style="position:absolute;inset:0;transform:scale(1.5)">'+mini('out/Hooks-3.png',265,360,-13)+mini('out/Faceless-1.png',585,360,12)+mini('out/Breakup-1.png',425,410,-2)+'</div>')
P['Highlight Tips']=cov(u('img/s_plushneon.png'),im('cut/disco_c.png',270,270,540,None,SH))
P['Highlight Boss Babes']=cov(u('img/s_iri.png'),'''<svg width="130" height="130" viewBox="0 0 100 100" style="position:absolute;left:300px;top:190px;filter:drop-shadow(0 3px 5px rgba(43,42,58,.25))"><path d="M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z" fill="#fffdf8"/></svg><svg width="80" height="80" viewBox="0 0 100 100" style="position:absolute;left:720px;top:230px;filter:drop-shadow(0 3px 5px rgba(43,42,58,.25))"><path d="M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z" fill="#E6FF5C"/></svg><svg width="100" height="100" viewBox="0 0 100 100" style="position:absolute;left:640px;top:800px;filter:drop-shadow(0 3px 5px rgba(43,42,58,.25))"><path d="M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z" fill="#fffdf8"/></svg><svg width="64" height="64" viewBox="0 0 100 100" style="position:absolute;left:255px;top:740px;filter:drop-shadow(0 3px 5px rgba(43,42,58,.25))"><path d="M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z" fill="#E6FF5C"/></svg>'''+im('cut/heels_c.png',150,300,780,None,SH))
Image.open('out/Faceless-1.png').save('play/fc.png')
a=np.asarray(Image.open('cut/plush_cream.png').convert('RGB')).astype(float);l=a.mean(2,keepdims=True);l=l/l.mean()
for n,c in [('pink',(255,150,185)),('neon',(226,250,90))]: Image.fromarray((np.array(c)*(1+(l-1)*1.3)).clip(0,255).astype('uint8')).save(f'img/s_plush{n}.png')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    for n,h in P.items():
        open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}</style><div style="position:relative;width:1080px;height:1920px;overflow:hidden">{h}</div>');g.goto('file:///home/claude/fm/tmp.html');g.wait_for_timeout(350);g.screenshot(path=f'send/{n}.png')
