import json,re,os
K=[l.split("'")[1] for l in open('grade2.py') if l.startswith('flash(')]+['v_hooks']
B=json.load(open('blobs_ids.json')) if os.path.exists('blobs_ids.json') else {k:k for k in K}
json.dump(B,open('blobs.json','w'))
INK,CREAM,NEON,ORCH,BLUE,BLUSH,MINT,CORAL,PLUM='#2B2A3A','#FFF8EA','#E6FF5C','#DD93E6','#9AB8C2','#E3D3CA','#D8E6E5','#FF5C4D','#2A0F3D'
SANS="'Inter Tight', sans-serif";SER="'Abril Fatface', serif";HAND="'Libre Caslon Condensed', serif";SOFT="'Instrument Serif', serif"
src=open('canvas/project/Main.dc.html').read()
src=src.replace('family=Reenie+Beanie','family=Instrument+Serif:ital@1&family=Libre+Caslon+Condensed:ital,wght@1,600')
head,tail=src[:src.index('<div style="position: relative')],src[src.index('</x-dc>'):]
def page(name,title,bg,body):
    h=re.sub('<title>.*?</title>',f'<title>{title}</title>',head)
    open(f'canvas/project/{name}.dc.html','w').write(h+f'<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; background: {bg}; color: {INK}; font-family: {SANS}">\n{body}\n</div>\n'+tail)
def curl(t):
    out=[]
    for p in re.split(r'(<[^>]*>)',t):
        if not p.startswith('<'):
            p=re.sub(r'(^|[\s(])"',r'\1“',p).replace('"','”').replace("'",'’')
        out.append(p)
    return ''.join(out)
def T(x,y,w,s,t,f=SANS,wt=800,c=INK,lh=1.04,ls=None,tag='div',ex=''):
    if ls is None: ls=-s*.027 if f==SANS and wt>=700 else 0
    wtx=f'font-weight: {wt}; ' if f==SANS else 'font-weight: 400; '
    t=curl(t)
    if f in(HAND,SOFT): s=round(s*(.86 if f==HAND else .98));ls=-s*.018;lh=max(lh,1.02);ex+='; font-style: italic';wtx='font-weight: 600; ' if f==HAND else 'font-weight: 400; '
    pos=f'top: {y}px' if y>=0 else f'bottom: {-y}px'
    return f'<{tag} style="position: absolute; left: {x}px; {pos}; width: {w}px; margin: 0; font-family: {f}; {wtx}font-size: {s}px; line-height: {lh}; letter-spacing: {ls:.1f}px; color: {c}; {ex}">{t}</{tag}>'
def P(k,alt,x=0,y=0,w=1080,h=1350,ex=''):
    return f'<img src="/_blob/{B[k]}" alt="{alt}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; object-fit: cover; {ex}">'
def R(x,y,w,h,bg,ex=''): return f'<div aria-hidden="true" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; background: {bg}; {ex}"></div>'
from logo import logo as _lg
LOGO=_lg('fonts/fontsource-kumbh-sans-6.0.1/package/files/kumbh-sans-latin-700-normal.woff2',8.2)
def LG(x=60,y=1222,w=390,c=INK): return f'<svg role="img" aria-label="@freshlymadefl" width="{w}" height="{int(w*270/1290)}" viewBox="395 268 1290 270" style="position: absolute; left: {x}px; top: {y}px"><path fill="{c}" d="{LOGO}"/></svg>'
def G(k,x,y,w,c,rot=0):
    vb,b={'wave':('100 30 500 80','<path d="M118 84C128 66 140 60 153 60C178 60 182 90 208 90C234 90 236 56 263 56C290 56 294 90 322 90C350 90 354 48 386 48C416 48 418 88 450 88C482 88 482 48 512 48C540 48 536 78 562 76C572 75 578 71 584 66" stroke-width="22" stroke-linecap="butt"/>'),
     'zig':('118 153 400 110','<path d="M132 167L188 247L252 170L302 236L375 173L418 240L460 172L504 232" stroke-width="20"/>'),
     'burst':('66 596 170 166','<path d="M151 680L150 606M151 680L192 622M151 680L225 660M151 680L219 706M151 680L187 740M151 680L149 752M151 680L101 724M151 680L76 677M151 680L96 626" stroke-width="18" stroke-linecap="butt"/>'),
     'smile':('376 611 300 300',f'<circle cx="526" cy="761" r="137" stroke-width="20"/><path d="M449 736C462 698 492 676 526 676C560 676 592 698 604 736" stroke-width="15"/><circle cx="485" cy="809" r="16" fill="{c}" stroke="none"/><circle cx="569" cy="809" r="16" fill="{c}" stroke="none"/>')}[k]
    _,_,vw,vh=map(int,vb.split())
    return f'<svg aria-hidden="true" width="{w}" height="{int(w*vh/vw)}" viewBox="{vb}" fill="none" stroke="{c}" stroke-linecap="round" stroke-linejoin="round" style="position: absolute; left: {x}px; top: {y}px; transform: rotate({rot}deg)">{b}</svg>'
