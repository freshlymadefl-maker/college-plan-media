import json,re,sys,os,safe
from playwright.sync_api import sync_playwright
from PIL import Image
B={v:k for k,v in json.load(open('blobs.json')).items()};D=json.load(open('decks.json'))
F='file:///home/claude/fm/fonts/'
css=f"""@font-face{{font-family:'Abril Fatface';src:url({F}fontsource-abril-fatface-6.0.0/package/files/abril-fatface-latin-400-normal.woff2)}}
@font-face{{font-family:'Reenie Beanie';src:url({F}fontsource-reenie-beanie-6.0.0/package/files/reenie-beanie-latin-400-normal.woff2)}}
@font-face{{font-family:'Libre Caslon Condensed';font-weight:600;font-style:italic;src:url({F}scr/fontsource-libre-caslon-condensed/package/files/libre-caslon-condensed-latin-600-italic.woff2)}}
@font-face{{font-family:'Instrument Serif';font-style:italic;src:url({F}scr/fontsource-instrument-serif/package/files/instrument-serif-latin-400-italic.woff2)}}
@font-face{{font-family:'Inter Tight';font-weight:100 900;src:url({F}fontsource-variable-inter-tight-6.0.2/package/files/inter-tight-latin-wght-normal.woff2)}}body{{margin:0}}"""
want=sys.argv[1:] or list(D)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for d in want:
        ims=[]
        for i,f in enumerate(D[d]):
            s=open(f'canvas/project/{f}.dc.html').read();s=s[s.index('<div style="position: relative'):s.index('</x-dc>')]
            s=re.sub(r'/_blob/(\w+)',lambda m:f'file:///home/claude/fm/img/{B[m[1]]}.jpg',s)
            open('tmp.html','w').write(f'<meta charset=utf-8><style>{css}</style>{s}')
            g.goto('file:///home/claude/fm/tmp.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(250)
            if i==0: safe.fix(g)
            n=f'out/{d}-{i+1}.png';g.screenshot(path=n);ims.append(Image.open(n).convert('RGB'))
        c=min(4,len(ims));r=-(-len(ims)//c);W,H=480,600
        sh=Image.new('RGB',(c*(W+10),r*(H+10)),'#888')
        for k,im in enumerate(ims): sh.paste(im.resize((W,H)),(k%c*(W+10),k//c*(H+10)))
        sh.save(f'out/_{d}.png')
