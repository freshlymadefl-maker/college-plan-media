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
    ("g47_fsa_receipt", "blush", "What an FSA", "Receipt Needs", "So your claim doesn't bounce back",
     secs1([("Every claim (IRS basics)", ["What it was: the service or product", "The date of the service or sale", "The amount you paid"]),
            ("Most plans also want", ["Who it was for (patient name)", "Who provided it (store or provider)"]),
            ("Good to know", ["Itemized receipts beat card slips", "An insurance EOB can show your share of a visit", "Snap a photo the day you get it"])])
     + note("Your plan sets the final rules. Check with your FSA administrator.")),
    ("g48_gift_budget", "sage", "Christmas Budget", "Per-Person Math", "Set one total, then split it fairly",
     formula([("", "Total gift budget", "$600"), ("&divide;", "People on your list", "12")], ("Per person", "$50"))
     + example("Save it for next Christmas", [("Goal", "$600"), ("Paychecks a year (every 2 weeks)", "26"), ("Set aside per paycheck", "$23.08")])
     + note("Example numbers. Plug in your own.")),
    ("g49_1099k", "sky", "Form 1099-K", "Basics for Sellers", "What the payment-app tax form means",
     steps(["Platforms send a 1099-K when you pass $20,000 AND 200 transactions in a year",
            "No 1099-K? Your sales income still counts on your taxes",
            "It shows gross payments, before fees, refunds and shipping",
            "Personal money (splitting dinner, gifts) isn't sales income",
            "Track fees, refunds and costs so you report profit, not just sales"])
     + note("Rules can change. Check irs.gov or a tax pro for your year.")),
    ("g50_delivery_fee", "peach", "Cake Delivery Fee", "Formula", "Stop driving across town for free",
     formula([("", "Round-trip miles", "24 mi"), ("&times;", "IRS 2026 business mileage rate", "$0.725"),
              ("+", "Your time: 40 min at $20/hr", "$13.33")], ("Delivery fee", "$30.73"))
     + example("Why it adds up", [("Miles &times; rate", "$17.40"), ("Your time", "$13.33"), ("Charge at least", "$30.73")])
     + note("IRS 2026 standard business rate: 72.5&cent; a mile. Example numbers; use yours.")),
    ("g51_order_numbers", "lavender", "How to Number", "Custom Orders", "A simple system customers can quote back",
     steps(["Start at 1001, not 1, so numbers sort neatly",
            "Give an order its number the moment you say yes",
            "Put the number on every message, invoice and label",
            "Never reuse a number, even for a canceled order",
            "Mark canceled orders \"Canceled\" instead of deleting",
            "Search the number to find any order fast"])),
    ("g52_wax_per_oz", "honey", "Candle Wax Cost", "Per Ounce", "The math behind every jar",
     formula([("", "Wax price", "$32.99 for 10 lb"), ("&divide;", "Ounces in 10 lb (16 oz per lb)", "160 oz")], ("Wax cost per oz", "$0.206"))
     + example("One 8 oz jar, wax only", [("Wax you pour (weigh it)", "7 oz"), ("7 oz &times; $0.206", "$1.44")])
     + note("Weigh the wax you pour: jar size isn't wax weight. Example numbers.")),
    ("g53_etsy_fees", "honey", "Etsy Seller Fees", "Cheat Sheet", "What comes out of a sale (US shops)",
     table([("Listing fee", "$0.20 each"), ("Transaction fee", "6.5%"), ("Payment processing", "3% + $0.25")], ("Fee", "Amount"))
     + example("$17 candle + $5 shipping = $22", [("Listing", "$0.20"), ("Transaction: 6.5% of $22", "$1.43"),
                                                   ("Processing: 3% of $22 + $0.25", "$0.91"), ("Total fees", "$2.54")])
     + note("Before sales tax. Ads and other fees can apply. Check etsy.com/legal/fees.")),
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