def foot(c=INK,arrow=True):
    a=f'<svg aria-hidden="true" width="92" height="36" viewBox="0 0 92 36" style="position: absolute; right: 64px; bottom: 58px" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18H86M70 4l17 14-17 14"/></svg>' if arrow else ''
    return LG(c=c)+a
hl=lambda t,bg,c=INK:f'<span style="background: {bg}; color: {c}; padding: 0 18px; box-decoration-break: clone; -webkit-box-decoration-break: clone">{t}</span>'
decks={}
AD={('Entrance', 1):lambda:G('burst',800,730,130,NEON,8),('Entrance', 2):lambda:G('wave',62,462,330,CORAL),('Entrance', 7):lambda:G('wave',62,418,400,'#FF8A7A'),('NewHere', 1):lambda:G('wave',62,436,430,ORCH),('NewHere', 2):lambda:G('smile',880,1040,130,INK,-8),('NewHere', 3):lambda:G('burst',930,400,130,CORAL,10),('NewHere', 4):lambda:G('zig',560,1020,260,CORAL),('NewFollower', 1):lambda:G('burst',880,170,140,NEON,8),('Minutes', 7):lambda:G('smile',880,960,130,NEON,10),('Pov', 1):lambda:G('smile',900,1196,110,NEON,8)+LG(630,54,390,CREAM),('Confess', 1):lambda:G('wave',62,580,300,ORCH),('HotTake', 1):lambda:G('burst',880,620,140,CREAM,8),('Load', 1):lambda:G('burst',830,340,130,CORAL,10),('Mom', 1):lambda:G('smile',900,70,130,ORCH,10),('Breakup', 1):lambda:G('smile',640,772,96,INK,10),('Breakup', 7):lambda:G('burst',850,90,140,CORAL,8)}
def add(d,n,title,bg,body):
    if (d,n) in AD: body+=AD[(d,n)]()
    f='Main' if (d,n)==('Minutes',1) else f'{d}{n}'
    decks.setdefault(d,[]).append(f)
    page(f,title,bg,body)
# ---- 10 minutes
add('Minutes',1,'What to post when you have 10 minutes',INK,P('v_sweep','Bare feet and a broom sweeping gold confetti off a wood floor')+R(0,0,1080,480,'linear-gradient(180deg, rgba(20,18,30,.72) 0%, rgba(20,18,30,0) 100%)')+R(0,930,1080,420,'linear-gradient(180deg, rgba(20,18,30,0) 0%, rgba(20,18,30,.85) 60%)')+T(64,84,1000,76,'What to post when you have',c=CREAM,ls=-2.5)+T(56,164,1000,192,'10 minutes',wt=900,c=NEON,lh=1,ls=-8,tag='h1')+T(64,1126,1000,76,f'and a kid <span style="color: {NEON}">yelling</span> your name',c=CREAM,ls=-2.5)+T(64,1236,980,68,"hold on, babe. mommy's branding.",f=HAND,c=CREAM))
def m(n,k,alt,bg,time,h1,body):
    add('Minutes',n,h1,bg,P(k,alt,h=520)+'\n'+
      f'<div style="position: absolute; left: 0; top: 432px; padding: 6px 40px 14px 58px; background: {INK}; color: {NEON}; font-size: 156px; font-weight: 900; line-height: 1; letter-spacing: -7px">{time}</div>\n'+
      T(64,664,952,104,h1,wt=900,lh=.98,tag='h1')+'\n'+
      f'<div style="position: absolute; left: 64px; top: {664+int(h1.count("<br>")+1)*102+38}px; width: 930px; font-size: 48px; font-weight: 500; line-height: 1.28; letter-spacing: -0.5px">{curl(body)}</div>\n'+foot())
