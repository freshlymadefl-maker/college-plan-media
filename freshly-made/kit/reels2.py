import re,subprocess,sys,wave,math
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
import importlib.util as iu
from balloon import letter
src=open('render.py').read();css=re.search(r'css=f"""(.*?)"""',src,re.S)[1].replace('{F}','file:///home/claude/fm/fonts/').replace('{{','{').replace('}}','}')
s=open('gen2.py').read();ns={'INK':'#2B2A3A'};a=s.index('from logo import');exec(s[a:s.index('def foot(',a)],ns);LG,G=ns['LG'],ns['G']
C,N,I,O,B,K='#FFF8EA','#E6FF5C','#2B2A3A','#DCC8F5','#9AB8C2','#FF5C4D'
css+="@font-face{font-family:Dos;src:url(file:///home/claude/fm/fonts/dosis800.woff2)}"
S="/home/claude/fm/fonts/scr/"
css+="@font-face{font-family:Cas;src:url(file://"+S+"fontsource-libre-caslon-condensed/package/files/libre-caslon-condensed-latin-600-italic.woff2)}@font-face{font-family:Ins;src:url(file://"+S+"fontsource-instrument-serif/package/files/instrument-serif-latin-400-italic.woff2)}"
def FT(y,sz,t,c='#FFFFFF',x=58,sh=True):
    L=t.upper().split('|');f='filter:drop-shadow(0 2px 5px rgba(40,15,10,.40)) drop-shadow(0 2px 20px rgba(40,15,10,.45))' if sh else ''
    return f'<svg width="1080" height="{int(sz*1.0*len(L)+60)}" style="position:absolute;left:0;top:{y}px;overflow:visible;{f}">'+''.join(f'<g transform="translate({x} {int(sz*.84+k*sz*.93)}) scale(.84 1.08)"><text font-family="Dos" font-size="{sz}" letter-spacing="{sz*.012:.1f}" word-spacing="{sz*.13:.0f}" fill="{c}" stroke="{c}" stroke-width="{sz*.02:.1f}" stroke-linejoin="round">{l}</text></g>' for k,l in enumerate(L))+'</svg>'
def TT(y,rows,x=60):
    o=''
    for k,sz,t in rows:
        o+=f'<div style="width:max-content;background:{C if k=="b" else O};color:{I};padding:{"2px 26px 14px 22px" if k=="b" else "4px 30px 22px 24px"};font:{"900" if k=="b" else "italic 600"} {sz}px/{1.02 if k=="b" else 1.0} \'{"Inter Tight" if k=="b" else "Cas"}\';letter-spacing:{-sz*.05 if k=="b" else -sz*.025:.1f}px;white-space:nowrap">{t}</div>'
    return f'<div style="position:absolute;left:{x}px;top:{y}px">{o}</div>'
def D(y,sz,t,f='Abril Fatface',c=I,wt=400,x=60,w=880,lh=.96,ex='',ls=None):
    ls=-sz*.02 if ls is None else ls
    st='-webkit-text-stroke:1.5px currentColor;' if 'Reenie' in f else ''
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:{wt} {sz}px/{lh} \'{f}\';letter-spacing:{ls:.1f}px;color:{c};{st}{ex}">{t}</div>'
def H(y,sz,t,**k): return D(y,sz,t,'Cas',ls=0,**k)
def X(y,sz,t,**k): return D(y,sz,t,'Inter Tight',wt=k.pop('wt',900),ls=-sz*.035,**k)
def BX(y,sz,t,bg,f='Inter Tight',wt=900,x=60):
    r=f in('Cas','Ins');
    if r: sz*=(.86 if f=='Cas' else .98)
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{"white-space:nowrap;" if r else "max-width:850px;"}padding:{"8px 28px 20px 24px" if r else "6px 26px 16px"};background:{bg};color:{I};font:{("600" if f=="Cas" else "400") if r else wt} {sz:.0f}px/{1 if r else 1.04} \'{f}\';letter-spacing:{-sz*.018 if r else -sz*.03:.1f}px">{t}</div>'
def fade(rgb,h1=31,h2=44): return f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba({rgb},1) 0%,rgba({rgb},.97) {h1}%,rgba({rgb},0) {h2}%)"></div>'
PK,CR,YL='255,190,224','255,248,234','230,255,92'
def bal(word,x,y,width,col,t0=0.,seed=0,st=.07,touch=10):
    from PIL import ImageFilter as Fi
    L=[letter(ch,420,col,seed+i*3,[-5,4,-4,5,-4,4,-5][i%7]) for i,ch in enumerate(word)];dy=[-9,8,-6,9,-8,6,-6]
    H=max(l.height for l in L)+60;pos=[0];edge=lambda l,i,side:None
    def prof(l,i):
        a=np.zeros((H,l.width),bool);t=30+int(dy[i%7]*2);h=min(l.height,H-t);a[t:t+h]=np.asarray(l)[:h,:,3]>128;return a
    P=[prof(l,i) for i,l in enumerate(L)]
    for i in range(1,len(L)):
        A,B=P[i-1],P[i];ra=np.where(A.any(1),A.shape[1]-1-A[:,::-1].argmax(1),-9999);lb=np.where(B.any(1),B.argmax(1),9999)
        ra=np.maximum.reduce([np.roll(ra,q) for q in range(-18,19,6)]);pos.append(pos[-1]+int((ra-lb).max())-touch)
    l0=P[0].any(0).argmax();rN=pos[-1]+L[-1].width-1-P[-1].any(0)[::-1].argmax();k=width/(rN-l0);o=[]
    for i,l in enumerate(L):
        im=l.resize((int(l.width*k),int(l.height*k)),Image.LANCZOS);fn=f'reel/b_{word}_{col}_{i}.png'
        pad=Image.new('RGBA',(im.width+40,im.height+40));sh=Image.new('RGBA',pad.size);sh.paste((40,5,30,120),(25,31),im.split()[3])
        pad=Image.alpha_composite(pad,sh.filter(Fi.GaussianBlur(8)));q=Image.new('RGBA',pad.size);q.paste(im,(20,20));pad=Image.alpha_composite(pad,q);pad.save(fn)
        o.append((fn,int(x+(pos[i]-l0)*k-20),int(y-70*k-20+dy[i%7]*2*k),t0+i*st,i))
    return o
