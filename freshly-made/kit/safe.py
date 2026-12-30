# Keep cover words clear of the profile-grid crop (Instagram trims ~34px off each side of a 4:5 post).
JS='''(panels)=>{const L=90,R=990;const done=[];
const has=e=>[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim());
const els=[...document.querySelectorAll('div,h1,svg[aria-label]')].filter(e=>getComputedStyle(e).position=='absolute'&&(e.tagName=='svg'||has(e)||(e.children.length&&[...e.children].every(c=>['SPAN','BR','B'].includes(c.tagName))&&e.textContent.trim())));
for(const e of els){const bg=getComputedStyle(e).backgroundColor;let r;if(e.tagName=='svg'||bg!='rgba(0, 0, 0, 0)')r=e.getBoundingClientRect();else{const g=document.createRange();g.selectNodeContents(e);r=g.getBoundingClientRect()}
const p=Math.floor((r.left+r.width/2)/1080);if(!panels.includes(p)||r.width<4)continue;const l=r.left-p*1080,rt=r.right-p*1080;let dx=0,k=1;
if(l<L-6)dx=L-l;if(rt+dx>R+6){k=Math.min(1,(R-Math.max(L,l+dx))/r.width);if(l+dx>L&&k<.86){dx-=(rt+dx-R);k=1}}
if(!dx&&k==1)continue;const t=getComputedStyle(e).transform;e.style.transformOrigin='left top';e.style.transform=`translate(${dx}px,0) scale(${k})`+(t=='none'?'':' '+t);done.push([p,(e.textContent||'logo').trim().slice(0,28),Math.round(dx),+k.toFixed(3)])}
return done}'''
def fix(page,panels=(0,)): 
    r=page.evaluate(JS,list(panels))
    if r: print('  safe:',r)