m(2,'v_mess','Flash photo of a messy dinner table with friends reaching for pasta and drinks',NEON,'0:00','Pick one. Go.','Something you made today.<br>Something you fixed today.<br>A question somebody asked you today.<br><br><b>That\'s the post.</b> You already did the hard part.')
m(3,'v_coffee','Hand holding an iced coffee, seen from above',BLUE,'2:00','Take one photo.','Stand by a window. Wipe the lens. (It has jelly on it.)<br><br>If there\'s laundry in the shot, <b>crop the laundry.</b>')
m(4,'v_jeans','Layered coffee balanced on a knee in ripped jeans',BLUSH,'4:00','Write it like<br>a text.','Pretend you\'re telling your best friend. Put the most interesting part first.<br><br>Delete <b>"We are so excited to..."</b>')
m(5,'v_tacos','Hands grabbing tacos off a plate with pickled onions',ORCH,'7:00','Say the<br>plain thing.','People search <b>"tacos in Tampa."</b><br><br>Nobody searches "an elevated handheld experience."')
m(6,'v_cheers','Two iced coffees held up together',NEON,'9:00','Ask for<br>one thing.','Save this. Send this. Tell me yours.<br><br><b>Pick one.</b> Nobody is doing all three. They have kids too.')
add('Minutes',7,'Post it and walk away',INK,T(56,150,980,250,'10:00',wt=900,c=NEON,ls=-13)+T(64,452,952,148,'Post it and<br>walk away.',wt=900,c=CREAM,lh=.98,tag='h1')+T(64,800,900,50,'No refreshing. No checking who liked it from the bathroom.',wt=500,c=CREAM,lh=1.28,ls=-.5)+T(64,980,900,92,'somebody needs a snack.',f=HAND,c=ORCH)+foot(CREAM))
rows=[('0:00','Pick one thing from today'),('2:00','One photo, by a window'),('4:00','Write it like a text'),('7:00','Use words people search'),('9:00','Ask for one thing'),('10:00','Post it. Walk away.')]
add('Minutes',8,'Save the 10 minute post',ORCH,T(62,104,1000,106,'The 10-minute post',wt=900,ex='white-space: nowrap',lh=.96,tag='h1')+f'<div style="position: absolute; left: 64px; top: 268px; width: 952px; display: flex; flex-direction: column; border-top: 5px solid {INK}">'+''.join(f'<div style="display: flex; align-items: center; gap: 24px; height: 104px; border-bottom: 5px solid {INK}"><div style="width: 200px; font-size: 62px; font-weight: 900; letter-spacing: -2px">{a}</div><div style="font-size: 48px; font-weight: 600; letter-spacing: -1px">{b}</div></div>' for a,b in rows)+'</div>'+T(64,968,980,88,"save it for the pickup line.<br>send it to a mom who needs it.",f=HAND,lh=.95)+foot(arrow=False))
# ---- MIA
add('Entrance',1,'Put down the sorry I have been MIA post',PLUM,P('v_mia','Hand in a sequined sleeve holding a martini in front of purple tinsel')+R(0,700,1080,650,'linear-gradient(180deg, rgba(42,15,61,0) 0%, rgba(42,15,61,.93) 62%)')+T(64,760,900,84,'put down the',f=HAND,c=CREAM)+T(60,846,1000,146,'“sorry I’ve<br>been MIA” post',f=SER,c='#FF8A7A',lh=.98,ls=-2,tag='h1')+T(64,1180,900,84,"you're making an entrance",f=HAND,c=CREAM))
add('Entrance',2,'Nobody was mad',ORCH,T(64,96,952,188,'Nobody was mad.',f=SER,lh=.95,ls=-3,tag='h1')+T(64,550,600,50,'There was no meeting about it. They missed a post, kept scrolling and went to dinner.<br><br>So skip the apology. Come back with <b>one of these four</b> instead.',wt=500,lh=1.28,ls=-.5)+P('v_taco','Tacos and a cocktail on a red marble bar',690,600,440,560,f'transform: rotate(6deg); border: 16px solid {CREAM}; box-sizing: border-box; ')+foot())
def e(n,bg,num,h1,body,cap,capbg=CREAM):
    add('Entrance',n,h1.replace('<br>',' '),bg,T(690,-40,420,560,num,f=SER,c='rgba(43,42,58,.13)',lh=1,ex='text-align: right; bottom: auto; top: -70px')+T(64,120,900,132,h1,f=SER,lh=.98,ls=-2,tag='h1')+T(64,120+h1.count('<br>')*130+178,900,54,body,wt=500,lh=1.28,ls=-.5)+
     f'<div style="position: absolute; left: 64px; top: 800px; width: 952px; box-sizing: border-box; padding: 40px 48px 44px; background: {capbg}; transform: rotate(-1.5deg)"><div style="font-size: 32px; font-weight: 700; margin-bottom: 14px">Steal this first line</div><div style="font-family: {SOFT}; font-style: italic; font-size: 92px; line-height: 1; letter-spacing: -1.6px">{curl(cap)}</div></div>'+foot())