E1='eq=brightness={}:saturation={}:contrast={}'
R={}
R['Recap']=dict(sc=[('32010489',4.2,7.5,E1.format(.05,1.25,1.05),'',fade(PK,30,45)+LG(56,222,420,I)+D(330,118,'My 2026<br>business recap:')+H(1130,112,'that’s it. that’s the whole recap.',c=I,x=60,w=880,ex='').replace('color:#2B2A3A','color:#2B2A3A').replace('<div style="','<div style="background:'+N+';padding:6px 24px 12px;box-sizing:border-box;white-space:nowrap;font-size:88px!important;',1) if 0 else fade(PK,30,45)+LG(56,222,420,I)+D(330,118,'My 2026<br>business recap:')+BX(1300,92,'that’s it. that’s the recap.',N,'Cas',400),
   bal('ICED',60,640,560,'pink',.0)+bal('COFFEE',60,900,860,'pink',.35,40))],mus=(118,[45,41,48,43]))
R['Overthink']=dict(sc=[('36500056',.3,5.7,E1.format(.06,1.2,1.04),'','<div style="position:absolute;filter:drop-shadow(0 0 9px rgba(50,15,20,.9))">'+LG(285,1395,420,C)+'</div>'+''.join(X(y,118,t,c=N,x=90,w=900,ex='text-align:center;text-shadow:0 3px 22px rgba(50,15,20,.75),0 0 3px rgba(50,15,20,.6)') for y,t in [(360,'can’t wait to'),(480,'overthink'),(600,'every single'),(720,'caption')])+D(850,250,'in 2027',c=C,x=90,w=900,ex='text-align:center;text-shadow:0 3px 26px rgba(50,15,20,.8)'),[])],mus=(96,[48,45,41,43]))
def step(n,h,sub,bg): return fade(CR,31,43)+LG(56,222,420,I)+D(330,124,'Fresh start for<br>your Instagram',c=K)+BX(800,150,n,N)+BX(1000,86,h,bg)+BX(1000+(104 if h.count('<br>')==0 else 193),84,sub,C,'Cas',400)
R['Fresh Start']=dict(sc=[
 ('6176548',3.2,2.6,E1.format(.05,1.15,1.04),'',fade(CR,31,43)+LG(56,222,420,I)+D(330,124,'Fresh start for<br>your Instagram',c=K)+BX(1230,96,'5 minutes. shoes optional.',O,'Cas',400),bal('2027',60,790,760,'pink',.0,7,.07)),
 ('8946986',3,3.0,E1.format(.10,1.3,1.08),'',step('1','Fix your bio.','what you do + who it’s for',O),[]),
 ('40923860',1,3.0,E1.format(.03,1.2,1.05),'',step('2','Pin your 3 best.','new people look there first',B),[]),
 ('13737095',4,3.0,E1.format(.05,1.3,1.06),'',step('3','Pick two days.','post then. ignore the rest.',O),[]),
 ('7613582',2.6,2.4,E1.format(.08,1.2,1.05),'',step('4','Now go live<br>your life.','save this for Monday',N),[])],mus=(120,[45,41,48,43]))
