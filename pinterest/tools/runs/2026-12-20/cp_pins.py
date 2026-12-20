"""College Plan branded pins (cheat sheets + college product pins). Copy, replace CHEATS/PRODUCTS with NEW content, run, LOOK at every PNG."""
import base64, os
from playwright.sync_api import sync_playwright
from PIL import Image

W, H = 1000, 1500
import pathlib
R = "/home/claude/college-plan-media/"
OUT = os.environ.get("OUT", R + "pinterest/collegeplan")
os.makedirs(OUT, exist_ok=True)


def uri(p, t="png"):
    return f"data:image/{t};base64," + base64.b64encode(open(p, "rb").read()).decode()


WM = uri(R + "templates/wordmark_navy.png")


def dd(n):
    return "data:image/svg+xml;base64," + base64.b64encode(open(R + "templates/doodles/" + n + ".svg", "rb").read()).decode()


def checklist(items, cols=1):
    return f'<ul class="ck c{cols}">' + "".join(f'<li><span class="bx"></span><span>{i}</span></li>' for i in items) + "</ul>"


def rows(pairs):
    return '<div class="rows">' + "".join(f'<div class="rw"><b>{a}</b><span>{b}</span></div>' for a, b in pairs) + "</div>"


def note(t):
    return f'<div class="note">{t}</div>'


def table(rows, head):
    h = f'<div class="rw" style="display:flex;justify-content:space-between;background:#0B2A4A;color:#fff;border-radius:14px;padding:.4em .7em;font-family:Poppins;font-weight:600;font-size:.8em"><span style="color:#fff">{head[0]}</span><span style="color:#fff">{head[1]}</span><span style="color:#fff">{head[2]}</span></div>'
    r = "".join(f'<div class="rw" style="display:grid;grid-template-columns:1fr 1.3fr 1.3fr;padding:.42em .7em;border-bottom:3px solid #EAF3FB"><b style="display:inline">{a}</b><span style="font-size:1em;color:#0B2A4A;font-weight:600">{b}</span><span style="font-size:1em;text-align:right">{c}</span></div>' for a, b, c in rows)
    return '<div class="rows">' + h.replace('display:flex;justify-content:space-between','display:grid;grid-template-columns:1fr 1.3fr 1.3fr').replace('<span style="color:#fff">'+head[2], '<span style="color:#fff;text-align:right">'+head[2]) + r + '</div>'


