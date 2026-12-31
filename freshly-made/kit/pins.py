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

hd=lambda y,sz,t:f'<div style="position:absolute;left:92px;top:{y}px;width:896px;font:900 {sz}px/1.06 \'Inter Tight\';letter-spacing:{-sz*.042:.1f}px;color:{I}">{t}</div>'
def job(bg,n,head,me,you,ph,pos,chip=N):
    lab=lambda y,s,c:f'<div style="position:absolute;left:92px;top:{y}px;background:{c};color:{I};font:italic 600 60px/1.05 \'Libre Caslon Condensed\';padding:2px 22px 12px 18px;white-space:nowrap">{s}</div>'
    H=478
    from PIL import Image as _I
    w,h=_I.open(ph).size;z=pos.get('z',1);sw=896*z;k=sw/w
    pic=f'<div style="position:absolute;left:92px;top:750px;width:896px;height:{H}px;border-radius:34px;overflow:hidden"><img src="{q(ph)}" style="position:absolute;width:{sw}px;left:{-pos.get("x",0)*sw}px;top:{-pos["y"]*h*k}px"></div>'
    return (bg,f'<div style="position:absolute;right:92px;top:78px;font:400 130px/1 \'Abril Fatface\';color:{I}">{n}</div>'+hd(86,88,head)+lab(214,'What I do',chip)+t2(92,300,896,47,me,600,1.27)+lab(510,'What you do',W)+t2(92,596,896,47,you,600,1.27)+pic+LG(92,1262,320,I)+ar)
D={'HiLauren':[
(TP,im('img/m_lauren_crop.jpg',0,0,1080,1350,'center','filter:brightness(1.07)')+bx(92,1010,138,'Hi, I’m Lauren.',W)+bx(92,1168,96,'Nice to meet you.',N,'s')+arw),
(LV,bx(92,90,104,'The short version',W)+''.join(sc(92,300+k*200,900,96,a)+t2(96,408+k*200,880,46,b_,600,1.2) for k,(a,b_) in enumerate([('Florida.','It’s hot. I’m fine.'),('10+ years at this.','Social media. I’ve seen things.'),('Iced coffee.','Year-round. See “Florida.”'),('Small businesses.','My favorite people to post about.')]))+LG(92,1246,320,I)+ar),
(TP,bx(92,90,104,'What you’ll',W)+bx(92,212,112,'get around here',N,'s')+''.join(tick(430+k*150,a) for k,a in enumerate(['10-second fixes','captions you can steal','jokes about all of it','no gatekeeping','a martini, occasionally']))+LG(92,1246,320,I)+ar),
(N,bx(92,90,92,'Want to do it yourself?',W)+sc(92,240,900,92,'Great. Stay here.<br>I’ll tell you everything.')+bx(92,560,92,'Want to hand it over?',W)+sc(92,710,940,88,'Also great. It’s my job.')+t2(92,850,880,56,'DM me “martini” and tell me what you sell.',800)+LG(92,1246,320,I))],
'WhatSMM':[
(TP,im('ph/31012861.jpg',0,0,1080,1350,'center 80%')+bx(92,90,108,'What does a social',W)+bx(92,216,108,'media manager',W)+bx(92,342,138,'actually do?',N,'s')+LG(660,1240,320,W)),
(LV,bx(92,90,104,'What people think',W)+sc(92,330,900,150,'posts a photo.')+sc(92,520,900,150,'goes to lunch.')+t2(92,800,880,58,'I mean, I do go to lunch.<br>But a few things happen first.',700)+LG(92,1246,320,I)+ar),
job(TP,1,'I get to know you.','Send you a short form, then get on a call. Your brand, your customers, your goals, and what’s been driving you crazy.','A little homework. Send me your logo, your photos, and who’s on your team.','ph/10397367.jpg',{'y':.27}),
job(BL,2,'I build your plan.','Map out what we’re posting and why, based on everything you told me on that call.','Read it over. Nothing gets made until you give it a thumbs-up.','ph/38993361.jpg',{'y':.565}),
job(LV,3,'I make the posts.','Turn your photos and behind-the-scenes clips into a full calendar. It’s about 90% done for you.','The other 10%. Grab the quick in-the-moment stuff only you can get.','ph/36866901.jpg',{'y':.24}),
job(TP,4,'You approve it.','Send you the whole schedule, photos and captions, before anything goes up.','Comment right on the post if you want a change. I fix it. You say yes.','ph/29177217.jpg',{'y':.24}),
job(BL,5,'I run the page.','Post it all, answer comments and messages, and set up auto replies for the questions you get every day.','Run your business. Look at your phone for fun, if you remember how.','ph/14050805.jpg',{'y':.178}),
job(LV,6,'We talk monthly.','Show you your numbers in plain English. What worked, what didn’t, and what we’re changing.','Tell me what’s coming up, and what you want more of.','ph/6983004.jpg',{'y':.09}),
(N,bx(92,90,130,'And then, yes,',W)+bx(92,242,146,'lunch.',LV,'s')+t2(92,500,880,64,'Do it yourself? I show you how, right here.',800,1.2)+t2(92,700,880,64,'Rather have your evenings back? DM me “martini.”',800,1.2)+LG(92,1246,320,I))]}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for d,L in D.items():
        for n,(c,h) in enumerate(L,1):
            open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}</style><div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:{c}">{h}</div>');g.goto('file:///home/claude/fm/tmp.html');g.wait_for_timeout(400);safe.fix(g);g.screenshot(path=f'out/{d}-{n}.png')