def me(l): return fade('236,186,243',30,43)+LG(56,222,420,I)+D(330,118,'Everything I did<br>instead of posting',ex='white-space:nowrap',ls=-3)+BX(850,118,l,N,'Cas',400)
M=E1.format(-.02,1.12,1.10)
R['Instead of Posting']=dict(sc=[('me0927',.5,2.0,M,'',me('“okay. going to post.”'),[]),('me0937',2.2,2.0,M,'',me('fluffed the blankets.'),[]),('me0938',.6,2.0,M,'',me('styled the fruit.'),[]),
 ('me0940',4.2,2.0,M,'crop=iw*0.54:ih*0.54:iw*0.32:ih*0.12',me('did the junk drawer.'),[]),('me0948',2.4,2.0,M,'',me('pillow chop. (crucial.)'),[]),('me0947',1.0,2.0,M,'',me('checked on a plant.'),[]),('me0959',0,2.2,M,'setpts=1.6*PTS',me('posting is so tiring.'),[])],mus=(120,[45,41,48,43]))
tpl=lambda extra:fade(YL,33,45)+LG(56,222,420,I)+D(325,106,'The Reel you make<br>before your coffee<br>gets cold',ex='white-space:nowrap')+extra
q=BX(985,72,'“What people think<br>is hard about ____.<br>What’s actually hard.”',C)
R['Steal This Reel']=dict(sc=[
 ('13736698',2.2,2.5,E1.format(.02,1.2,1.04),'',tpl(BX(860,88,'1. film your coffee. 7 seconds.',O,'Cas',400)),[]),
 ('13736698',4.7,5.0,E1.format(.02,1.2,1.04),'',tpl(BX(860,88,'2. put this on it:',O,'Cas',400)+q),[]),
 ('13736698',9.0,2.5,E1.format(.02,1.2,1.04),'',tpl(BX(860,88,'3. post it. drink the coffee.',O,'Cas',400)+q),[])],mus=(110,[41,43,45,48]))

SH='text-shadow:0 2px 5px rgba(30,15,20,.45),0 3px 30px rgba(30,15,20,.65)'
def SG(x=60,y=1400,c=C,w=360): return f'<div style="position:absolute;filter:drop-shadow(0 1px 5px rgba(30,15,20,.75))">{LG(x,y,w,c)}</div>'
def TB(y,sz,t,bg='#FFF8EA',x=60): return ''.join(f'<div style="position:absolute;left:{x}px;top:{y+i*int(sz*1.27)}px;padding:0 20px {int(sz*.12)}px;background:{bg};color:{I};font:400 {sz}px/1.15 \'Abril Fatface\';letter-spacing:{-sz*.02:.1f}px;white-space:nowrap">{l}</div>' for i,l in enumerate(t.split('|')))
NB=E1.format(-.01,1.12,1.08)
R={}
def me(l,y=1130): return TB(292,92,'Everything I did|instead of posting')+BX(y,112,l,N,'Ins',400)+SG()
R['Instead of Posting']=dict(sc=[('me0927',.5,2.0,NB,'',me('“okay. going to post.”'),[]),('me0937',2.2,2.0,NB,'',me('fluffed the blankets.'),[]),('me0938',.6,2.0,NB,'',me('styled the fruit.'),[]),
 ('me0940',4.2,2.0,NB,'crop=iw*0.54:ih*0.54:iw*0.32:ih*0.12',me('did the junk drawer.'),[]),('me0948',2.4,2.0,NB,'',me('pillow chop. (crucial.)'),[]),('me0947',1.0,2.0,NB,'',me('checked on a plant.'),[]),('me0959',0,2.2,NB,'setpts=1.6*PTS',me('posting is so tiring.'),[])],mus=(120,[45,41,48,43]))
IOP=R['Instead of Posting']
def ps(t,l,bg): return D(284,140,'My posting<br>schedule',c=C,ex=SH,ls=-3)+BX(1020,118,t,N)+BX(1165,112,l,bg,'Cas',400)+SG()
R['My Posting Schedule']=dict(sc=[('13737095',4,2.0,E1.format(.0,1.2,1.05),'',ps('9:02 AM','today I’m posting.',C),[]),('me0929',0,2.0,NB,'',ps('10:30 AM','errands first.',O),[]),('7613582',2.6,2.0,E1.format(.05,1.15,1.04),'',ps('12:15 PM','okay, after lunch.',O),[]),
 ('3403283',2,2.0,E1.format(.06,1.15,1.05),'',ps('6:40 PM','right after this.','#FF7A6B'),[]),('me0941',5.4,2.0,NB,'',ps('11:58 PM','tomorrow.',O),[])],mus=(120,[45,41,48,43]))