CHEATS = [
    ("cp_activities_list", "Activities List", "Cheat Sheet", "The Common App section, made simple",
     rows([("Up to 10 activities", "You don't need all 10. Strong beats long."),
           ("Position: 50 characters", "Your role, short: \"Captain\", \"Shift lead\"."),
           ("Organization: 100 characters", "The club, team, job or group's name."),
           ("Details: 150 characters", "Start with action verbs. Numbers help."),
           ("Hours + weeks", "Hours per week and weeks per year for each one."),
           ("Jobs + family duties count", "Paid work and caring for siblings are activities too.")])
     + note("Source: Common App activities guide, checked Dec 20, 2026.")),
    ("cp_essay_brainstorm", "Essay Brainstorm", "Prompts", "10 questions to find your story",
     checklist(["A small moment you still think about", "Something you taught yourself",
                "A time you changed your mind", "What you do when no one is asking you to",
                "A job, chore or role your family counts on", "A problem you'd love to fix",
                "Something people get wrong about you", "Where you feel most like yourself",
                "A family tradition and what it means to you", "A mistake that taught you something"])
     + note("Pick the story only YOU could write. Prompts and word limits vary: check each college.")),
    ("cp_dorm_packing", "Dorm Packing", "Basics", "The first-year list, minus the extras",
     checklist(["Twin XL sheets (check bed size)", "Mattress topper", "Pillow + blanket", "Towels + shower caddy",
                "Shower shoes", "Laundry bag + detergent", "Power strip (approved type)", "Desk lamp",
                "Hangers", "First aid kit", "Water bottle", "Copies of key documents"], cols=2)
     + note("Banned items vary by college (candles, some appliances). Check the housing list before you buy.")),
    ("cp_money_skills", "Money Skills to Teach", "Before College", "8 things to practice at home first",
     checklist(["Make and follow a simple monthly budget", "Use a debit card and check the balance",
                "Know what a credit score is and why it matters",
                "Credit card under 21? They need their own income or a co-signer",
                "Spot a scam text or a too-good-to-be-true job", "Read a bill and pay it on time",
                "Know the difference: grant vs. loan", "Save first, even a little"])
     + note("Credit card rule: CFPB Regulation Z, 12 CFR 1026.51.")),
    ("cp_housing", "Freshman Housing", "Checklist", "What to look up before move-in",
     rows([("Find the housing timeline", "Applications, deposits and deadlines live on the housing site."),
           ("Know the deposit rules", "Some colleges tie housing to the enrollment deposit."),
           ("Compare room types", "Traditional, suite or apartment-style, and the price gap."),
           ("Meal plan", "Ask if first-year students must buy one."),
           ("Roommate questionnaire", "Answer honestly: sleep, study, guests, tidiness."),
           ("Need accommodations?", "Ask the housing and disability offices early.")])
     + note("Every college is different. Check with each housing office.")),
    ("cp_ap_exams", "AP Exams", "Need-to-Know", "Scores, fees and credit in one place",
     rows([("Scored 1 to 5", "Credit and placement rules vary by college."),
           ("Exams are in May", "Schools order exams in the fall, so ask early."),
           ("Fee: $99 per exam", "In the U.S. for 2026-27."),
           ("Fee reduction: $37 per exam", "For eligible students. Ask your AP coordinator."),
           ("Late order fee: $40", "For exams ordered after the fall deadline."),
           ("Check credit policies", "Search \"AP credit\" + the college's name.")])
     + note("Source: College Board AP Central, checked Dec 20, 2026.")),
    ("cp_junior_spring", "Junior Spring", "To-Do List", "Small steps now, a calmer senior fall",
     checklist(["Pick a spring SAT or ACT date (and a backup)", "Choose senior-year classes with the counselor",
                "Start a list of 10-15 colleges to research", "Visit 1-2 campuses (a local one counts)",
                "Think about which teachers know you best", "Start a brag sheet: activities, awards, jobs",
                "Plan the summer: job, program or volunteering", "Try a net price calculator for 2-3 colleges"])
     + note("Florida families: check the Bright Futures score and service hour rules.")),
    ("cp_summer_plans", "Summer Plans", "for High Schoolers", "Ideas that count, and when to start",
     rows([("Summer job", "Shows responsibility and counts as an activity."),
           ("Volunteering", "Pick one cause and stick with it."),
           ("Pre-college programs", "Many take applications in winter or spring. Compare costs."),
           ("Summer classes", "Dual enrollment or online courses, if offered."),
           ("A project of their own", "A small business, a blog, a build. Started by them."),
           ("Rest counts too", "Some downtime before the next school year is OK.")])
     + note("Program deadlines vary. Check each program's site.")),
    ("cp_majors", "Undecided Major?", "Start Here", "How to explore without the panic",
     checklist(["List 3 classes you actually like", "Ask the counselor about a career interest survey",
                "Look up what grads in a major do (college career pages)", "Talk to someone in a job that sounds cool",
                "Check if colleges let you apply undeclared", "Compare first-year courses for 2-3 majors",
                "Ask which majors need a separate application"])
     + note("Policies for undeclared students vary. Check with each college.")),
]

W_ = R + "pinterest/assets/win/crops/"
PRODUCTS = [
    ("cp_tracker_33", "Essays Not Started?", "See It by School", "Essays, recs and more for every college",
     W_ + "college_03_essays.png", "Essays<br>not started", "3"),
    ("cp_tracker_34", "How Much Is Left", "on Each App?", "Every college with what's still to finish",
     W_ + "college_02_leftper.png", "Summit Institute<br>left to finish", "5"),
    ("cp_tracker_35", "How Many Early Apps", "Can You Send?", "A guide tab explains each plan's rules",
     W_ + "college_05_howmany.png", "Early Decision<br>schools", "1 at a time"),
]

