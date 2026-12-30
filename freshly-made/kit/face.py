import re,glob,os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from playwright.sync_api import sync_playwright
src=open('render.py').read();css=re.search(r'css=f"""(.*?)"""',src,re.S)[1].replace('{F}','file:///home/claude/fm/fonts/').replace('{{','{').replace('}}','}')
S='/home/claude/fm/fonts/scr/'
for n,p in {'Cas':'fontsource-libre-caslon-condensed/package/files/libre-caslon-condensed-latin-600-italic.woff2','CasL':'fontsource-libre-caslon-condensed/package/files/libre-caslon-condensed-latin-400-italic.woff2','Ins':'fontsource-instrument-serif/package/files/instrument-serif-latin-400-italic.woff2','Bor':'fontsource-borel/package/files/borel-latin-400-normal.woff2'}.items(): css+=f"@font-face{{font-family:{n};src:url(file://{S}{p})}}"
css+="@font-face{font-family:Dos;src:url(file:///home/claude/fm/fonts/dosis800.woff2)}"
# plush texture
rng=np.random.default_rng(4);H,W=1350,1080;n=rng.standard_normal((H,W));a=nd.gaussian_filter(n,(5,.9));b=nd.gaussian_filter(rng.standard_normal((H,W)),(1.1,4));m=nd.gaussian_filter(rng.standard_normal((H,W)),60);t=a/a.std()*.55+b/b.std()*.3;sh=nd.gaussian_filter(t,1);k=(1+.10*sh+.035*m/m.std()+.03*n)[...,None]
for q,cc in dict(orch=(221,147,230),blue=(154,184,194),cream=(250,240,222)).items(): Image.fromarray((np.clip(np.array(cc)/255*(1+(k-1)*(.55 if q!='cream' else .3)),0,1)*255).astype('uint8')).save(f'cut/plush_{q}.png')
ns={'INK':'#2B2A3A'};s=open('gen2.py').read();i=s.index('from logo import');exec(s[i:s.index('def foot(',i)],ns);LG=ns['LG']
def tx(x,y,sz,t,f,c='#FFF8EA',w=900,r=0,ls=None,it=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;font:{it} {w} {sz}px/1 \'{f}\';letter-spacing:{(-sz*.05 if f=="Inter Tight" else -sz*.025) if ls is None else ls}px;color:{c};white-space:nowrap;transform:rotate({r}deg);transform-origin:left;">{t}</div>'
def im(n,x,y,w,r): return f'<img src="file:///home/claude/fm/cut/{n}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);filter:drop-shadow(0 12px 16px rgba(43,42,58,.4))">'
pts='50,3 62,38 98,38 69,59 80,95 50,73 20,95 31,59 2,38 38,38'
star=f'<svg viewBox="-6 -6 112 112" width="430" style="position:absolute;left:640px;top:690px;transform:rotate(12deg);filter:drop-shadow(0 12px 16px rgba(43,42,58,.4))"><defs><clipPath id="s"><polygon points="{pts}"/></clipPath></defs><polygon points="{pts}" fill="#fffdf8" stroke="#fffdf8" stroke-width="7" stroke-linejoin="round"/><g clip-path="url(#s)">'+''.join(f'<rect x="{x}" y="0" width="7" height="100" fill="{"#E6FF5C" if x%14 else "#FF7A6B"}"/>' for x in range(0,105,7))+'</g></svg>'
def sk(x,y,sz,t,c='#FFF8EA'): return tx(x,y,sz,t,'Cas',c,600,0,-sz*.03).replace('rotate(0deg)','scaleX(.80)')
star2=star.replace('width="430"','width="235"').replace('left:640px;top:690px;transform:rotate(12deg)','left:828px;top:668px;transform:rotate(14deg)')

hl=lambda t,bg:f'<span style="background:{bg};padding:0 26px 10px 14px;margin-left:-14px;display:inline-block;line-height:.98">{t}</span>'
def cov(q,ink,box,st): return f'<div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:url(file:///home/claude/fm/cut/plush_{q}.png)">'+im('disco2_c.png',790,40,250,8)+star2.replace('#FF7A6B',st)+im('cheers_c.png',560,830,540,-4)+im('cup_c.png',95,870,320,-10)+tx(56,110,190,'5 posts','Inter Tight',ink)+sk(68,300,180,'that don’t need',ink)+tx(50,470,212,'your face','Inter Tight',ink,it='italic',ls=-12)+sk(72,690,165,hl('or a ring light',box),'#2B2A3A')+LG(56,30,340,ink)+'</div>'

G=ns['G'];I='#2B2A3A';N='#E6FF5C';O='#DD93E6';B='#9AB8C2';C='#FFF8EA'
def pg(q,body): return f'<div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:{q if q[0]=="#" else "url(file:///home/claude/fm/cut/plush_"+q+".png)"};color:{I}">{body}</div>'
ar=lambda c=I:f'<svg width="92" height="36" viewBox="0 0 92 36" style="position:absolute;right:64px;top:112px" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18H86M70 4l17 14-17 14"/></svg>'
ph=lambda k,x,y,w,h,r,pos='center':f'<img src="file:///home/claude/fm/img/{k}.jpg" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;object-position:{pos};border:16px solid #fffdf8;box-sizing:border-box;transform:rotate({r}deg);box-shadow:0 12px 22px rgba(43,42,58,.3)">'
def sl(q,n,a,b,do,note,bx,pic,nw=640):
    return pg(q,pic+f'<div style="position:absolute;left:60px;top:64px;background:{bx};padding:0 30px 8px;font:900 120px/1.1 \'Inter Tight\';letter-spacing:-5px">{n}</div>'
     +tx(56,232,168,a,'Inter Tight',I)+sk(66,398,176,b,I)
     +f'<div style="position:absolute;left:64px;top:622px;width:900px;font:600 50px/1.28 \'Inter Tight\';letter-spacing:-1.2px">{do}</div>'
     +f'<div style="position:absolute;left:60px;top:846px;width:{nw}px;box-sizing:border-box;background:#fffdf8;padding:30px 38px 40px;transform:rotate(-2deg);box-shadow:0 10px 22px rgba(43,42,58,.22)"><div style="font:800 32px/1 \'Inter Tight\';margin-bottom:16px">Write this on it</div><div style="font:italic 400 80px/1.0 Ins;letter-spacing:-1.4px">{note}</div></div>'
     +LG(56,1246,330,I)+ar())
D=[cov('orch',I,N,B)+'',
 sl('cream',1,'What $25','gets you','Put $25 worth of your stuff on a table. Take one photo from above.','yes, all of this.<br>yes, $25.',O,ph('v_taco',716,800,440,540,6)),
 sl('blue',2,'The ugly','middle part','Catch something half done. Frosting on the ceiling counts.','don’t panic. it always looks like this first.',N,ph('v_mess',716,800,430,540,-5,'42% 50%')),
 sl('orch',3,'The question','you’re sick of','No photo at all. Plain background, big words, done.','yes, we’re open Sunday.<br>yes, this one.',N,im('disco2_c.png',745,870,400,8)),
 sl('cream',4,'The usual','order','Photograph the thing your favorite regular always gets.','she’s never even looked at the menu.',O,im('cup_c.png',745,850,310,8)),
 sl('blue',5,'This','or that','Two of your things, side by side. Let people fight about it nicely.','pick one.<br>choose wisely.',N,im('cup_c.png',575,985,235,-8)+im('cheers_c.png',770,905,400,4),500),
 pg('orch',tx(56,120,200,'Your face','Inter Tight',I,it='italic',ls=-11)+sk(66,330,196,'has the day off.',I)+f'<div style="position:absolute;left:64px;top:610px;background:{N};padding:20px 34px 28px;font:800 60px/1.16 \'Inter Tight\';letter-spacing:-2px">Save this for the next time<br>you’d rather not be seen.</div>'+f'<div style="position:absolute;left:66px;top:830px;width:560px;font:italic 400 74px/1.04 Ins;letter-spacing:-1.2px">send it to a shop owner who’s scared of the front camera.</div>'+im('cheers_c.png',600,800,540,-4)+LG(56,1246,330,I))]
D[0]=D[0][:-6]+ar()+'</div>' if False else D[0]
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,h,(w,hh) in [(f'Faceless-{i+1}',h,(1080,1350)) for i,h in enumerate(D)]:
        g=b.new_page(viewport={'width':w,'height':hh});open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}body{{margin:0}}</style>{h}');g.goto('file:///home/claude/fm/tmp.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(700);__import__('safe').fix(g) if n.endswith('-1') else None;g.screenshot(path=f'out/{n}.png')
