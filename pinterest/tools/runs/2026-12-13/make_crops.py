"""Crops for the Dec 6 weekly run. Coordinates = DISPLAY px of the Read preview; s = scale to originals."""
from PIL import Image
W = "pinterest/assets/win/"
def comp(src, xs, ys, s, out, pad=0):
    im = Image.open(W + src).convert("RGB")
    xs = [(int(a*s), int(b*s)) for a, b in xs]; ys = [(int(a*s), int(b*s)) for a, b in ys]
    tw = sum(b-a for a, b in xs); th = sum(b-a for a, b in ys)
    c = Image.new("RGB", (tw, th), "white"); y = 0
    for y0, y1 in ys:
        x = 0
        for x0, x1 in xs:
            c.paste(im.crop((x0, y0, x1, y1)), (x, y)); x += x1-x0
        y += y1-y0
    c.save(W + "crops/" + out); print(out, c.size, round(tw/th, 2))
comp("college_05_guide.png", [(40, 280), (1190, 1957)], [(255, 393), (640, 792)], 1.13, "college_05_rdroll.png")
comp("college_02_dashboard.png", [(36, 508)], [(196, 538)], 1.27, "college_02_feesdue.png")
comp("college_03_my_schools.png", [(36, 367), (655, 901), (1469, 1572), (1650, 1963)], [(150, 692)], 1.30, "college_03_feecol.png")
comp("college_04_todo.png", [(47, 750), (1295, 1552)], [(193, 246), (247, 557)], 1.0, "college_04_done.png")
comp("bake_03_undercharging.png", [(43, 461), (461, 757), (1632, 1957)], [(177, 490)], 1.1, "bake_03_party.png")
comp("bake_05_price_list.png", [(56, 701), (1001, 1288)], [(337, 673)], 1.0, "bake_05_slice.png")
comp("candle_04_costing.png", [(47, 318), (318, 493), (665, 847), (1029, 1203)], [(193, 275), (600, 1000)], 1.0, "candle_04_lower.png")
comp("candle_03_wholesale.png", [(43, 430), (612, 776), (1112, 1390)], [(177, 490)], 1.1, "candle_03_tin.png")
comp("ord_04_sales.png", [(45, 247), (247, 431), (719, 974)], [(137, 393), (1011, 1079)], 1.05, "ord_04_avg.png")
comp("ord_02_dashboard.png", [(841, 994), (994, 1179), (1179, 1576), (1576, 1961)], [(201, 650)], 1.24, "ord_02_unpaid.png")
comp("pl_05_transactions.png", [(40, 270), (270, 644), (1061, 1240)], [(168, 214), (437, 770)], 1.15, "pl_05_refund.png")
comp("pl_05_transactions.png", [(270, 644), (644, 1061), (1061, 1240)], [(168, 214), (826, 1104)], 1.15, "pl_05_equipment.png")
comp("fsa_04_spend_plan.png", [(38, 330), (540, 641), (641, 820), (1101, 1246)], [(155, 470)], 1.24, "fsa_04_actual.png")
comp("fsa_05_claims_log.png", [(235, 493), (854, 975), (975, 1164), (1345, 1517)], [(287, 509)], 1.24, "fsa_05_paidwith.png")
comp("psp_05_deposits_log.png", [(383, 845), (1167, 1429)], [(355, 633)], 1.0, "psp_05_withdrawal.png")
comp("psp_02_dashboard.png", [(47, 560), (825, 1153)], [(245, 301), (469, 525), (919, 1087)], 1.0, "psp_02_takehome.png")