R['Recap']=dict(sc=[('13736698',2.4,7.5,E1.format(.03,1.2,1.03),'',D(240,112,'My 2026<br>business recap:',c=C,ex=SH)+BX(1270,92,'that’s it. that’s the recap.',N,'Cas',400)+SG(),bal('ICED',60,500,470,'pink',.0)+bal('COFFEE',60,725,800,'pink',.35,40))],mus=(118,[45,41,48,43]))
MPS=R['My Posting Schedule']
R['Overthink']=dict(sc=[('36500056',.3,5.7,E1.format(.06,1.2,1.04),'',''.join(X(y,112,t,c='#FFF3A8',x=90,w=900,wt=800,ex='text-align:center;'+SH) for y,t in [(330,'can’t wait to'),(445,'overthink'),(560,'every single'),(675,'caption'),(790,'in 2027')])+SG(360,1395),[])],mus=(96,[48,45,41,43]))
def lx(t): return X(300,82,'trying to recreate a',c=C,x=60,w=900,wt=700,ex='text-align:center;'+SH)+D(388,128,'slow luxury<br>morning',c=C,x=60,w=900,ex='text-align:center;'+SH,ls=-3)+X(650,82,'in a house where',c=C,x=60,w=900,wt=700,ex='text-align:center;'+SH)+X(740,82,'somebody needs a snack',c=C,x=40,w=940,wt=700,ex='text-align:center;white-space:nowrap;'+SH)+SG(330,1395)
R['Slow Morning']=dict(sc=[('me0941',1.2,1.8,NB,'',lx(0),[]),('32579061',1.6,2.0,E1.format(.05,1.1,1.02),'',lx(0),[]),('me0947',.4,2.0,NB,'',lx(0),[]),('me0938',.6,2.0,NB,'',lx(0),[])],mus=(96,[48,45,41,43]))

def ST(x,y,w,c,r=0): return f'<svg width="{w}" height="{w}" viewBox="0 0 100 100" style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg)"><path fill="{c}" d="M50 3L62 38L98 38L69 59L80 95L50 73L20 95L31 59L2 38L38 38Z"/></svg>'
SF='text-shadow:0 1px 14px rgba(60,20,30,.45)'
CT='text-align:center;white-space:nowrap;'
R={}
R['Love Language']=dict(sc=[('35576553',.2,7.6,E1.format(.03,1.2,1.03),'setpts=1.55*PTS',D(250,92,'“What’s your<br>love language?”',c=K,x=40,w=920,ex=CT,ls=-2)+''.join(D(590+i*118,72,t,'Abril Fatface',c=C,x=40,w=920,ex=CT+SH,ls=-1) for i,t in enumerate(['a viral post','a double shot of espresso','a package I forgot about','a repeat customer','nobody needing a snack']))+SG(320,1395),[])],mus=(112,[41,43,45,48]))
R['Heres to 2027']=dict(sc=[('8958038',.3,6.5,E1.format(.04,1.15,1.03),'',''.join(X(292+i*106,118,t,c='#FFF3A8',x=30,w=1020,ex=CT+SF) for i,t in enumerate(['HERE’S TO','A 2027 FULL OF','LONG LUNCHES','GOOD GOSSIP','& VIRAL POSTS']))+ST(130,205,80,'#FFF3A8',-10)+ST(830,235,58,'#FFF3A8',12)+ST(110,850,58,'#FFF3A8',8)+ST(790,870,88,'#FFF3A8',-8)+SG(360,1395),[])],mus=(120,[45,41,48,43]))
R['Fries and a Plan']=dict(sc=[('4676469',22.3,6.5,E1.format(.03,1.12,1.03),'',D(270,122,'you don’t need<br>a 5 AM routine.',c=I,x=40,w=860,ls=-3)+D(545,122,'you need fries<br>and a plan.',c=C,x=40,w=900,ls=-3,ex=SF)+LG(56,1395,360,I),[])],mus=(114,[48,45,41,43]))
def nf(n,l): return TB(292,96,'5 Reels to make|with no face')+BX(1010,120,n,N)+BX(1158,92,l,C,'Cas',400)+SG()
R['No Face Needed']=dict(sc=[('7308229',1.0,2.2,E1.format(.06,1.15,1.04),'',nf('1','the tiny finishing touch'),[]),('7233781',5.5,2.2,E1.format(.0,1.15,1.05),'crop=iw*0.56:ih*0.56:iw*0.36:ih*0.44',nf('2','your hands, packing it up'),[]),('me0940',4.2,2.2,NB,'crop=iw*0.54:ih*0.54:iw*0.32:ih*0.12',nf('3','the mess behind it'),[]),
 ('13737095',4,2.2,E1.format(.03,1.2,1.05),'',nf('4','one slow, satisfying pour'),[]),('me0927',.3,2.2,NB,'',nf('5','your feet, walking in'),[])],mus=(118,[45,41,48,43]))
