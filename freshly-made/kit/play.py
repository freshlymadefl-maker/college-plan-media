# "Play with it" carousels: one wide strip per deck, cut into 1080x1350 slides
import re,sys,os
from PIL import Image
from playwright.sync_api import sync_playwright
s=open('face.py').read();exec(s[:s.index("D=[cov(")].replace("from playwright.sync_api import sync_playwright",""))
im_=im
I='#2B2A3A';N='#E6FF5C';O='#DD93E6';B='#9AB8C2';C='#FFF8EA';K='#FF6F5E'
ST='filter:drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 7px 7px rgba(43,42,58,.35))'
IC=dict(
coffee='<path d="M118 8L104 60" stroke="#FF6F5E" stroke-width="11" stroke-linecap="round"/><path d="M48 56H152L138 190H62Z" fill="#C98E62"/><path d="M50 74H150L146 110Q100 128 54 110Z" fill="#F6E3C8"/><rect x="66" y="82" width="28" height="28" rx="6" fill="#fff" opacity=".6" transform="rotate(-12 80 96)"/><rect x="104" y="92" width="28" height="28" rx="6" fill="#fff" opacity=".55" transform="rotate(14 118 106)"/><rect x="40" y="46" width="120" height="16" rx="8" fill="#2B2A3A"/>',
fries='<g fill="#FFD25E" stroke="#E9A93A" stroke-width="3"><rect x="50" y="34" width="17" height="100" rx="3" transform="rotate(-9 58 90)"/><rect x="70" y="16" width="17" height="110" rx="3" transform="rotate(-3 78 70)"/><rect x="91" y="26" width="17" height="100" rx="3"/><rect x="112" y="12" width="17" height="110" rx="3" transform="rotate(4 120 70)"/><rect x="133" y="34" width="17" height="100" rx="3" transform="rotate(10 141 90)"/></g><path d="M36 92Q100 124 164 92L150 190H50Z" fill="#FF6F5E"/><path d="M70 130Q100 150 130 130" stroke="#FFF8EA" stroke-width="8" fill="none" stroke-linecap="round"/>',
taco='<path d="M22 150Q28 56 104 52Q180 56 184 150Z" fill="#E9A93A"/><path d="M30 108Q44 78 58 92Q66 60 86 74Q100 46 118 70Q140 56 146 86Q166 80 172 112Q150 130 100 120Q54 128 30 108Z" fill="#8CBF5A"/><g fill="#FF6F5E"><circle cx="66" cy="96" r="11"/><circle cx="110" cy="84" r="12"/><circle cx="148" cy="102" r="10"/></g><path d="M14 162Q22 88 100 90Q178 88 186 162Q100 176 14 162Z" fill="#FFD27A"/>',
donut='<circle cx="100" cy="104" r="80" fill="#E3AE74"/><path d="M100 30C146 30 174 62 172 102C170 122 156 112 148 126C140 142 126 130 112 142C98 154 84 136 70 144C54 150 48 130 38 126C26 118 26 60 100 30Z" fill="#DD93E6"/><circle cx="100" cy="98" r="24" fill="#FFF8EA"/><g stroke-width="8" stroke-linecap="round"><path d="M62 74l12 8" stroke="#E6FF5C"/><path d="M96 50h13" stroke="#fff"/><path d="M134 70l-6 12" stroke="#FF6F5E"/><path d="M144 106l-12 2" stroke="#fff"/><path d="M58 112l12-4" stroke="#FF6F5E"/></g>')
def ic(k,x,y,w,r=0,sty=ST): return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200" fill="none" style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);{sty}">{IC[k]}</svg>'
bg=lambda q,n:''.join(f'<div style="position:absolute;left:{i*1080}px;top:0;width:1081px;height:1350px;background:url(file:///home/claude/fm/cut/plush_{q}.png);{"transform:scaleX(-1)" if i%2 else ""}"></div>' for i in range(n))
bx=lambda x,y,sz,t,c,f='Ins',r=0:f'<div style="position:absolute;left:{x}px;top:{y}px;background:{c};padding:{"4px 26px 18px 22px" if f!="Inter Tight" else "2px 24px 12px 20px"};font:{"italic 400" if f=="Ins" else "italic 600" if f=="Cas" else "900"} {sz}px/1.02 \'{f}\';letter-spacing:{-sz*(.05 if f=="Inter Tight" else .018):.1f}px;color:{I};white-space:nowrap;transform:rotate({r}deg)">{t}</div>'
def path(p,c,w=15,r=46):  # rounded right-angle line through points
    d=f'M{p[0][0]} {p[0][1]}'
    for a,b,e in zip(p,p[1:],p[2:]):
        q=lambda m,n:min(1,r/max(1,abs(m[0]-n[0])+abs(m[1]-n[1])))
        k=min(r,abs(a[0]-b[0])/2+abs(a[1]-b[1])/2,abs(e[0]-b[0])/2+abs(e[1]-b[1])/2)
        u=lambda m:(b[0]+(m[0]-b[0])/max(1,abs(m[0]-b[0])+abs(m[1]-b[1]))*k,b[1]+(m[1]-b[1])/max(1,abs(m[0]-b[0])+abs(m[1]-b[1]))*k)
        s1,s2=u(a),u(e);d+=f'L{s1[0]:.0f} {s1[1]:.0f}Q{b[0]} {b[1]} {s2[0]:.0f} {s2[1]:.0f}'
    d+=f'L{p[-1][0]} {p[-1][1]}'
    return f'<path d="{d}" stroke="#fffdf8" stroke-width="{w+12}"/><path d="{d}" stroke="{c}" stroke-width="{w}"/>'
