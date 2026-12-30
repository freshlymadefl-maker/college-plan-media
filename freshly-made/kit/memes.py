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
lab=lambda x,y,sz,t,c=I:f'<div style="position:absolute;left:{x}px;top:{y}px;font:italic 600 {sz}px/1.04 \'Libre Caslon Condensed\';letter-spacing:{-sz*.018:.1f}px;color:{c}">{t}</div>'
heart=lambda x,y,w,n:f'<div style="position:absolute;left:{x}px;top:{y}px;display:flex;align-items:center;gap:18px;background:{W};padding:12px 30px 14px 24px;border-radius:70px"><svg width="{w}" height="{w}" viewBox="0 0 24 24"><path fill="{OR}" d="M12 21S2.5 14.8 2.5 8.4C2.5 5.4 4.8 3.3 7.4 3.3c1.9 0 3.6 1 4.6 2.7 1-1.7 2.7-2.7 4.6-2.7 2.6 0 4.9 2.1 4.9 5.1C21.5 14.8 12 21 12 21z"/></svg><span style="font:900 {int(w*1.05)}px/1 \'Inter Tight\';letter-spacing:-.04em;color:{I}">{n}</span></div>'
im=lambda p,x,y,w,h,pos,ex='':f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden"><div style="position:absolute;inset:-60px;background:url({q(p)}) {pos}/cover;{ex}"></div></div>'
rows=['a new color palette','47 Reel ideas','a color-coded calendar','a whole new personality']
G={'MemeLikes':(TP,im('img/v_coupes.jpg',0,0,1080,672,'center 62%')+bx(60,56,84,'The post I spent',W)+bx(60,152,96,'3 hours on',LV,'s')+heart(760,530,72,'4')+im('ph/14866627.jpg',0,684,1080,666,'40% 96%','transform:rotate(-9deg) scale(1.75) translate(-60px,-70px);filter:blur(7px) brightness(1.12) saturate(1.1)')+bx(60,740,84,'A blurry photo',W)+bx(60,836,96,'of my fries',N,'s')+heart(690,1206,72,'212')+LG(92,1240,330,W)),
'MemePlan':(BL,im('ph/29554544.jpg',0,0,1080,1350,'center 60%','filter:brightness(1.12) contrast(1.04)')+bx(60,70,104,'I don’t have',W)+bx(60,190,104,'a content plan.',W)+bx(60,1000,100,'I have 4,000',N,'s')+bx(60,1112,100,'screenshots.',N,'s')+f'<div style="position:absolute;left:640px;top:1236px;width:350px;height:86px;background:{W};border-radius:50px"></div>'+LG(668,1246,294,I)),
'MemeNah':(LV,lab(66,66,84,'11 PM, planning my own page:')+''.join(f'<div style="position:absolute;left:92px;top:{190+k*104}px;width:64px;height:64px;border:7px solid {I};box-sizing:border-box;background:{W}"><svg viewBox="0 0 100 100" width="84" height="84" style="position:absolute;left:-6px;top:-24px" fill="none" stroke="{OR}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"><path d="M16 56L40 80L92 12"/></svg></div><div style="position:absolute;left:190px;top:{188+k*104}px;font:900 66px/1 \'Inter Tight\';letter-spacing:-.045em;color:{I}">{r}</div>' for k,r in enumerate(rows))+im('ph/32459232.jpg',0,640,1080,710,'center 22%','filter:brightness(1.08)')+bx(60,690,84,'8 AM:',W,'s')+f'<div style="position:absolute;left:60px;top:1040px;background:{N};color:{I};font:900 190px/1 \'Inter Tight\';letter-spacing:-9px;padding:0 40px 30px 32px">nah.</div>'+LG(660,1250,330,W))}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for n,(c,h) in G.items():
        open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}</style><div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:{c}">{h}</div>');g.goto('file:///home/claude/fm/tmp.html');g.wait_for_timeout(400);safe.fix(g);g.screenshot(path=f'out/{n}-1.png')
