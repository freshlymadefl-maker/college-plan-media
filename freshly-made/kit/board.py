import re,numpy as np
from PIL import Image,ImageFilter
from playwright.sync_api import sync_playwright
rng=np.random.default_rng(11);H=W=500
def noise(s): return np.asarray(Image.fromarray((rng.random((s,s))*255).astype('uint8')).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(5))).astype(float)/255
f=noise(9)*.65+noise(17)*.35;f=(f-f.min())/(f.max()-f.min())
st=np.array([[43,20,12],[92,42,18],[176,92,30],[232,160,74]],float);k=(np.clip((f-.28)/.42,0,1))*3;i=k.astype(int).clip(0,2);u=(k-i)[...,None]
Image.fromarray((st[i]*(1-u)+st[i+1]*u).astype('uint8')).save('img/s_tort.png')
F='file:///home/claude/fm/fonts/';css=eval('f'+re.search(r'css=f("""(?:.|\n)*?""")',open('render.py').read()).group(1))
q=lambda p:f'file:///home/claude/fm/{p}'
I='#1F1E24';N='#E6FF5C';LV='#DCC8F5';TP='#EDE6DC';BL='#A9C6D2';OR='#E8401C';WH='#FFFDF8'
B="font-family:'Inter Tight';font-weight:900;letter-spacing:-.045em;line-height:1.02;";Z="font-family:'Libre Caslon Condensed';font-style:italic;font-weight:600;letter-spacing:-.015em;line-height:1.05;"
h=lambda t,s='':f'<div style="margin:64px 0 24px"><span style="{B}font-size:58px">{t}</span><span style="{Z}font-size:50px;margin-left:20px">{s}</span></div>'
sw=lambda c,n,x,w,hh=230,ink=I:f'<div style="flex:{w};height:{hh}px;background:{c};color:{ink};border-radius:18px;padding:22px 22px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between;box-shadow:inset 0 0 0 2px rgba(31,30,36,.08)"><div style="{B}font-size:36px">{n}</div><div style="font:600 25px/1.2 \'Inter Tight\'">{x}</div></div>'
row=lambda *a:'<div style="display:flex;gap:16px;margin-bottom:16px">'+''.join(a)+'</div>'
opt=lambda n,L:f'<div style="margin-bottom:26px"><div style="{Z}font-size:42px;margin-bottom:12px">{n}</div><div style="display:flex;gap:16px">'+''.join(f'<div style="flex:1;height:170px;background:{c};border-radius:18px;padding:18px 22px;box-sizing:border-box;{B}font-size:56px;color:{k}">{l}<div style="font:600 24px/1.4 \'Inter Tight\';letter-spacing:0">{c}</div></div>' for l,c,k in L)+'</div></div>'
bx=lambda t,c,s,z=B,k=I:f'<div><span style="display:inline-block;background:{c};color:{k};padding:3px 14px 9px;{z}font-size:{s}px;white-space:nowrap">{t}</span></div>'
card=lambda bg,inner:f'<div style="position:relative;flex:1;height:588px;background:{bg};background-size:cover;background-position:center;border-radius:10px;overflow:hidden;padding:24px;box-sizing:border-box">{inner}</div>'
im=lambda p,s:f'<img src="{q(p)}" style="position:absolute;filter:drop-shadow(0 8px 10px rgba(31,30,36,.28));{s}">'
tx=lambda p,n,t:f'<div style="flex:1"><div style="height:190px;border-radius:18px;background:url({q(p)}) center/cover"></div><div style="{B}font-size:28px;margin-top:12px">{n}</div><div style="{Z}font-size:30px">{t}</div></div>'
import math
STAR=f'<g stroke="{OR}" stroke-width="13" stroke-linecap="round">'+''.join(f'<line x1="50" y1="50" x2="{50+42*math.cos(k*.7854):.1f}" y2="{50+42*math.sin(k*.7854):.1f}"/>' for k in range(8))+'</g>'
html=f'''<div id="b" style="width:1080px;box-sizing:border-box;padding:70px 60px 80px;background:{WH};color:{I}">
<div style="{B}font-size:104px">Freshly Made</div><div style="{Z}font-size:92px;margin-top:18px"><span style="display:inline-block;background:{N};padding:0 26px 14px 18px">the color board</span></div>
<div style="font:500 34px/1.35 'Inter Tight';margin-top:30px">Clean words. Clean background. The photo does the misbehaving.</div>
{h('Everyday colors','use these the most')}
{row(sw(WH,'Clean white','#FFFDF8',1),sw(TP,'Light taupe','#EDE6DC',1),sw(I,'Black','#1F1E24 words only',1,ink=WH))}
{row(sw(N,'Citron','#E6FF5C',1),sw(LV,'Light purple','#DCC8F5',1),sw(BL,'Dusty blue','#A9C6D2',1))}
{h('Accent','a little goes a long way')}
{row(sw(OR,'Blood orange','#E8401C  one small thing per post, sometimes',1,130,WH))}
{h('How much of each')}
<div style="display:flex;height:96px;border-radius:18px;overflow:hidden;box-shadow:inset 0 0 0 2px rgba(31,30,36,.1)">{''.join(f'<div style="flex:{w};background:{c};box-shadow:inset 0 0 0 1px rgba(31,30,36,.06)"></div>' for c,w in [(WH,24),(TP,18),(N,18),(LV,16),(BL,12),(I,8),(OR,4)])}</div>
{h('In real life')}
<div style="display:flex;gap:20px;margin-bottom:20px">
{card(f"url({q('out/Flirt-1.png')})",'')}
{card(TP,bx('Post it',WH,78)+bx('before you fix it.',N,62,Z)+im('cut/heels_c.png','width:390px;right:20px;bottom:30px')+f'<svg width="62" height="62" viewBox="0 0 100 100" style="position:absolute;right:30px;top:40px">{STAR}</svg>')}
</div><div style="display:flex;gap:20px;margin-bottom:20px">
{card(LV,bx('3 captions',WH,74)+bx('that aren’t boring',I,58,Z,WH)+im('cut/cup_c.png','width:210px;right:44px;bottom:-125px'))}
{card(BL,bx('Raise',WH,84)+bx('your prices.',N,74,Z)+im('cut/disco2_c.png','width:270px;right:24px;bottom:28px'))}
</div><div style="display:flex;gap:20px">
{card(N,bx('Hot take:',I,64,B,WH)+bx('put your hours',WH,58,Z)+bx('in your bio.',WH,58,Z)+im('cut/cheers_c.png','width:330px;right:-10px;bottom:-110px'))}
{card(WH,bx('Yes, we’re',LV,72)+bx('open Sunday.',OR,68,Z,WH)+im('cut/tacos_c.png','width:290px;right:40px;bottom:26px')+'<div style="position:absolute;inset:0;border-radius:10px;box-shadow:inset 0 0 0 2px rgba(31,30,36,.12)"></div>')}
</div>
{h('Textures','in the photos, pink too')}
<div style="display:flex;gap:16px">{tx('img/b_disco.jpg','Disco','all the time')}{tx('img/s_iri.png','Iridescent','often')}{tx('img/s_pink.jpg','Tinsel + sparkle','often')}</div>
<div style="display:flex;gap:16px;margin-top:26px">{tx('img/b_leo.jpg','Cheetah','now and then')}{tx('img/s_tort.png','Tortoiseshell','now and then')}{tx('img/v_fries.jpg','Real life','always')}</div>
{h('Words')}
<div style="{B}font-size:110px">Fat and clean</div><div style="{Z}font-size:112px">skinny and a little flirty</div>
</div>'''
open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}</style>{html}')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1400});g.goto('file:///home/claude/fm/tmp.html');g.wait_for_timeout(500);g.locator('#b').screenshot(path='send/Color Board.png')