e(3,CORAL,'1','The messy<br>desk post','One photo of whatever you\'re working on right now. Counter, workbench, passenger seat. All count.','currently making a mess of ____.')
e(4,BLUE,'2','The one they<br>always ask','Answer the question customers ask you every single week. You could do it in your sleep. Great.','no, you don\'t need ____. here\'s why.')
e(5,BLUSH,'3','The hill<br>you\'ll die on','One strong opinion about your work. Friendly, but don\'t water it down.','I will not be taking questions about ____.')
e(6,NEON,'4','The re-<br>introduction','Your name, what you do, who it\'s for, and one weird fact. New people have no idea who you are.','hi, I\'m ____ and I\'m weirdly good at ____.')
add('Entrance',7,'Go make an entrance',PLUM,P('v_smoke','Martini with olives surrounded by smoke in a dark bar')+R(0,0,1080,1350,'linear-gradient(180deg, rgba(30,8,20,.72) 0%, rgba(30,8,20,.05) 38%, rgba(30,8,20,.12) 62%, rgba(30,8,20,.86) 100%)')+T(60,84,980,164,'Now go make an entrance.',f=SER,c=CREAM,lh=.95,ls=-3,tag='h1')+T(64,1030,900,82,'send this to a friend who\'s been<br>“about to post” since August.',f=HAND,c=CREAM,lh=.95)+foot(CREAM,False))
# ---- Breakup
def chk(c1,c2,y=0,rows=2):
    s=135;o=''
    for r in range(rows):
        for c in range(8): o+=f'<rect x="{c*s}" y="{r*s}" width="{s}" height="{s}" fill="{c1 if (r+c)%2 else c2}"/>'
    return f'<svg aria-hidden="true" width="1080" height="{rows*s}" viewBox="0 0 1080 {rows*s}" style="position: absolute; left: 0; top: {y}px">{o}</svg>'
add('Breakup',1,'5 Instagram rules you can break up with',ORCH,P('v_pink','Tipped champagne glass and candy wrappers on a pink table with velvet curtains')+T(64,776,600,100,'we need to talk.',f=HAND,c=INK)+T(60,884,1000,136,'5 Instagram<br>rules you can',wt=900,c=INK,lh=.96,tag='h1')+f'<div style="position: absolute; left: 60px; top: 1160px; padding: 2px 26px 14px; background: {NEON}; color: {INK}; font-size: 136px; font-weight: 900; line-height: 1; letter-spacing: -5px">break up with</div>')
def b(n,c,bg,old,sz,truth,strikes):
    lines=old.split('<br>');lh=int(sz*1.02);top=380;sc=CORAL if c!=CORAL else ORCH
    marked='<br>'.join(f'<span style="position: relative; display: inline-block">{l}<svg aria-hidden="true" viewBox="0 0 100 20" preserveAspectRatio="none" style="position: absolute; left: -2%; top: 46%; width: 104%; height: 26px; overflow: visible" fill="none" stroke="{sc}" stroke-width="16"><path vector-effect="non-scaling-stroke" stroke-linecap="round" d="M0 {12 if i%2 else 8} C 30 2, 65 18, 100 {6 if i%2 else 11}"/></svg></span>' for i,l in enumerate(lines))
    y=top+len(lines)*lh+52
    add('Breakup',n,re.sub('<.*?>',' ',old),bg,chk(c,CREAM)+T(64,312,500,46,f'Rule {n-1}',wt=700,ls=0)+T(60,top,1000,sz,marked,wt=900,lh=1.02,tag='h1')+T(64,y,900,84,'it\'s not you. it\'s this:' if n==2 else 'actually...',f=HAND)+T(64,y+108,940,58,truth,wt=500,lh=1.26,ls=-.5)+foot())