BASE = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1000px;height:1500px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#2A3D54;
 background:linear-gradient(160deg,#F4F9FE 0%,#EAF3FB 45%,#D4E6F7 100%)}
.top{position:absolute;left:0;right:0;top:64px;text-align:center;padding:0 50px}
.pill{display:inline-block;background:#0B2A4A;color:#fff;font-family:Poppins;font-weight:600;font-size:24px;letter-spacing:.14em;padding:10px 26px;border-radius:999px}
.h{font-family:Poppins;font-weight:700;color:#0B2A4A;line-height:1.02;letter-spacing:-.025em;white-space:nowrap;margin-top:22px}
.ser{font-family:Lora,serif;font-style:italic;font-weight:500;color:#5B8DC9;line-height:1.05;white-space:nowrap}
.sub{font-size:34px;color:#3A4F66;margin-top:14px;font-weight:500}
.card{position:absolute;left:50px;right:50px;background:#fff;border-radius:30px;padding:1.2em 1.4em;box-shadow:0 14px 40px rgba(11,42,74,.10);font-size:34px}
ul.ck{list-style:none;display:grid;row-gap:.5em} ul.c2{grid-template-columns:1fr 1fr;column-gap:1em}
ul.ck li{display:flex;gap:.55em;align-items:flex-start;line-height:1.25}
.bx{flex:none;width:.95em;height:.95em;border:3px solid #0B2A4A;border-radius:6px;margin-top:.12em}
.rows .rw{padding:.45em 0;border-bottom:3px solid #EAF3FB;line-height:1.3}
.rows .rw:last-child{border-bottom:none}
.rows b{display:block;font-family:Poppins;font-weight:700;color:#0B2A4A}
.rows span{color:#3A4F66;font-size:.88em}
.note{margin-top:.6em;font-size:.66em;color:#6A7D92;font-style:italic;text-align:center}
.foot{position:absolute;left:0;right:0;bottom:48px;display:flex;justify-content:center}
.foot img{height:44px}
.dd{position:absolute}
.shot{position:absolute;left:50%;top:0;transform:translateX(-50%) rotate(-1.5deg);border-radius:18px;overflow:hidden;box-shadow:0 26px 60px rgba(11,42,74,.22);background:#fff}
.shot img{display:block;width:100%}
.sticker{position:absolute;right:46px;top:0;background:#fff;border-radius:26px;padding:18px 28px;display:flex;align-items:center;gap:20px;transform:rotate(2.5deg);box-shadow:0 14px 34px rgba(11,42,74,.18)}
.sticker .lab{font-size:24px;font-weight:600;color:#5E7186;line-height:1.2;text-align:left}
.sticker .num{font-family:Poppins;font-weight:700;font-size:60px;color:#0B2A4A;white-space:nowrap}
.cta{background:#B5A21F;color:#fff;font-family:Poppins;font-weight:600;font-size:30px;padding:16px 34px;border-radius:999px}
"""
DECOR = (f'<svg style="position:absolute;left:880px;top:14px" width="84" height="84" viewBox="0 0 150 150"><path d="M20 140 C20 70 70 22 140 18" stroke="#B5A21F" stroke-width="12" fill="none" stroke-linecap="round"/></svg>'
         f'<img class="dd" src="{dd("star-gold")}" style="left:930px;top:92px;width:44px">'
         f'<img class="dd" src="{dd("star-blue")}" style="left:56px;top:60px;width:44px">')
FIT = """<script>(function(){let s=120;const a=document.getElementById('l1'),b=document.getElementById('l2');
function set(v){a.style.fontSize=v+'px';b.style.fontSize=(v*1.12)+'px';}set(s);
while((a.scrollWidth>900||b.scrollWidth>900)&&s>56){s-=2;set(s);}document.body.dataset.size=s;})();</script>"""


def cheat_html(l1, l2, sub, body):
    return f"""<html><head><style>{BASE}</style></head><body>{DECOR}
<div class="top"><div class="pill">SAVE THIS CHEAT SHEET</div><div class="h" id="l1">{l1}</div><div class="ser" id="l2">{l2}</div><div class="sub" id="sub">{sub}</div></div>
<div class="card" id="card">{body}</div>
<div class="foot"><img src="{WM}"></div>{FIT}
<script>(function(){{const c=document.getElementById('card');const top=document.getElementById('sub').getBoundingClientRect().bottom+34;
const bottom=1500-120;c.style.top=top+'px';let f=40;c.style.fontSize=f+'px';
while(c.getBoundingClientRect().height>bottom-top&&f>18){{f-=1;c.style.fontSize=f+'px';}}
const h=c.getBoundingClientRect().height;c.style.top=(top+Math.max(0,(bottom-top-h)/2))+'px';document.body.dataset.card=f;}})();</script>
</body></html>"""


def product_html(l1, l2, sub, shot, lab, num):
    return f"""<html><head><style>{BASE}</style></head><body>{DECOR}
<div class="top"><div class="pill">EXCEL + GOOGLE SHEETS</div><div class="h" id="l1">{l1}</div><div class="ser" id="l2">{l2}</div><div class="sub" id="sub">{sub}</div></div>
<div class="shot" id="shot"><img src="{uri(shot)}"></div>
<div class="sticker" id="stk"><div class="lab">{lab}</div><div class="num">{num}</div></div>
<div class="foot" style="justify-content:space-between;left:60px;right:60px;align-items:center"><div class="cta">Instant download</div><img src="{WM}"></div>{FIT}
</body></html>"""


LAYOUT = """() => {
  const img=document.querySelector('.shot img'),shot=document.getElementById('shot'),stk=document.getElementById('stk');
  const subB=document.getElementById('sub').getBoundingClientRect().bottom;
  const footT=document.querySelector('.foot').getBoundingClientRect().top;
  const stkH=stk.getBoundingClientRect().height;
  const avail=footT-subB-60-stkH*0.55; const ratio=img.naturalWidth/img.naturalHeight; let w,h;
  if(ratio>1.05){w=Math.min(920,560*ratio);h=w/ratio;const block=h+30+stkH;const top=subB+40+Math.max(0,(footT-subB-70-block)/2);img.style.width=w+'px';shot.style.top=top+'px';stk.style.top=(top+h+30)+'px';return;}
  else{w=Math.min(900,avail*ratio);h=w/ratio;}
  img.style.width=w+'px'; const top=subB+34+Math.max(0,(avail-h)/2); shot.style.top=top+'px';
  stk.style.top=(top+h-stkH*0.45)+'px'; }"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": W, "height": H})
    for name, l1, l2, sub, body in ([] if os.environ.get("ONLYP") else CHEATS):
        pg.set_content(cheat_html(l1, l2, sub, body)); pg.wait_for_timeout(300)
        print(name, pg.evaluate("() => document.body.dataset.size + '/' + document.body.dataset.card"))
        pg.screenshot(path=f"/tmp/{name}.png")
        Image.open(f"/tmp/{name}.png").convert("RGB").save(f"{OUT}/{name}.jpg", quality=92)
    for name, l1, l2, sub, shot, lab, num in PRODUCTS:
        pg.set_content(product_html(l1, l2, sub, shot, lab, num))
        pg.wait_for_function("() => document.querySelector('.shot img').complete && document.querySelector('.shot img').naturalWidth > 0")
        pg.evaluate(LAYOUT); pg.wait_for_timeout(200)
        print(name, pg.evaluate("() => document.body.dataset.size"))
        pg.screenshot(path=f"/tmp/{name}.png")
        Image.open(f"/tmp/{name}.png").convert("RGB").save(f"{OUT}/{name}.jpg", quality=92)
    b.close()