def lm(l,m): 
    c=lambda y,h,L,bg:BX(y,84,h,bg)+f'<div style="position:absolute;left:60px;top:{y+112}px;width:800px;padding:26px 34px 30px;background:#fffdf8;color:{I};font:600 52px/1.3 \'Inter Tight\';letter-spacing:-1px">'+'<br>'.join(L)+'</div>'
    return c(270,'Less of this:',l,'#FF7A6B')+(c(780,'More of this:',m,N) if m else '')+LG(56,1310,360,I)
LA=['Happy Monday!','We’re so excited to…','Come see us!'];MA=['This cake almost didn’t happen.','What $40 gets you in here.','Nobody orders this. They should.']
LB=['A flyer you made at midnight','A quote about hustling','A stock photo of a handshake'];MB=['The table before customers','Your hands, making the thing','What the regulars always get']
R['Less and More']=dict(sc=[('40047540',.1,2.4,E1.format(.03,1.2,1.03),'setpts=1.2*PTS',lm(LA,None),[]),('40047540',2.1,4.8,E1.format(.03,1.2,1.03),'setpts=1.2*PTS',lm(LA,MA),[]),
 ('13172912',1,2.4,E1.format(.0,1.2,1.03),'',lm(LB,None),[]),('13172912',3.4,5.0,E1.format(.0,1.2,1.03),'',lm(LB,MB),[])],mus=(108,[48,45,41,43]))

KEEP={k:R[k] for k in ('No Face Needed','Less and More','Heres to 2027')}
R=dict(KEEP);R['Instead of Posting']=IOP;R['My Posting Schedule']=MPS
def CM(y,rows):
    o='';cols=['#DCC8F5','#FF7A6B','#9AB8C2','#E6FF5C']
    for n,(who,t,c) in enumerate(rows):
        o+=f'<div style="display:flex;gap:22px;align-items:flex-start;margin-bottom:26px"><div style="flex:none;width:84px;height:84px;border-radius:50%;background:{cols[c]};color:{I};font:900 44px/84px \'Inter Tight\';text-align:center">{who[0]}</div><div style="background:#fffdf8;border-radius:26px;padding:14px 28px 20px;color:{I};box-shadow:0 6px 24px rgba(40,10,30,.16)"><div style="font:800 34px/1.2 \'Inter Tight\'">{who}</div><div style="font:500 50px/1.18 \'Inter Tight\';letter-spacing:-1px">{t}</div></div></div>'
    return f'<div style="position:absolute;left:56px;top:{y}px;width:840px">{o}</div>'
Q=E1.format(.03,1.12,1.03)
hd=TT(228,[('b',108,'Posted our hours'),('s',108,'on Instagram')])
C1=[('Dana','what are your hours?',0)];C2=C1+[('My shop','9 to 5! 💛'.replace(' 💛',''),3)];C3=C2+[('Dana','so are you open at 9',0)];C4=C3+[('My shop','yes',3)];C5=C4+[('Greg','what are your hours',1)]
R['What Are Your Hours']=dict(sc=[('4676469',18.5,1.9,Q,'',hd+CM(520,C1),[]),('4676469',20.4,1.7,Q,'',hd+CM(520,C2),[]),('4676469',22.1,1.9,Q,'',hd+CM(520,C3),[]),('4676469',24.0,1.3,Q,'',hd+CM(520,C4),[]),('4676469',25.3,2.6,Q,'',hd+CM(520,C5)+LG(56,1395,360,I),[])],mus=(114,[48,45,41,43]))
h2=TT(274,[('b',108,'Small business'),('s',108,'comment section:')])
M1=[('Mom','So proud of you!!!!',0)];M2=M1+[('Mom','How do I share this',0)];M3=M2+[('Mom','SHARE',0)];M4=M3+[('Aunt Linda','Happy birthday Kevin',1)];M5=M4+[('Mom','Linda call me',0)]
W=E1.format(.03,1.15,1.03)
R['Comment Section']=dict(sc=[('37210928',.2+0*1,1.7,W,'setpts=2*PTS',h2+CM(572,M1),[]),('37210928',1.05,1.7,W,'setpts=2*PTS',h2+CM(572,M2),[]),('37210928',1.9,1.6,W,'setpts=2*PTS',h2+CM(572,M3),[]),('37210928',2.7,2.0,W,'setpts=2*PTS',h2+CM(572,M4),[]),('37210928',3.7,2.6,W,'setpts=2*PTS',h2+CM(572,M5)+LG(56,1440,360,I),[])],mus=(120,[45,41,48,43]))
def mt(role,l,x=''): return TT(274,[('b',150,'Meet'),('s',146,'the team')])+BX(1030,96,role,N)+BX(1160,x or 92,l,C,'Cas',400)+SG()
R['Meet the Team']=dict(sc=[('7806870',4,2.1,E1.format(.0,1.12,1.03),'',mt('Marketing','me.'),[]),('7308229',1.5,2.1,E1.format(.05,1.15,1.04),'',mt('Shipping','me, but with tape.'),[]),('me0940',4.2,2.2,NB,'crop=iw*0.54:ih*0.54:iw*0.32:ih*0.12',mt('Accounting','it’s in here somewhere.'),[]),
 ('me0948',2.4,2.3,NB,'',mt('HR','I’ve been written up. by me.'),[]),('me0938',.6,2.4,NB,'',mt('Intern','also me. paid in martinis.'),[]),('me0959',0,2.4,NB,'setpts=1.6*PTS',mt('CEO','currently in a meeting.'),[])],mus=(120,[45,41,48,43]))