b(2,ORCH,MINT,'“Use 30<br>hashtags.”',154,'Instagram now caps you at <b>five per post</b>. Use a few that say exactly what the post is about, then let your caption do the rest.',[640,780])
b(3,BLUE,BLUSH,'“Scheduling<br>kills your reach.”',122,'The head of Instagram says he <b>schedules his own posts</b> and it won\'t hurt your reach. Batch it Sunday. Live your life Monday.',[700,1000])
b(4,CORAL,MINT,'“Comment on<br>10 posts before<br>you post.”',122,'The head of Instagram called this one a <b>rumor</b>. Talk to people because you like them, not to warm up a robot.',[770,870,590])
b(5,NEON,BLUE,'“It’s Reels<br>or nothing.”',154,'You can grow with photos. Carousels even get <b>a second chance</b>, because Instagram can show the same person your post again.',[790,810])
b(6,BLUSH,ORCH,'“Comment YES<br>if you agree!”',130,'Comments are nice. But Instagram cares a lot more about posts people <b>send to a friend.</b>',[930,850])
add('Breakup',7,'Your new type: posts worth sending',NEON,T(64,96,900,96,'so, your new type:',f=HAND)+T(56,206,980,196,'Posts worth sending.',wt=900,lh=.94,tag='h1')+T(64,820,930,54,'Before you post, ask yourself one thing:',wt=500,lh=1.25,ls=-.5)+f'<div style="position: absolute; left: 64px; top: 916px; width: 952px; box-sizing: border-box; padding: 34px 40px 42px; background: {INK}; color: {NEON}; font-size: 82px; font-weight: 800; line-height: 1.04; letter-spacing: -2.8px">Who would somebody send this to?</div>'+foot())
add('Breakup',8,'Send this to the friend still using 30 hashtags',INK,P('v_coupes','Two pink cocktails in front of a pink tinsel curtain')+f'<div style="position: absolute; left: 0; top: 930px; width: 1080px; height: 420px; background: {ORCH}"></div>'+T(60,966,1000,94,'Text the friend who<br>still uses 30 hashtags.',wt=900,lh=.98,tag='h1')+T(64,1174,900,72,'(or just send her this)',f=HAND)+T(64,-40,960,28,'Rules 2 to 5: Adam Mosseri, head of Instagram, 2025–2026',wt=600,ls=0))
# ---- singles

