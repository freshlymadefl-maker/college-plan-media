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

def sl(bg,n,head,body,ui,last=False): return (bg,f'<div style="position:absolute;left:88px;top:60px;font:400 250px/1 \'Abril Fatface\';color:{I}">{n}</div>'+f'<div style="position:absolute;left:92px;top:350px;width:896px;font:900 100px/1.04 \'Inter Tight\';letter-spacing:-4.2px;color:{I}">{head}</div>'+ui+t2(92,1010,880,52,body,600,1.3)+LG(92,1246,320,I)+ar)
box=lambda y,ht,b,c=W:f'<div style="position:absolute;left:92px;top:{y}px;width:896px;height:{ht}px;box-sizing:border-box;background:{c};border-radius:34px;box-shadow:0 14px 40px rgba(31,30,36,.13);padding:38px 48px;font:700 50px/1.35 \'Inter Tight\';letter-spacing:-.025em;color:{I}">{b}</div>'
dim=lambda t:f'<span style="opacity:.5;font-weight:600">{t}</span>'
thumb=lambda i,c,x:f'<div style="position:absolute;left:{48+i*272}px;top:44px;width:254px;height:262px;border-radius:14px;background:{c};display:flex;align-items:center;justify-content:center;font:italic 600 50px/1.05 \'Libre Caslon Condensed\';text-align:center">{x}</div>'
D={'Midnight':[
(TP,im('img/v_confetti.jpg',0,0,1080,1350,'center 70%','filter:brightness(1.06)')+bx(92,90,128,'5 things to fix',W)+bx(92,240,128,'before midnight',N,'s')+bx(92,1110,66,'(on your Instagram)',LV,'s')+f'<div style="position:absolute;left:640px;top:1222px;width:350px;height:88px;background:{W};border-radius:50px"></div>'+LG(668,1234,294,I)),
sl(LV,1,'Tap your own link.','If it still goes to the Black Friday sale, that’s your first one.',box(620,300,'yourshop.com<br>'+dim('BLACK FRIDAY: 20% OFF')+f'<br><span style="background:{OR};color:{W};padding:2px 18px">it’s December 31</span>')),
sl(TP,2,'Unpin the old stuff.','If the first thing people see is a 2024 giveaway, they’ll wonder if you closed.',box(620,350,thumb(0,N,'giveaway!<br>2024')+thumb(1,LV,'we’re<br>hiring')+thumb(2,BL,'happy<br>fall'))),
sl(BL,3,'Check your hours.','Instagram, Facebook and Google. Somebody’s driving over on January 2 either way.',box(620,320,f'Thursday {dim("open? closed?")}<br>Friday {dim("who knows")}<br>Saturday {dim("ask Facebook")}')),
sl(N,4,'Open your message requests.','That’s where Instagram puts messages from people you don’t follow. Some of them want to buy things.',box(620,300,f'Hi! Do you do custom orders?<br>{dim("11 weeks ago")}<br>Hello?')),
sl(W,5,'Find your 3 best posts of 2026.','Write down what they have in common. Make more of that in January.',box(620,350,thumb(0,TP,'the<br>mess')+thumb(1,TP,'the<br>mess')+thumb(2,TP,'the<br>mess'),LV)),
(LV,bx(92,90,130,'Done. Now go',W)+bx(92,242,140,'get dressed.',N,'s')+t2(92,470,860,56,'Save this if you’re reading it at a party. Send it to the friend who’s reading it at a party.',700)+im('img/v_confetti.jpg',92,760,896,430,'center 88%','border-radius:34px;filter:brightness(1.06)')+LG(92,1246,320,I))],
'NextYear':[(TP,im('ph/10990053.jpg',0,0,1080,1350,'center 60%','filter:brightness(1.12)')+bx(92,90,92,'You said you’d',W)+bx(92,198,92,'start posting',W)+bx(92,306,120,'“next year.”',LV,'s')+bx(92,1040,128,'It’s in 6 hours.',N)+LG(660,1236,330,W))]}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for d,L in D.items():
        for n,(c,h) in enumerate(L,1):
            open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}</style><div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:{c}">{h}</div>');g.goto('file:///home/claude/fm/tmp.html');g.wait_for_timeout(400);safe.fix(g);g.screenshot(path=f'out/{d}-{n}.png')