svg=lambda n,b:f'<svg width="{n*1080}" height="1350" fill="none" stroke-linecap="round" style="position:absolute;left:0;top:0">{b}</svg>'
W={}
# 1 follow the line
Y=[500,690,880,1070]
L=[('coffee',K,[(960,Y[0]),(1290,Y[0]),(1290,980),(1700,980),(1700,440),(2380,440),(2380,Y[2]),(3330,Y[2])]),
('fries',O,[(960,Y[1]),(1420,Y[1]),(1420,330),(2060,330),(2060,1120),(2700,1120),(2700,Y[0]),(3330,Y[0])]),
('taco',I,[(960,Y[2]),(1180,Y[2]),(1180,1150),(1880,1150),(1880,640),(2540,640),(2540,Y[3]),(3330,Y[3])]),
('donut',N,[(960,Y[3]),(1560,Y[3]),(1560,560),(2220,560),(2220,930),(2900,930),(2900,Y[1]),(3330,Y[1])])]
ans={0:('fries','what $25 gets you'),1:('donut','your regular’s usual order'),2:('coffee','the ugly middle part'),3:('taco','the question you’re sick of')}
W['Snack']=(4,bg('blue',4)+svg(4,''.join(path(p,c) for _,c,p in L))
 +tx(56,110,176,'Pick a snack.','Inter Tight',I)+bx(62,300,92,'it decides what you post today',C)+''.join(ic(k,790+(14 if i==0 else 0),Y[i]-(78 if i==0 else 88),160 if i==0 else 184,[-6,5,-4,8][i]) for i,k in enumerate(['coffee','fries','taco','donut']))
 +tx(64,560,64,'follow','Inter Tight',I)+sk(64,622,84,'your line',I)+tx(64,720,64,'and swipe','Inter Tight',I)+LG(56,1246,330,I)
 +bx(1150,110,96,'no switching snacks.',N)+bx(2250,110,96,'almost there…',O)
 +tx(3296,110,140,'You’re posting:','Inter Tight',I)+''.join(ic(k,3290,Y[i]-90,170,[-6,5,-4,8][i])+bx(3480,Y[i]-52,72,t,C) for i,(k,t) in ans.items())+bx(3300,1200,72,'what did you get? tell me.',N,'Ins',-1.5))
