import re,importlib.util
from PIL import Image
from playwright.sync_api import sync_playwright
from balloon import letter
src=open('reels2.py').read();ns={}
i=src.index('def bal(');j=src.index('\ndef ',i+5);ns={'letter':letter,'Image':Image};body=src[i:j].split('\n');k=next(n for n,l in enumerate(body) if l.lstrip().startswith('return'));exec('import numpy as np\n'+'\n'.join(body[:k+1]),ns)
B=ns['bal']('2027',70,500,930,'silver',seed=4,touch=14)
F='file:///home/claude/fm/fonts/';css=eval('f'+re.search(r'css=f("""(?:.|\n)*?""")',open('render.py').read()).group(1))
q=lambda p:f'file:///home/claude/fm/{p}'
I='#1F1E24';N='#E6FF5C';LV='#DCC8F5';TP='#EDE6DC';BL='#A9C6D2';OR='#E8401C';W='#FFFDF8'
from logo import logo
gg=open('gen2.py').read();import json
ln=[l for l in gg.split('\n') if l.startswith('LOGO=') or 'import logo as _lg' in l or l.startswith('from logo')]
exec('\n'.join(ln),globals())
LG=lambda x,y,w,c:f'<svg width="{w}" height="{int(w*270/1290)}" viewBox="395 268 1290 270" style="position:absolute;left:{x}px;top:{y}px"><path fill="{c}" d="{LOGO}"/></svg>'
def bx(x,y,sz,t,c,f='b',k=I,r=0):
    st=f"font:900 {sz}px/1.02 'Inter Tight';letter-spacing:{-sz*.045:.1f}px;padding:4px 26px 16px 22px" if f=='b' else f"font:italic 600 {sz}px/1.05 'Libre Caslon Condensed';letter-spacing:{-sz*.018:.1f}px;padding:0 28px 18px 24px"
    return f'<div style="position:absolute;left:{x}px;top:{y}px;background:{c};color:{k};white-space:nowrap;transform:rotate({r}deg);{st}">{t}</div>'
tx=lambda x,y,w,s,t,wt=600:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:{wt} {s}px/1.28 \'Inter Tight\';letter-spacing:-.02em;color:{I}">{t}</div>'
ar=f'<svg width="110" height="50" viewBox="0 0 110 50" fill="none" stroke="{I}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" style="position:absolute;right:60px;top:1258px"><path d="M4 25H104M84 6L104 25L84 44"/></svg>'
arw=ar.replace(I,W)
ph=lambda p,y=730,pos='center':f'<div style="position:absolute;left:0;top:{y}px;width:1080px;height:{1350-y}px;background:url({q(p)}) {pos}/cover"></div>'
bl=''.join(f'<img src="{q(b[0])}" style="position:absolute;left:{b[1]}px;top:{b[2]}px;filter:brightness(1.22) saturate(.55)">' for b in B)
num=lambda n:f'<div style="position:absolute;right:56px;top:40px;font:400 210px/1 \'Abril Fatface\';color:{I}">{n}</div>'
G=[(TP,bx(60,80,122,'3 things',W)+bx(60,222,106,'your content needs in',N,'s')+bl+bx(60,1050,72,'none of them is a new camera.',W,'s')+LG(56,1226,390,I)+ar),
(LV,num(1)+bx(60,70,112,'Clean',W)+bx(60,196,124,'visuals',N,'s')+tx(66,400,900,58,'One thing in the photo. Not eleven.',800)+tx(66,500,900,48,'Wipe the lens. Stand by a window. Crop out the pile of mail.')+ph('img/v_pinkcoffee.jpg',690,'center 72%')+ar),
(BL,num(2)+bx(60,70,112,'Clear',W)+bx(60,196,124,'storytelling',N,'s')+tx(66,400,900,58,'Say what it is. Then get cute.',800)+f'<div style="position:absolute;left:66px;top:496px;font:600 48px/1.3 \'Inter Tight\';letter-spacing:-.02em;color:{I};text-decoration:line-through;text-decoration-color:{OR};text-decoration-thickness:7px">So excited for this one!!</div>'+tx(66,574,960,48,'Avocado tacos. $14. Gone by 7.',800)+ph('img/v_taco.jpg',690,'center 58%')+arw),
(N,num(3)+bx(60,70,112,'Consistent',W)+bx(60,196,124,'messaging',I,'s',W)+tx(66,400,900,58,'Say it until you’re sick of it.',800)+tx(66,500,930,48,'That’s about when people start to notice. Same promise, new photo.')+ph('img/v_party.jpg',690,'center 80%')+arw),
(W,bx(60,80,122,'So in 2027:',LV)+''.join(f'<div style="position:absolute;left:62px;top:{310+k*190}px;width:120px;height:120px;border:9px solid {I};box-sizing:border-box;background:{W}"><svg viewBox="0 0 100 100" width="150" height="150" style="position:absolute;left:-6px;top:-40px" fill="none" stroke="{OR}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><path d="M16 56L40 80L92 12"/></svg></div><div style="position:absolute;left:226px;top:{314+k*190}px;font:900 76px/1 \'Inter Tight\';letter-spacing:-.045em;color:{I}">{a}</div><div style="position:absolute;left:226px;top:{388+k*190}px;font:italic 600 50px/1.1 \'Libre Caslon Condensed\';color:{I}">{b}</div>' for k,(a,b) in enumerate([('Clean visuals','one thing in the photo'),('Clear storytelling','say what it is'),('Consistent messaging','then say it again')]))+bx(60,900,84,'save this.',N,'s')+bx(60,1016,66,'send it to a friend with a shop.',TP,'s')+f'<img src="{q("cut/disco2_c.png")}" style="position:absolute;right:-50px;bottom:-60px;width:330px;filter:drop-shadow(0 10px 14px rgba(31,30,36,.28))">'+LG(56,1226,390,I))]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for n,(c,h) in enumerate(G,1):
        open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}</style><div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:{c}">{h}</div>');g.goto('file:///home/claude/fm/tmp.html');g.wait_for_timeout(350);g.screenshot(path=f'out/Three-{n}.png')