def inset(k,alt,x,y,w,h,r): return P(k,alt,x,y,w,h,f'transform: rotate({r}deg); border: 16px solid {CREAM}; box-sizing: border-box; ')
def box(x,y,s,t,bg,c=INK): return f'<div style="position: absolute; left: {x}px; top: {y}px; padding: 2px 24px 14px; background: {bg}; color: {c}; font-size: {s}px; font-weight: 900; line-height: 1; letter-spacing: {-s*.033:.1f}px; white-space: nowrap">{t}</div>'
add('NewFollower',1,'Me after getting one new follower',INK,P('v_heels','Legs in silver heels on a floor covered in confetti and balloons')+R(0,0,1080,640,'linear-gradient(180deg, rgba(12,14,30,.88) 0%, rgba(12,14,30,.6) 60%, rgba(12,14,30,0) 100%)')+T(64,64,900,92,'me, after getting',f=HAND,c=CREAM)+T(56,150,1000,206,'one new follower',f=SER,c='#FF8A7A',lh=.9,ls=-4,tag='h1')+R(0,1080,1080,270,'linear-gradient(180deg, rgba(20,12,10,0) 0%, rgba(20,12,10,.75) 75%)')+LG(c=CREAM))
moms=[(60,56,80),(60,146,116),(58,272,166),(56,448,206)]
add('Mom',1,'Mom mom mom mom MOM',INK,P('v_cart','Disco balls piled in a shopping cart, tinted purple')+''.join(T(x,y,700,s,'mom.',wt=900,c=NEON,lh=1) for x,y,s in moms)+T(36,846,1040,372,'MOM.',wt=900,c=NEON,lh=1,ls=-20,tag='h1',ex='white-space: nowrap')+T(64,-40,980,84,'me, trying to write one caption',f=HAND,c=CREAM))
add('Pov',1,'POV you said let me just post real quick',INK,P('v_gown','Woman in a sequined gown pulling off a high heel, face out of frame')+R(0,760,1080,590,'linear-gradient(180deg, rgba(30,6,8,0) 0%, rgba(30,6,8,.86) 52%)')+T(58,880,1000,92,'POV: you said “let me just post real quick”',wt=900,c=CREAM,lh=1.0,tag='h1')+box(58,1088,92,'2 hours ago',NEON)+T(64,1222,960,76,'the martini is now warm.',f=HAND,c=CREAM))
add('Load',1,'Currently lifting the mental load',INK,P('v_weights','Stack of pink dumbbells on a pink floor')+R(0,0,1080,620,'linear-gradient(180deg, rgba(255,190,224,1) 0%, rgba(255,190,224,.94) 62%, rgba(255,190,224,0) 100%)')+T(64,64,900,96,'currently lifting:',f=HAND,c=INK)+T(56,160,1010,196,'the mental load',f=SER,c=INK,lh=.92,ls=-4,tag='h1')+R(0,1050,1080,300,'linear-gradient(180deg, rgba(255,190,224,0) 0%, rgba(255,190,224,.96) 65%)')+LG(c=INK))
add('Confess',1,'Small business confessions',INK,P('v_red','Tostadas and a red drink on a red table under a neon light')+R(0,0,1080,700,'linear-gradient(180deg, rgba(24,4,8,.72) 0%, rgba(24,4,8,.45) 65%, rgba(24,4,8,0) 100%)')+T(58,72,1010,150,'Small business<br>confessions',f=SER,c=CREAM,lh=.95,ls=-3,tag='h1')+T(64,386,960,88,'what did you do this week<br>instead of posting?',f=HAND,c=NEON,lh=.95)+T(64,-48,960,40,'Tell me in the comments. No judgment.',wt=700,c=CREAM,ls=-.5))
add('Flirt',1,'Your Instagram should flirt a little',INK,P('v_leo','Leopard print stiletto on a black background')+R(0,820,1080,530,'linear-gradient(180deg, rgba(10,8,14,0) 0%, rgba(10,8,14,.9) 45%)')+box(56,900,112,'Your Instagram',CREAM)+f'<div style="position: absolute; left: 56px; top: 1040px; padding: 0 26px 18px; background: {ORCH}; color: {INK}; font-family: {HAND}; font-style: italic; font-weight: 600; font-size: 116px; line-height: 1.1; letter-spacing: -2px; white-space: nowrap">should flirt a little.</div>'+LG(c=CREAM))
add('Deposit',1,'Yes, I require a deposit',INK,P('v_cash','Legs in gold heels with cash tucked in one shoe, leopard print coat, pink background')+box(56,64,128,'Yes, I require',CREAM)+f'<div style="position: absolute; left: 56px; top: 222px; padding: 0 28px 20px; background: {NEON}; color: {INK}; font-family: {HAND}; font-style: italic; font-weight: 600; font-size: 136px; line-height: 1.1; letter-spacing: -2.4px; white-space: nowrap">a deposit.</div>'+LG(c=INK))
# new here
add('NewHere',1,'New here?',INK,P('v_fries','Table crowded with salads, french fries and glasses, seen from above')+R(0,0,1080,1350,'linear-gradient(180deg, rgba(255,248,234,.97) 0%, rgba(255,248,234,.92) 32%, rgba(255,248,234,0) 52%, rgba(255,248,234,0) 76%, rgba(255,248,234,.96) 92%)')+T(56,84,1010,206,'New here?',f=SER,c=CORAL,lh=.95,ls=-5,tag='h1',ex='white-space: nowrap')+T(64,310,960,110,'I ordered truffle fries.',f=HAND)+foot())
add('NewHere',2,'What is on the menu',ORCH,T(58,92,980,160,'On the menu',f=SER,lh=.95,ls=-3,tag='h1')+f'<div style="position: absolute; left: 64px; top: 330px; width: 952px; display: flex; flex-direction: column; border-top: 5px solid {INK}">'+''.join(f'<div style="border-bottom: 5px solid {INK}; padding: 30px 0 34px"><div style="font-size: 66px; font-weight: 900; letter-spacing: -2px; line-height: 1.05">{x}</div><div style="font-size: 46px; font-weight: 500; line-height: 1.25; margin-top: 8px">{y}</div></div>' for x,y in [('Quick fixes','Things you can do before your drink comes.'),('Instagram, translated','What changed and whether you should care.'),('Unserious posts','For sending to your friend with the Etsy shop.')])+'</div>'+T(64,1070,900,84,'no reservations needed.',f=HAND)+foot())
add('NewHere',3,'This is for you if',NEON,T(58,96,980,132,'This is for<br>you if...',wt=900,lh=.96,tag='h1')+T(64,400,560,54,'You run a business.<br><br>You also run the group chat, and you pick the restaurant.<br><br>You <b>know</b> you should post. You\'d just rather be at happy hour.',wt=500,lh=1.26,ls=-.5)+inset('v_ripped','Legs in ripped, cuffed jeans on wooden steps',650,480,480,620,5)+foot())
add('NewHere',4,'House rules',BLUE,T(58,92,980,170,'House rules',f=SER,lh=.95,ls=-3,tag='h1')+''.join(T(64,340+i*200,130,150,str(i+1),f=SER,c=CREAM,lh=1)+T(200,356+i*200,820,54,t,wt=700,lh=1.14,ls=-1.2) for i,t in enumerate(['Posted beats perfect.','You never have to dance. Unless you want to.','Nobody here is going to say “crush it.”']))+T(64,1000,960,88,'shoes optional.',f=HAND)+foot())
add('NewHere',5,'Pull up a chair',INK,P('v_pinkcoffee','Espresso being poured into a bright pink iced drink at a cafe')+R(0,0,1080,560,'linear-gradient(180deg, rgba(255,190,224,.97) 0%, rgba(255,190,224,.8) 45%, rgba(255,190,224,0) 100%)')+R(0,860,1080,490,'linear-gradient(180deg, rgba(255,190,224,0) 0%, rgba(255,190,224,.96) 45%)')+T(58,84,1010,134,'Pull up a chair.',f=SER,c=INK,lh=.95,ls=-3,tag='h1',ex='white-space: nowrap')+T(64,1040,1000,54,'Follow along, then tell me what you do.',ls=-1.6)+T(64,1112,900,84,'I read all of them.',f=HAND)+foot(INK,False))
# hot take
add('HotTake',1,'Your girls’ night has better marketing than your business',INK,P('v_party','Legs in silver heels stretched across a confetti covered floor')+R(0,0,1080,860,'linear-gradient(180deg, rgba(14,12,24,.9) 0%, rgba(14,12,24,.72) 62%, rgba(14,12,24,0) 100%)')+T(64,62,900,92,'hot take:',f=HAND,c=CREAM)+T(58,160,1000,122,'Your girls’ night has better marketing than',wt=900,c=NEON,lh=.97,tag='h1')+box(58,640,122,'your business',ORCH))
def h(n,bg,h1,body,do,pic=None,g=''):
    add('HotTake',n,h1.replace('<br>',' '),bg,T(58,96,990,140,h1,wt=900,lh=.95,tag='h1')+T(64,96+h1.count('<br>')*133+190,940,54,body,wt=500,lh=1.26,ls=-.5)+f'<div style="position: absolute; left: 0; bottom: 150px; width: 1080px; box-sizing: border-box; padding: 34px 64px 40px; background: {INK}; color: {CREAM}"><div style="font-size: 34px; font-weight: 700; color: {NEON}; margin-bottom: 8px">For your business</div><div style="font-size: 56px; font-weight: 800; line-height: 1.1; letter-spacing: -1.6px">{do}</div></div>'+inset(*pic)+g+foot())
