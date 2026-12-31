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

import safe
im=lambda p,x,y,w,h,pos,ex='':f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:url({q(p)}) {pos}/cover;{ex}"></div>'
t2=lambda x,y,w,sz,t,wt=600,lh=1.28,c=I:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:{wt} {sz}px/{lh} \'Inter Tight\';letter-spacing:-.025em;color:{c}">{t}</div>'
sc=lambda x,y,w,sz,t,c=I:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:italic 600 {sz}px/1.06 \'Libre Caslon Condensed\';letter-spacing:{-sz*.018:.1f}px;color:{c}">{t}</div>'
card=lambda y,h,b,r=0:f'<div style="position:absolute;left:92px;top:{y}px;width:896px;height:{h}px;box-sizing:border-box;background:{W};border-radius:34px;box-shadow:0 14px 40px rgba(31,30,36,.14);padding:48px 54px;transform:rotate({r}deg);font:600 54px/1.32 \'Inter Tight\';letter-spacing:-.025em;color:{I}">{b}</div>'
note=lambda x,y,t,r:f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);background:{OR};color:{W};font:italic 600 62px/1.05 \'Libre Caslon Condensed\';padding:4px 24px 12px;white-space:nowrap">{t}</div>'
row=lambda y,a,b_,n:f'<div style="position:absolute;left:92px;top:{y}px;font:400 150px/1 \'Abril Fatface\';color:{I}">{n}</div>'+t2(230,y+8,760,66,a,900,1.05)+t2(230,y+88,740,44,b_,500,1.3)
tick=lambda y,a:f'<div style="position:absolute;left:92px;top:{y}px;width:84px;height:84px;border:8px solid {I};box-sizing:border-box;background:{W}"><svg viewBox="0 0 100 100" width="108" height="108" style="position:absolute;left:-6px;top:-30px" fill="none" stroke="{OR}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"><path d="M16 56L40 80L92 12"/></svg></div>'+t2(212,y+2,780,72,a,900,1.05)

st=lambda b:f'<div style="position:relative;width:1080px;height:1920px;overflow:hidden;{b[0]}">{b[1]}</div>'
cd=lambda y,t,c,x=100:f'<div style="position:absolute;left:{x}px;top:{y}px;width:880px;box-sizing:border-box;background:{c};border-radius:30px;padding:38px 46px 42px;font:600 56px/1.28 \'Inter Tight\';letter-spacing:-.025em;color:{I};box-shadow:0 14px 40px rgba(31,30,36,.12)">{t}</div>'
D={'StoryWorkout':('background:#fff',im('ph/27408911.jpg',0,0,1080,1920,'center')+bx(100,330,104,'Today’s workout:',W)+bx(100,1240,96,'opened Instagram.',LV,'s')+bx(100,1356,96,'closed Instagram.',LV,'s')+bx(100,1472,104,'that’s two reps.',N,'s')+LG(660,1620,320,I)),
'StoryName':(f'background:{BL}',bx(100,320,120,'10-second fix',N)+t2(104,520,880,62,'Search Instagram for what you sell, plus your town.',800,1.2)+t2(104,710,880,62,'Can’t find yourself? Neither can they.',600,1.2)+sc(104,900,880,70,'Add it to your name:')+cd(1000,'<span style="opacity:.5;font-size:40px">Name</span><br><b style="font-weight:900">Your Shop | Custom Cakes Tampa</b>',W)+t2(104,1290,880,50,'Edit profile, then Name. Not your username. The bold one.')+bx(100,1470,80,'screenshot this.',LV,'s')+LG(100,1620,320,I)),
'StoryCaesar':(f'background:{TP}',im('ph/28809203.jpg',0,0,1080,760,'center 55%')+bx(100,640,108,'Same salad.',W)+bx(100,756,108,'Better caption.',N,'s')+cd(920,'<span style="opacity:.55;font-size:40px">Before</span><br>New lunch special!!',W)+cd(1160,'<span style="opacity:.55;font-size:40px">After</span><br><b style="font-weight:900">The Caesar people split and then regret splitting.</b><br>$12. Usually gone by 1.',LV)+sc(104,1545,880,54,'(made-up restaurant. I’d still order it.)')+LG(100,1620,320,I))}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    for d,x in D.items():
        open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}</style>'+st(x));g.goto('file:///home/claude/fm/tmp.html');g.wait_for_timeout(400);g.screenshot(path=f'out/{d}.png')
