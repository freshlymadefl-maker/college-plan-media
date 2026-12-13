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
    ("g61_new_year_reset", "sage", "New Year Money", "Reset Checklist", "One hour and one cup of coffee",
     checklist(["List once-a-year bills", "Total each savings goal", "Count your 2027 paydays", "Divide goals by paydays",
                "Set auto-transfers on payday", "Log leftover gift money", "Cancel unused subscriptions", "Pick one goal to finish first"], 2)
     + example("Example: vacation fund", [("Goal", "$1,200"), ("Paydays (every 2 weeks)", "26"), ("Save per paycheck", "$46.15")])
     + note("Example numbers. Use your own goals and paydays.")),
    ("g62_cake_deposit", "peach", "Cake Deposit", "Formula", "Book the date, protect your time",
     formula([("", "Cake price (8-inch)", "$109.00"), ("&times;", "Deposit to hold the date", "50%")], ("Deposit to book", "$54.50"))
     + example("Put it in your policy", [("Balance due", "$54.50 before pickup"), ("Deposit refundable?", "Your call, said up front"), ("Date changes", "Your rule, in writing")])
     + note("Example numbers. Set your own deposit and policy.")),
    ("g63_booth_breakeven", "honey", "Craft Market", "Break-Even Math", "How many candles pay for the booth?",
     formula([("", "Booth fee", "$60.00"), ("&divide;", "Profit per candle sold", "$5.13")], ("Candles to break even", "12"))
     + example("Before you book", [("Expected shoppers", "Ask the organizer"), ("Other costs", "Tent, table, gas, display"), ("Card reader fees", "Check your rate")])
     + note("Example numbers. Round up: you can't sell part of a candle.")),
    ("g64_lead_time", "lavender", "Custom Order", "Due Date Math", "Promise a date you can actually hit",
     formula([("", "Order + deposit in", "Jan 4"), ("+", "Orders ahead of it", "5 days"), ("+", "Time to make it", "2 days"), ("+", "Buffer for real life", "2 days")], ("Ready by", "Jan 13"))
     + example("Shipping it?", [("Add carrier time", "Check your carrier's estimate"), ("Say it", "Before you take the deposit")])
     + note("Example numbers. Use your own queue and make time.")),
    ("g65_year_numbers", "sky", "Your 2026", "Business Numbers", "Write these 8 down before January",
     checklist(["Total sales (before fees)", "Total refunds", "Platform + payment fees", "Supplies and packaging",
                "Shipping you paid", "Net profit (sales minus every cost)", "Best month + best product", "Business miles (if you track them)"], 1)
     + note("Ask a tax pro which numbers you need for your return.")),
    ("g66_fsa_monthly", "blush", "Spread 2027 FSA", "Across the Year", "So December isn't a scramble",
     formula([("", "Your 2027 FSA election", "$1,300"), ("&divide;", "Months in the year", "12")], ("Plan to use per month", "$108.33"))
     + example("Book these early", [("Eye exam + glasses", "January or February"), ("Dental cleanings", "Schedule both now"), ("2027 health FSA max", "$3,500")])
     + note("Example numbers. Check your plan's rules and deadlines.")),
    ("g67_price_raise", "peach", "Raising Prices", "in January?", "Do it once, say it kindly",
     checklist(["Re-check ingredient + packaging costs", "Re-run your price per item", "Round to clean, easy numbers",
                "Pick a start date (honor quotes already sent)", "Update your price list everywhere", "Tell your regulars before it starts",
                "Skip the long apology: one friendly line is enough"], 1)),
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