def rc(L): return TB(244,76,'My business,<br>by the numbers')+''.join(f'<div style="position:absolute;left:60px;top:{800+i*112}px;padding:4px 24px 14px;background:{"#fffdf8" if i%2 else N};color:{I};font:800 56px/1.35 \'Inter Tight\';letter-spacing:-1.6px;white-space:nowrap">{t}</div>' for i,t in enumerate(L))+LG(56,1400,360,I)
RL=['Posts planned: 365','Posts posted: 11','“Quick” trips to Target: 94','Times I got “one thing”: 0','Iced coffees: don’t.']
bb=bal('2026',60,520,620,'pink',.0,7,.06)
R['By the Numbers']=dict(sc=[('35576553',.1,1.6,E1.format(.03,1.2,1.03),'setpts=2*PTS',rc(RL[:1]),bb)]+[('35576553',.15+.75*n,1.5 if n<4 else 2.8,E1.format(.03,1.2,1.03),'setpts=2*PTS',rc(RL[:n+1]),[(f,x,y,-9,j) for f,x,y,_,j in bb]) for n in range(1,5)],mus=(118,[45,41,48,43]))
def bi(lab,bg,L,foot): return TB(280,96,'Fix your bio|in 60 seconds')+BX(560,80,lab,bg)+f'<div style="position:absolute;left:60px;top:672px;width:810px;padding:36px 40px 42px;background:#fffdf8;color:{I};font:600 56px/1.32 \'Inter Tight\';letter-spacing:-1.4px;box-shadow:0 8px 30px rgba(40,10,30,.18)">'+'<br>'.join(L)+'</div>'+(BX(1080,96,foot,N,'Cas',400) if foot else '')+LG(590,1285,340,I)
Z=E1.format(.0,1.15,1.03);m1=lambda t:f'<span style="background:{N}">{t}</span>'
R['Fix Your Bio']=dict(sc=[('13172912',.3,2.8,Z,'',bi('Before','#FF7A6B',['Dreamer. Doer. Dog mom.','Living my best life','DM for inquiries'],'okay but what do you sell'),[]),('13172912',3.1,2.3,Z,'',bi('After',O,[m1('Custom cakes in Tampa')],'1. what + where'),[]),('13172912',5.4,2.3,Z,'',bi('After',O,['Custom cakes in Tampa',m1('Birthdays, weddings, Tuesdays')],'2. who it’s for'),[]),('13172912',7.2,3.2,Z,'',bi('After',O,['Custom cakes in Tampa','Birthdays, weddings, Tuesdays',m1('Order 2 weeks ahead. Tap below')],'3. how to buy it'),[])],mus=(108,[48,45,41,43]))
def ro(*L): return TT(274,[('s',106,'the reality of owning'),('b',112,'a small business')])+''.join(BX(600+n*134,100,t,b,'Cas',400) for n,(t,b) in enumerate(L))+SG()
Y=E1.format(.03,1.12,1.02);a=('I gave myself the day off.',C);b_=('I was denied.',N)
R['Day Off']=dict(sc=[('38502131',2,1.9,Y,'',ro(),[]),('38502131',3.9,2.0,Y,'',ro(a),[]),('38502131',5.9,3.4,Y,'',ro(a,b_),[])],mus=(114,[48,45,41,43]))
def gl(x): return TB(880,104,'Owning a business|is so glamorous.')+(BX(1190,92,'my mother thinks',N,'Cas',400)+BX(1294,92,'I’m between jobs.',N,'Cas',400) if x else '')+LG(56,1410,360,I)
R['So Glamorous']=dict(sc=[('5379726',.3,2.5,Y,'setpts=1.7*PTS',gl(0),[]),('5379726',1.77,4.6,Y,'setpts=1.7*PTS',gl(1),[])],mus=(118,[45,41,48,43]))
# Trial versions: same idea as the main Reel, but a different clip and different words
def TR(name,clip,ss,rows,lines,y0=560,gap=132,sz=92,eq=(.02,1.12,1.02),slow=1.,first=1.7,last=2.8,bub=None,mus=(116,[45,41,48,43]),crop=''):
    sc=[];t=ss;n=len(bub or lines)
    for i in range(n+1):
        body=CM(y0,bub[:i]) if bub else ''.join(BX(y0+j*gap,sz,l,N if j==len(lines)-1 else C,'Cas',400) for j,l in enumerate(lines[:i]))
        w=len(((bub[i-1][1] if bub else lines[i-1]) if i else ' '.join(x[2] for x in rows)).split());d=first if i==0 else max(1.15,.65+.24*w)
        if i==n: d=max(last,d+1.2)
        sc.append((clip,round(t,2),round(d,2),E1.format(*eq),','.join(z for z in (crop,f'setpts={slow}*PTS' if slow!=1 else '') if z),TT(226,rows)+body+SG(),[]));t+=d/slow
    R['T '+name]=dict(sc=sc,mus=mus);R['T '+name]['len']=(clip,round(t,2))