h(2,ORCH,'It has<br>a theme.','Somebody said cheetah print and everybody <b>committed.</b> The shoes, the bag, the nails. Dana wore the hat.','Pick three things you talk about. Repeat them.',('i_leo','Leopard print coat sleeve on a pink background',596,668,400,300,5))
h(3,NEON,'You sent<br>invites early.','The group chat had a name by Tuesday. Nobody finds out <b>while you\'re getting the check.</b>','Mention the sale before it starts. More than once.',('i_caf','Hand holding an iced coffee in a dark cafe',590,634,410,308,-4))
h(4,BLUSH,'There\'s one<br>big moment.','The dirty martinis land. Everybody\'s phone comes out at the <b>exact same time.</b>','One post, one point. Save the rest for Thursday.',('i_mart','Hand holding a martini with olives in front of purple tinsel',590,634,410,308,4),G('burst',850,110,150,CORAL,8))
h(5,BLUE,'They left with<br>a little extra.','A story. A new lipstick. Truffle fries in a to-go box and <b>zero regrets.</b>','Give people a tip or a list worth saving.',('i_fries','French fries scattered on paper',590,668,410,308,-5))
h(6,CORAL,'You said<br>thank you.','“Text me when you\'re home.” Every girl. Even the one who <b>left with the DJ\'s number.</b>','Reply to your comments. All of them.',('i_bao','Friends clinking bao buns over a table',590,668,410,308,4),G('smile',850,110,140,CREAM,10))
add('HotTake',7,'You already know how to do this',INK,P('v_disco','Two hands holding disco balls on strings in front of a blue curtain')+R(0,0,1080,800,'linear-gradient(180deg, rgba(8,14,34,.86) 0%, rgba(8,14,34,.6) 65%, rgba(8,14,34,0) 100%)')+T(58,76,1000,136,'You already<br>know how<br>to do this.',f=SER,c=CREAM,lh=.96,ls=-3,tag='h1')+T(64,488,960,84,'you\'ve just been doing it<br>in heels.',f=HAND,c=NEON,lh=.95)+foot(CREAM,False))
# hooks
add('Hooks',1,'12 first lines to steal',INK,P('v_hooks','Silver foil balloon letters that spell HOOKS in front of pink tinsel')+T(64,70,900,92,'stuck on the first line?',f=HAND,c=CREAM)+T(58,164,1000,150,'Steal these',f=SER,c=CREAM,lh=.95,ls=-3,tag='h1')+box(58,1050,92,'12 fill-in-the-blanks',NEON)+foot(CREAM))
def hk(n,bg,head,L,g=''):
    add('Hooks',n,head,bg,T(58,92,1000,128,head,f=SER,lh=.95,ls=-3,tag='h1')+g+f'<div style="position: absolute; left: 64px; top: 290px; width: 952px; display: flex; flex-direction: column; border-top: 5px solid {INK}">'+''.join(f'<div style="display: flex; align-items: center; gap: 30px; height: 212px; border-bottom: 5px solid {INK}"><div style="width: 100px; flex: none; font-family: {SER}; font-size: 84px; line-height: 1">{(n-2)*4+i+1}</div><div style="font-size: 54px; font-weight: 700; line-height: 1.12; letter-spacing: -1.4px">{curl(x)}</div></div>' for i,x in enumerate(L))+'</div>'+foot())
