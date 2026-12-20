"""FreshlyMadeFL free cheat-sheet pins (1000x1500). Copy, replace GUIDES with NEW topics (never re-render an old one), run, LOOK at every PNG."""
import os, sys, pathlib
ROOT = pathlib.Path("/home/claude/college-plan-media")
sys.path.insert(0, str(ROOT / "pinterest/tools"))
from themes import THEMES
from playwright.sync_api import sync_playwright
from PIL import Image

W, H = 1000, 1500
OUT = os.environ.get("OUT", str(ROOT / "pinterest/freshlymadefl"))
os.makedirs(OUT, exist_ok=True)


def checklist(items, cols=2):
    lis = "".join(f'<li><span class="box"></span><span>{i}</span></li>' for i in items)
    return f'<ul class="check c{cols}">{lis}</ul>'


def sections(secs):
    out = ""
    for title, items in secs:
        out += f'<div class="sec">{title}</div>' + checklist(items, 2)
    return out


def steps(items):
    lis = "".join(f'<li><span class="num">{n}</span><span>{t}</span></li>' for n, t in enumerate(items, 1))
    return f'<ol class="steps">{lis}</ol>'


def table(rows, head=None):
    h = f'<tr><th>{head[0]}</th><th>{head[1]}</th></tr>' if head else ""
    r = "".join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows)
    return f'<table class="tbl">{h}{r}</table>'


def formula(lines, result):
    out = ""
    for i, (op, a, b) in enumerate(lines):
        out += f'<div class="fl"><span class="op">{op}</span><span class="fa">{a}</span><span class="fb">{b}</span></div>'
    out += f'<div class="fres"><span class="fa">{result[0]}</span><span class="fb">{result[1]}</span></div>'
    return out


def example(title, rows):
    r = "".join(f'<div class="exr"><span>{a}</span><b>{b}</b></div>' for a, b in rows)
    return f'<div class="ex"><div class="ext">{title}</div>{r}</div>'


def note(t):
    return f'<div class="note">{t}</div>'


def secs1(secs):
    return "".join(f'<div class="sec">{t}</div>' + checklist(i, 1) for t, i in secs)

GUIDES = [
    ("g68_books_2027", "sky", "Start Your 2027", "Books Right", "6 habits for a calmer tax season",
     steps(["Keep business money in its own account", "Log every sale the week it happens", "Log every expense with a category",
            "Snap a photo of every receipt", "Check your profit once a month", "Set aside part of each sale for taxes"])
     + example("Good to know", [("Self-employment tax", "Usually at $400+ net earnings"), ("SE tax rate", "12.4% + 2.9% = 15.3%"), ("Figured on", "92.35% of net earnings")])
     + note("Source: IRS Topic 554. Ask a tax pro about your own return.")),
    ("g69_fsa_buys", "blush", "FSA Money Left?", "What Often Counts", "Common eligible buys (check your plan)",
     checklist(["Pain + allergy medicine", "Cold + flu medicine", "Menstrual care products", "Bandages + first aid",
                "Contact lens solution", "Reading glasses", "Prescription copays", "Pregnancy tests"], 2)
     + example("Know your deadline", [("Grace period", "Up to 2&frac12; months, if offered"), ("Or carryover", "Up to $680 of 2026 money"), ("Not both", "Plans offer one or neither")])
     + note("OTC + menstrual products: CARES Act (IRS). Check your plan before you buy.")),
    ("g70_cake_minimum", "peach", "Set a Cake", "Order Minimum", "So small orders still pay you",
     formula([("", "Your hourly pay goal", "$20.00"), ("&times;", "Hours for your smallest cake", "2.5"), ("+", "Ingredients + box", "$14.00")], ("Minimum order", "$64.00"))
     + example("Say it up front", [("On your price list", "Custom cakes from $64"), ("Smaller order?", "Offer cupcakes instead"), ("Rush order?", "Add your rush fee")])
     + note("Example numbers. Use your own pay goal and costs.")),
    ("g71_batch_cost", "honey", "Candle Cost", "Per Batch", "Price the whole pour, then divide",
     formula([("", "Wax, fragrance + dye", "$38.40"), ("+", "12 jars, wicks + labels", "$24.00"), ("&divide;", "Candles poured", "12")], ("Cost per candle", "$5.20"))
     + example("Then price it", [("Add your time", "Hours &divide; candles"), ("Add profit", "Round to a clean price"), ("Re-check", "When supply prices change")])
     + note("Example numbers. Use your own supply costs.")),
    ("g72_order_wrapup", "lavender", "After-Holiday", "Order Wrap-Up", "Close out the busy season in an hour",
     checklist(["Mark every order shipped or picked up", "Follow up on any balance still due", "Note your 3 best-selling products",
                "Write down what sold out too fast", "Ask happy customers for a review", "Restock supplies for top sellers",
                "Set Valentine's order cutoff dates now"], 1)),
    ("g73_christmas_2027", "sage", "Christmas 2027", "Starts Now", "Before you forget what this year cost",
     formula([("", "What Christmas cost this year", "$1,200"), ("&divide;", "Paychecks Jan-Nov (twice a month)", "22")], ("Save per paycheck", "$54.55"))
     + example("Count it all", [("Gifts", "Family, teachers, swaps"), ("Food + travel", "Dinners, gas, flights"), ("Extras", "Wrap, cards, decor")])
     + note("Example numbers. Use your own total and paydays.")),
    ("g74_fsa_2027", "blush", "New FSA Year", "January Checklist", "Start 2027 with a plan, not a panic",
     checklist(["Confirm your 2027 election amount", "Find your plan's last day to use funds", "Grace period, carryover or neither?",
                "Know the claims deadline for 2026 receipts", "List planned costs: glasses, dental, copays", "Save every receipt in one folder"], 1)
     + example("2027 numbers", [("Health FSA max", "$3,500"), ("Max carryover into 2028", "$700")])
     + note("Source: IRS Rev. Proc. 2026-35 (via Mercer). Your plan's rules decide.")),
]