b_=lambda t,z=112:('b',z,t); s_=lambda t,z=112:('s',z,t)
TR('Hours','39195449',.2,[b_('Customers love',108),s_('to read.',124)],0,y0=530,bub=[('My shop','We’re open 9 to 5!',3),('Dana','are you open',0),('My shop','yes! 9 to 5!',3),('Dana','like today?',0),('Greg','what time do you close',1)])
TR('Numbers','31647305',.2,[b_('2026, reviewed',108),s_('by me, the staff',108)],['business plans made: 14','business plans followed: 0','naps: classified'])
TR('Heres','36775800',.1,[s_('this year',124),b_('we are:',130)],['charging what it’s worth.','eating lunch sitting down.','posting the blurry one.'],y0=600)
TR('Bio','25798542',.1,[b_('Your bio has',118),s_('three jobs.',124)],['say what you sell.','say who it’s for.','say how to get it.','“vibes” is not a product.'],y0=890,gap=118,sz=84,slow=1.7)
TR('Schedule','32543608',.2,[s_('the best time to post,',100),b_('according to me',104)],['Mon: after coffee','Tue: after lunch','Wed: after this show','Thu: after martinis','Fri: next week'],y0=560,gap=122,sz=88)
TR('No Face','18007710',.2,[b_('Hate being',124),s_('on camera?',128)],['film your hands.','film the mess.','film the finished thing.','go eat a taco.'],y0=880,gap=118,sz=88)
TR('Instead','me0941',.2,[b_('My house is',124),s_('spotless.',134)],['because I had','a post due.'],y0=1080)
TR('Less','40047437',.2,[s_('instead of',110),b_('“Happy Friday!”',112)],['post what sold out first.','post what almost got tossed.','post what you’d order.'],y0=560,slow=1.3)
TR('Team','6485653',.2,[b_('Staff meeting',114),s_('went great.',124)],['who came: me','snacks: yes','decisions: none'],y0=1010)
TR('Comments','31605029',.2,[b_('My mom is my',112),s_('whole algorithm.',116)],0,y0=510,bub=[('Mom','Beautiful!!!',0),('Mom','Which one is the heart',0),('Mom','I told Carol',0),('Carol','Who is this',1)],slow=1.5)
TR('Day Off','37368912',.2,[b_('I asked my boss',108),s_('for the day off.',118)],['she said no.','she is me.'],y0=560,slow=1.15)
TR('Glamorous','6586070',.2,[b_('My family thinks',104),s_('I’m on my phone all day',96)],['I am.','it’s how I take orders, Susan.'],y0=1010,sz=88)
TR('Shop','7308229',.05,[b_('Running a shop',112),s_('is mostly this:',116)],0,y0=530,first=1.5,last=2.4,bub=[('Me','We’re open 9 to 5!',3),('Dana','are you open',0),('Me','yes! 9 to 5!',3),('Dana','like today?',0),('Greg','what time do you close',1)])
TR('Comeback','3403283',.2,[b_('How to come back',108),s_('to Instagram:',124)],['no apology.','no big announcement.','great shoes.'],y0=1010,gap=122,sz=92)
TR('Translated','31421662',.1,[b_('Small business owner,',88),s_('translated:',124)],['“day off” (cuter chair)','“quick errand” (supply run)','“one last thing” (there are nine)','“almost done” (no she isn’t)'],y0=520,gap=126,sz=88,eq=(.05,1.15,1.03),slow=4.34)
TR('Roast','9213505',14,[b_('Let me roast',124),s_('your Instagram.',134)],['nicely. mostly.','you get: what’s working,','what I’d fix first,','and a brand new bio.','comment ROAST. only 5 spots.'],y0=790,gap=116,sz=90,eq=(.05,1.18,1.03),slow=1.25,first=1.6,last=3.4)
sp=iu.spec_from_file_location('m','/home/claude/college-plan-media/scripts/make_music.py');m=iu.module_from_spec(sp);sp.loader.exec_module(m);SR=m.SR
def music(fn,dur,bpm,roots):
    bt=60/bpm;x=np.zeros(int(dur*SR));qn=int(math.ceil(dur/bt))
    for q in range(qn):
        t=q*bt;m.add(x,m.kick()*.9,t);m.add(x,m.hat(.09)*.5,t+bt/2)
        if q%2: m.add(x,m.snare_soft()*.55,t)
        r=roots[(q//4)%len(roots)]
        for k,o in enumerate((0,12,0,12)):
            n=int(.12*SR);m.add(x,m.lowpass(m.tone(m.note(r+o),n,(1,.6,.4,.3)),900)*m.env(n,d=.12)*.7,t+k*bt/4)
        if q%2==0:
            for iv in ((12,15,19) if r==45 else (12,16,19)):
                n=int(.3*SR);m.add(x,m.tone(m.note(r+iv+12),n)*m.env(n,d=.18)*.16,t+bt/2)
    x=np.tanh(x*.9);x*=.7/np.abs(x).max();f=int(.12*SR);x[-f:]*=np.linspace(1,0,f)
    w=wave.open(fn,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
# keep words off the top and left edge: everything moves in and down and shrinks a touch (full-width fades stay put)
SF0=(50,90,.93);SF={'Heres to 2027':(34,40,.93)}
SAFE="""([dx,dy,k])=>{for(const e of document.body.lastElementChild.children){const r=e.getBoundingClientRect();if(r.width>=1070)continue;const t=getComputedStyle(e).transform;const L=parseFloat(getComputedStyle(e).left)||0,T=parseFloat(getComputedStyle(e).top)||0;e.style.transformOrigin='0 0';e.style.transform=`translate(${56+dx+(L-56)*k-L}px,${226+dy+(T-226)*k-T}px) scale(${k})`+(t=='none'?'':' '+t)}}"""
look='look' in sys.argv;want=[a for a in sys.argv[1:] if a!='look'] or list(R)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    for r in want:
        for i,x in enumerate(R[r]['sc']):
            open('reel/t.html','w').write(f'<meta charset=utf-8><style>{css}body{{background:transparent}}</style><div style="position:relative;width:1080px;height:1920px;overflow:hidden">{x[5]}</div>')
            g.goto('file:///home/claude/fm/reel/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(250);g.evaluate(SAFE,list(SF.get(r,SF0)));g.screenshot(path=f'reel/{r}{i}.png',omit_background=True)
for r in want:
    sc=R[r]['sc'];fr=[]
    for i,(c,ss,d,eq,cr,_,bl) in enumerate(sc):
        f=f"[0:v]{cr+',' if cr else ''}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,{eq},noise=alls=4:allf=t,setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0[o0]";inp=[]
        for k,(fn,bx,by,t0,j) in enumerate(bl):
            dx,dy,K=SF.get(r,SF0);w0,h0=Image.open(fn).size;im2=Image.open(fn).convert('RGBA').resize((int(w0*K),int(h0*K)));fn=f'reel/bl{k}.png';im2.save(fn);bx=int(56+dx+(bx-56)*K);by=int(226+dy+(by-226)*K)
            inp+=['-i',fn]
            f+=f";[o{k}][{k+2}:v]overlay=x={bx}:y='{by}+5*sin(2.0*t+{j*.5:.1f})+if(lt(t,{t0+.28:.2f}),1500*pow(max(0,({t0+.28:.2f}-t))/.28,2),0)':eval=frame[o{k+1}]"
        f+=f";[o{len(bl)}]format=yuv420p[z]"
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-i',f'vid/{c}.mp4','-i',f'reel/{r}{i}.png',*inp,'-filter_complex',f,'-map','[z]','-an']
        if look: subprocess.run(cmd+['-ss',str(min(1.6,d-.3)),'-frames:v','1',f'reel/L{i}.png'],check=True);fr.append(f'reel/L{i}.png')
        else: subprocess.run(cmd+['-t',str(d),'-r','30','-c:v','libx264','-crf','21','-maxrate','12M','-bufsize','24M','-preset','veryfast',f'reel/S{i}.mp4'],check=True)
    if look: subprocess.run(['montage',*fr,'-resize','400x','-tile',f'{len(fr)}x','-geometry','+4+4',f'reel/look_{r.replace(" ","_")}.jpg'],check=True)
    else:
        open('reel/l2.txt','w').write(''.join(f"file 'S{i}.mp4'\n" for i in range(len(sc))));T=sum(x[2] for x in sc);music('reel/m2.wav',T,*R[r]['mus'])
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i','reel/l2.txt','-i','reel/m2.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ac','2','-shortest','-movflags','+faststart',f'send/Reel {r}.mp4'],check=True)