# 2 hold the dots
def glass(l):
    top=250+(1-l)*560;x=lambda y,sd:(540-250+(y-200)*.075) if sd else (540+250-(y-200)*.075)
    liq=f'<path d="M{x(top,1):.0f} {top:.0f}Q540 {top+26:.0f} {x(top,0):.0f} {top:.0f}L{x(810,0):.0f} 810Q540 850 {x(810,1):.0f} 810Z" fill="#B97A4E"/><path d="M{x(top,1):.0f} {top:.0f}Q540 {top+26:.0f} {x(top,0):.0f} {top:.0f}L{x(min(810,top+130),0):.0f} {min(810,top+130):.0f}Q540 {min(815,top+215):.0f} {x(min(810,top+130),1):.0f} {min(810,top+130):.0f}Z" fill="#F1D9BA"/>' if l>.02 else ''
    ice=''.join(f'<rect x="{a}" y="{min(b0+top,h):.0f}" width="104" height="104" rx="20" fill="#fff" opacity=".55" transform="rotate({r} {a+52} {min(b0+top,h)+52:.0f})"/>' for a,b0,r,h in [(350,26,-12,700),(480,60,9,712),(610,20,18,690)])
    return f'<svg width="1080" height="900" viewBox="0 0 1080 900" fill="none" style="position:absolute;left:0;top:352px;filter:drop-shadow(0 16px 18px rgba(43,42,58,.28))"><path d="M640 20L560 780" stroke="{K}" stroke-width="30" stroke-linecap="round"/>{liq}{ice}<path d="M286 150L338 840Q540 890 742 840L794 150" fill="rgba(255,255,255,.16)" stroke="#fffdf8" stroke-width="16" stroke-linejoin="round"/><path d="M350 260L378 700" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".7"/></svg>'
days=[('Hold the dots + slide',1,'watch my motivation this week'),('Monday',1,'new planner. new pens. new me.'),('Tuesday',.8,'posted one thing. iconic.'),('Wednesday',.58,'opened the app. closed the app.'),('Thursday',.36,'what is a caption'),('Friday',.15,'posted my lunch. it counts.'),('Saturday',0,'who?'),('Sunday',1,'okay THIS week.')]
W['Motivation']=(8,bg('orch',8)+''.join(f'<div style="position:absolute;left:{i*1080}px;top:0;width:1080px;height:1350px;overflow:hidden">'+glass(l)+tx(56,84,150 if i else 104,d,'Inter Tight',I)+bx(60,250 if i else 214,82,t,N if i in(0,7) else C)+LG(56,1256,310,I)+'</div>' for i,(d,l,t) in enumerate(days)))
# 3 reveal
os.makedirs('play',exist_ok=True);im=Image.open('img/v_fries.jpg').convert('RGB').resize((1080,1350))
PX=[8,12,18,27,40,64,0]
for i,p in enumerate(PX): (im.resize((p,round(p*1.25)),Image.BOX).resize((1080,1350),Image.NEAREST) if p else im).save(f'play/px{i}.png')
W['Strategy']=(7,''.join(f'<div style="position:absolute;left:{i*1080}px;top:0;width:1080px;height:1350px;overflow:hidden"><img src="file:///home/claude/fm/play/px{i}.png" style="position:absolute;left:0;top:0">'+bx(56,70,112,'My 2027',C,'Inter Tight')+bx(56,196,112,'marketing strategy',O,'Cas')+(bx(56,1130,84,'fries first. then we’ll see.',N) if i==6 else bx(56,1130,72,'hold the dots + slide' if i==0 else ['','it’s very detailed.','lots of research.','months of planning.','almost ready to share…','okay, here it is.'][i],C))+'</div>' for i in range(7)))
# 4 zoom
def zoom(z):
    cx,cy=452,1010;t=0 if z==1 else 1
    k=(z-1)/(9-1);tx0=(540-cx)*min(1,k*2.2) if z>1 else 0;ty0=(675-cy)*min(1,k*2.2) if z>1 else 0
    return f'<div style="position:absolute;inset:0;transform-origin:{cx}px {cy}px;transform:translate({tx0:.0f}px,{ty0:.0f}px) scale({z})">'+f'<div style="position:absolute;left:-60px;top:-60px;width:1200px;height:1480px;background:url(file:///home/claude/fm/cut/plush_cream.png);background-size:100% 100%"></div>'+tx(56,96,210,'You’re','Inter Tight',I)+sk(66,300,210,'this close',I)+tx(56,520,130,'to…','Inter Tight',I)+im_('cup_c.png',250,650,470,-6)+f'<div style="position:absolute;left:{cx-48}px;top:{cy-44}px;width:96px;height:88px;background:{N};transform:rotate(-3deg);box-shadow:0 2px 4px rgba(43,42,58,.3)"><div style="position:absolute;left:0;top:0;width:960px;height:880px;transform-origin:0 0;transform:scale(.1);padding:60px 60px;box-sizing:border-box;font:italic 400 150px/1.02 Ins;letter-spacing:-2px;color:{I}">posting the thing that’s been in your drafts since March.</div></div>'+'</div>'
