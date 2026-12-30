import sys,json,math,glob
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
pts=np.array([(45,44),(53.6,39),(61.7,35.3),(70,33),(79,32.4),(88.5,33.6),(97,36),(106,39.2),(115.6,43),(126.6,46.8),(137,49),(146.6,48.9),(155,47.5),(162.4,45)])
c=np.polyfit(pts[:,0],pts[:,1],5);d=np.polyder(c)
def logo(font,cap=7.6):
    f=TTFont(font);gs=f.getGlyphSet();cm=f.getBestCmap()
    bp=BoundsPen(gs);gs[cm[ord('H')]].draw(bp);H=bp.bounds[3];s=cap/H*10
    out=[]
    for ch,(x,_) in zip('@FRESHLYMADEFL',pts):
        g=gs[cm[ord(ch)]];bp=BoundsPen(gs);g.draw(bp);b=bp.bounds;cx=(b[0]+b[2])/2
        cy=(b[1]+b[3])/2 if ch=='@' else H/2
        k=s*(.98 if ch!='@' else cap*1.02*10/(b[3]-b[1])/s)
        y=np.polyval(c,x);a=math.atan(np.polyval(d,x));p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
        ca,sa=math.cos(a)*k,math.sin(a)*k
        g.draw(TransformPen(p,(ca,sa,sa,-ca,x*10-ca*cx-sa*cy,y*10-sa*cx+ca*cy)));out.append(p.getCommands())
    return ''.join(out)
if __name__=='__main__':
    h='<body style="margin:0;background:#DECFC6"><img src="../../../mnt/user-data/uploads/0aabe673-image.png" width=904 style="display:block">'
    for n,w in [('josefin-sans',700),('kumbh-sans',700),('outfit',600),('lato',700),('jost',600)]:
        F=glob.glob(f'fonts/fontsource-{n}-*/package/files/{n}-latin-{w}-normal.woff2')[0]
        h+=f'<svg width=904 height=170 viewBox="0 270 2260 425"><path fill="#6377A8" d="{logo(F)}"/></svg><small>{n}</small>'
    open('gfx/l.html','w').write(h.replace('../../../mnt','/mnt'))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':904,'height':1350});g.goto('file:///home/claude/fm/gfx/l.html');g.screenshot(path='gfx/l.png')