STAR = ('<svg style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px" viewBox="0 0 100 100">'
        '<path d="M50 0 C55 38 62 45 100 50 C62 55 55 62 50 100 C45 62 38 55 0 50 C38 45 45 38 50 0Z" fill="{c}"/></svg>')


def page(t, l1, l2, sub, body):
    return f"""<html><head><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:{t['bg']};font-family:Inter,sans-serif;position:relative;color:{t['text']}}}
.blob{{position:absolute;border-radius:50%;background:rgba(255,255,255,.45)}}
.top{{position:absolute;left:0;right:0;top:56px;text-align:center;padding:0 50px}}
.pill{{display:inline-block;background:{t['pill']};color:{t['ink']};font-weight:800;font-size:26px;letter-spacing:3px;padding:10px 28px;border-radius:50px}}
.h{{font-family:Poppins,sans-serif;font-weight:800;line-height:1.0;letter-spacing:-3px;white-space:nowrap}}
.l1{{color:{t['ink']};margin-top:22px}} .l2{{color:{t["pop"]};margin-top:12px}}
.sub{{color:{t['ink']};font-size:34px;font-weight:600;margin-top:16px}}
.card{{position:absolute;left:50px;right:50px;background:#fff;border:4px solid {t['ink']};border-radius:34px;
 padding:1.3em 1.5em;box-shadow:0 18px 44px rgba(40,25,30,.14);font-size:34px}}
.sec{{font-family:Poppins;font-weight:800;color:{t['pop']};font-size:.8em;letter-spacing:2px;text-transform:uppercase;margin:.7em 0 .35em}}
.sec:first-child{{margin-top:0}}
ul.check{{list-style:none;display:grid;column-gap:1em;row-gap:.45em}}
ul.c2{{grid-template-columns:1fr 1fr}} ul.c1{{grid-template-columns:1fr}}
ul.check li{{display:flex;align-items:center;gap:.5em;font-weight:500;line-height:1.2}}
.box{{flex:none;width:1em;height:1em;border:3px solid {t['ink']};border-radius:50%}}
ol.steps{{list-style:none;display:grid;row-gap:.55em}}
ol.steps li{{display:flex;align-items:center;gap:.6em;font-weight:500;line-height:1.25}}
.num{{flex:none;width:1.6em;height:1.6em;border-radius:50%;background:{t['ink']};color:#fff;font-family:Poppins;font-weight:800;
 display:flex;align-items:center;justify-content:center;font-size:.85em}}
table.tbl{{width:100%;border-collapse:collapse;font-size:1.05em}}
.tbl th{{background:{t['ink']};color:#fff;font-weight:700;padding:.45em .7em;text-align:left;font-size:.8em}}
.tbl th:first-child{{border-radius:14px 0 0 14px}} .tbl th:last-child{{border-radius:0 14px 14px 0;text-align:right}}
.tbl td{{padding:.38em .7em;border-bottom:3px solid {t['line']};font-weight:600}}
.tbl td:last-child{{text-align:right;color:{t['ink']};font-weight:800;font-family:Poppins}}
.fl,.fres{{display:flex;align-items:baseline;gap:.5em;padding:.32em 0;border-bottom:3px solid {t['line']}}}
.op{{width:1em;font-family:Poppins;font-weight:800;color:{t['pop']};font-size:1.2em}}
.fl .fa{{font-weight:700;color:{t['ink']}}} .fl .fb{{margin-left:auto;font-weight:600;color:#666;font-size:.85em}}
.fres{{background:{t['ink']};color:#fff;border-radius:18px;padding:.45em .7em;margin:.45em 0 .8em;border:none}}
.fres .fa{{font-weight:800}} .fres .fb{{margin-left:auto;font-family:Poppins;font-weight:800;color:{t['pill']};font-size:1.15em}}
.ex{{background:{t['tint']};border-radius:22px;padding:.7em .9em;margin-top:.6em}}
.ext{{font-family:Poppins;font-weight:800;color:{t['pop']};font-size:.75em;letter-spacing:2px;text-transform:uppercase;margin-bottom:.3em}}
.exr{{display:flex;justify-content:space-between;gap:1em;padding:.18em 0;font-weight:500}} .exr b{{color:{t['ink']};text-align:right}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:.8em}} .two table.tbl{{font-size:.85em}} .two td{{white-space:nowrap}}
.note{{margin-top:.8em;font-size:.68em;color:#666;font-style:italic;text-align:center}}
.foot{{position:absolute;left:0;right:0;bottom:46px;text-align:center;color:{t['ink']};font-size:24px;font-weight:800;letter-spacing:4px}}
</style></head><body>
<div class="blob" style="width:560px;height:560px;left:-240px;top:-250px"></div>
<div class="blob" style="width:520px;height:520px;right:-240px;bottom:-220px"></div>
{STAR.format(x=56, y=54, s=54, c=t['pop'])}{STAR.format(x=892, y=88, s=40, c=t['pill'])}
{STAR.format(x=900, y=1380, s=30, c='#fff')}{STAR.format(x=60, y=1390, s=26, c='#fff')}
<div class="top"><div class="pill">SAVE THIS CHEAT SHEET</div>
<div class="h l1" id="l1">{l1}</div><div class="h l2" id="l2">{l2}</div><div class="sub" id="sub">{sub}</div></div>
<div class="card" id="card">{body}</div>
<div class="foot">FRESHLYMADEFL</div>
<script>(function(){{
let s=130;const a=document.getElementById('l1'),b=document.getElementById('l2');
function set(v){{a.style.fontSize=v+'px';b.style.fontSize=v+'px';}} set(s);
while((a.scrollWidth>900||b.scrollWidth>900)&&s>60){{s-=2;set(s);}}
const card=document.getElementById('card');
const top=document.getElementById('sub').getBoundingClientRect().bottom+34;
const bottom={H}-110; card.style.top=top+'px';
let f=40; card.style.fontSize=f+'px';
while(card.getBoundingClientRect().height>bottom-top && f>18){{f-=1;card.style.fontSize=f+'px';}}
const h=card.getBoundingClientRect().height; card.style.top=(top+Math.max(0,(bottom-top-h)/2))+'px';
document.body.dataset.info=s+'/'+f;
}})();</script></body></html>"""


with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    for name, theme, l1, l2, sub, body in GUIDES:
        pg.set_content(page(THEMES[theme], l1, l2, sub, body))
        pg.wait_for_timeout(200)
        info = pg.evaluate("() => document.body.dataset.info")
        png = f"/tmp/{name}.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(f"{OUT}/{name}.jpg", quality=92)
        print(name, "headline/card font", info)
    br.close()