Z=[1,1.6,2.6,4.2,6.4,9]
W['Close']=(6,''.join(f'<div style="position:absolute;left:{i*1080}px;top:0;width:1080px;height:1350px;overflow:hidden">'+zoom(z)+(bx(56,1236,62,'swipe. keep going.',O) if i==0 else '')+(bx(56,1200,80,'it’s good. post it.',O)+LG(690,1246,320,I) if i==5 else '')+'</div>' for i,z in enumerate(Z)))
# 5 cart
def cart(x,y,n,r=0):
    st=[f'<rect x="78" y="44" width="34" height="52" rx="6" fill="{O}"/><rect x="84" y="34" width="22" height="12" rx="3" fill="{I}"/>',f'<path d="M122 92V40L148 28V92Z" fill="{K}"/>',f'<path d="M150 92C146 60 158 36 176 30C182 52 176 78 172 92Z" fill="#8CBF5A"/>',f'<path d="M92 12H138L150 44H80Z" fill="{N}"/><path d="M115 44V92" stroke="{I}" stroke-width="7"/>']
    return f'<svg width="330" height="300" viewBox="20 0 210 200" fill="none" style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);{ST}">{"".join(st[:n])}<path d="M28 60H50L74 146H188L208 78H56" fill="#fffdf8" stroke="{I}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><path d="M96 84L104 140M128 84V140M162 84L156 140M64 112H198" stroke="{I}" stroke-width="5"/><circle cx="92" cy="172" r="14" fill="{I}"/><circle cx="172" cy="172" r="14" fill="{I}"/></svg>'
dp='M-20 1010H620C980 1010 1000 1010 1240 900C1560 740 1900 480 1700 420C1500 370 1460 700 1700 860C1960 1010 2200 1010 2420 760C2620 520 2860 420 2960 620C3060 860 2660 940 2640 720C2620 440 3060 420 3380 640C3560 780 3640 1010 3860 1010C4160 1010 4240 700 4060 660C3900 640 3880 940 4100 1010C4300 1060 4700 1010 5440 1010'
W['One Thing']=(5,bg('cream',5)+svg(5,f'<path d="{dp}" stroke="{K}" stroke-width="16" stroke-dasharray="2 38"/>')
 +tx(56,110,150,'“I just need','Inter Tight',I)+bx(62,276,170,'one thing.”',O,'Cas')+cart(420,735,0)+LG(56,1246,330,I)
 +bx(1140,110,120,'ooh, candles.',C,'Inter Tight')+cart(1730,765,1,18)
 +bx(2220,110,104,'the dollar section',C,'Inter Tight')+bx(2220,228,104,'got me again.',N,'Cas')+cart(2830,650,2,-12)
 +bx(3300,110,120,'do I need a lamp?',C,'Inter Tight')+bx(3300,244,104,'I need a lamp.',N,'Cas')+cart(3700,745,4,4)
 +tx(4376,110,132,'Anyway.','Inter Tight',I)+bx(4380,264,100,'that’s why I didn’t post.',O,'Cas')+cart(4760,735,4)+bx(4380,1190,72,'send this to your cart buddy',N))
want=[a for a in sys.argv[1:]] or list(W)
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in want:
        n,h=W[k];g=b.new_page(viewport={'width':n*1080,'height':1350});open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}body{{margin:0}}</style><div style="position:relative;width:{n*1080}px;height:1350px;overflow:hidden">{h}</div>')
        g.goto('file:///home/claude/fm/tmp.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400)
        __import__('safe').fix(g,range(n) if k in ('Strategy','Motivation') else (0,))
        for i in range(n): g.screenshot(path=f'out/{k.replace(" ","")}-{i+1}.png',clip=dict(x=i*1080,y=0,width=1080,height=1350))
        g.close()
