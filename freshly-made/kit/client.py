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
D={'Makeover':[
(TP,im('ph/5922472.jpg',0,0,1080,1350,'center 80%')+bx(92,90,132,'Same shoes.',W)+bx(92,244,124,'Better caption.',N,'s')+LG(92,1236,340,I)+ar),
(BL,bx(92,80,104,'Before',W)+card(290,520,'New arrivals are here!!<br>So excited for these!<br>Come see us!<br><br><span style="opacity:.55">#shoes #cute #shoplocal</span>')+note(560,250,'what are they?',4)+note(110,850,'how much?',-4)+note(470,960,'how do I get them?',3)+sc(92,1120,800,56,'(made-up shop. very real problem.)')+ar),
(LV,bx(92,80,104,'After',N)+card(290,730,'<b style="font-weight:900">The gold heels you can actually dance in.</b><br><br>$68. Sizes 6 to 10, and we got one box of each.<br><br>Want yours held? Comment GOLD with your size.')+sc(92,1090,880,72,'now I need the gold heels.')+LG(92,1236,340,I)+ar),
(W,bx(92,80,104,'What changed',LV)+row(290,'The good part went first.','People see one line before they decide to keep reading.',1)+row(560,'The price is right there.','A lot of people won’t ask. They’ll just keep scrolling.',2)+row(830,'There’s one thing to do.','Not “link in bio, DM us, stop by, tag a friend.”',3)+LG(92,1236,340,I)+ar),
(N,bx(92,90,112,'Got a “new',W)+bx(92,218,112,'arrivals!!” friend?',W)+sc(92,420,880,104,'send her this.<br>she’ll forgive you.')+t2(92,720,860,54,'And if you’d rather hand the whole thing to somebody else, hi. This is what I do.')+LG(92,1236,340,I))],
'OneClient':[
(LV,im('ph/33776446.jpg',0,0,1080,1350,'center 70%')+bx(92,90,112,'I have room for',W)+bx(92,220,138,'one new client.',N,'s')+LG(92,1236,340,W)+arw),
(TP,bx(92,80,104,'What I’d take',W)+bx(92,200,112,'off your plate',LV,'s')+''.join(tick(410+k*146,a) for k,a in enumerate(['the ideas','the designs','the captions','the scheduling','the 11 PM panic']))+LG(92,1236,340,I)+ar),
(N,bx(92,80,112,'It might be you if',W)+t2(92,290,900,60,'You own a small business.',900)+t2(92,400,880,60,'You’re great at it.',900)+t2(92,510,960,56,'Your last post says “Happy Fall.”',900,1.15)+sc(92,740,900,100,'DM me the word “seat.”')+t2(92,880,860,50,'I’ll ask you a few questions and tell you how it works. No sales pitch, no weird funnel.')+LG(92,1236,340,I))]}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for d,L in D.items():
        for n,(c,h) in enumerate(L,1):
            open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}</style><div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:{c}">{h}</div>');g.goto('file:///home/claude/fm/tmp.html');g.wait_for_timeout(400);safe.fix(g);g.screenshot(path=f'out/{d}-{n}.png')