hk(2,ORCH,'Be a little bold.',["I sell ____ and I'd still tell you to skip ____.","You don't need a new ____. You need ____.","____ is overrated. There, I said it.","Please stop paying extra for ____."])
hk(3,NEON,'Let them in.',["What ____ looks like online vs. at 6 AM.","The ____ I almost didn't sell.","If I had to start my ____ over tomorrow:","The part of ____ nobody sees (it's not cute)."],G('burst',880,90,130,CORAL,8))
hk(4,BLUE,'Be useful, fast.',["3 signs it's time for a new ____.","Ask this before you hire a ____.","The $0 fix for ____.","How to tell a good ____ from a bad one."])
add('Hooks',5,'Now fill in the blank',CORAL,T(58,100,1000,170,'Now fill in the blank.',f=SER,c=INK,lh=.95,ls=-4,tag='h1')+T(64,500,930,58,"Pick <b>one</b>. Write it like you'd say it out loud. Post it before you talk yourself out of it.",wt=500,lh=1.28,ls=-.5)+f'<div style="position: absolute; left: 64px; top: 830px; width: 952px; box-sizing: border-box; padding: 40px 48px 46px; background: {CREAM}; transform: rotate(-1.5deg)"><div style="font-family: {SOFT}; font-style: italic; font-size: 92px; line-height: 1; letter-spacing: -1.6px">comment your favorite number and I’ll tell you mine.</div></div>'+foot(INK,False))
for _i,(_b,_a) in enumerate(zip(['25b231c0d27bc6d21f8615dc9b42b430', '49d3e6ab87c6cdfc426a9aca41adac67', 'bd9e7abfeec42b193dad15a480bdd0dc', '618bcd8a49797f5f0a8ac796ee6e37e6', 'dfe202fc24caab7c929c6f1ba2170c36', 'a5d57cbd66a63240a7886f2fa53a5d17', 'ea499910b55ad4a626cd9a97debef865'],['5 posts that don’t need your face or a ring light', '1. What $25 gets you', '2. The ugly middle part', '3. The question you’re sick of', '4. The usual order', '5. This or that', 'Your face has the day off'])): add('Faceless',_i+1,_a,'#DD93E6',f'<img src="/_blob/{_b}" alt="{_a}" style="position: absolute; left: 0; top: 0; width: 1080px; height: 1350px">')
# index
names={'Entrance':'1. Sorry I’ve been MIA','NewHere':'2. New here? (pin this one)','NewFollower':'9. One new follower','Minutes':'4. 10 minutes','Pov':'5. Real quick','Confess':'6. Confessions','HotTake':'7. Birthday party hot take','Breakup':'8. Rules to break up with','Load':'3. The mental load','Mom':'10. Mom','Hooks':'x. Hooks','Faceless':'11. No face needed','Flirt':'12. Flirt a little','Deposit':'13. Deposit'}
WHEN=dict(zip(names,['Mon Jan 4','Wed Jan 6','Fri Jan 22','Mon Jan 11','Wed Jan 13','Fri Jan 15','Mon Jan 18','Wed Jan 20','gone','gone','later','Wed Jan 27','Fri Jan 8','Mon Jan 25']))
CAPS=json.load(open('caps.json'))
idx=json.load(open('canvas/project/canvas.json'));idx['boards']={};idx['order']=[];idx['notes']={}
names={k:names[k] for k in ['Entrance','NewHere','Load','Minutes','Pov','Confess','HotTake','Breakup','NewFollower','Faceless','Flirt','Deposit']}
y=0
for d in names:
    fs=decks[d];idx['notes']['t'+d]={'x':0,'y':y-260,'text':names[d],'kind':'title1','maxW':3000}
    for i,f in enumerate(fs):
        idx['boards'][f+'.dc.html']={'x':i*1160,'y':y,'w':1080,'h':1350,'title':f'{names[d].split(". ",1)[1]} {i+1}'};idx['order'].append(f+'.dc.html')
    idx['notes']['c'+d]={'x':len(fs)*1160+40,'y':y,'w':1000,'size':'xl','fill':'purple','text':WHEN[d]+'\n\n'+CAPS[d]}
    y+=1350+440
idx['order'].remove('Main.dc.html');idx['order'].insert(0,'Main.dc.html')
json.dump(idx,open('canvas/project/canvas.json','w'),ensure_ascii=False)
json.dump({d:decks[d] for d in names},open('decks.json','w'))
