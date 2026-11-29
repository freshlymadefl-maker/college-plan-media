"""Crops for the Nov 29 weekly run. Coordinates are in DISPLAY pixels of the Read preview; s = scale to originals.
Composite = column slices (xs) side by side, row bands (ys) stacked."""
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
comp("bake_03_undercharging.png", [(40, 1366)], [(172, 492)], 1.1, "bake_03_rows.png")
comp("bake_04_any_unit.png", [(46, 833), (1024, 1205)], [(192, 608)], 1.0, "bake_04_units.png")
comp("ord_02_dashboard.png", [(555, 841), (1179, 1963)], [(196, 652)], 1.24, "ord_02_nextdue.png")
comp("ord_03_orders.png", [(36, 321), (455, 900), (971, 1112)], [(149, 495)], 1.29, "ord_03_channels.png")
comp("fsa_05_claims_log.png", [(37, 235), (591, 975), (1345, 1517)], [(286, 510)], 1.24, "fsa_05_unsent.png")
comp("fsa_04_spend_plan.png", [(37, 330), (641, 940), (1473, 1701)], [(155, 470)], 1.24, "fsa_04_lastbuys.png")
comp("psp_01_cover.png", [(48, 1180)], [(600, 1300)], 1.0, "psp_01_results.png")
comp("psp_05_deposits_log.png", [(383, 845), (1167, 1800)], [(355, 636)], 1.0, "psp_05_deposits.png")
comp("pl_02_dashboard.png", [(36, 571)], [(685, 976)], 1.24, "pl_02_topexp.png")
comp("pl_05_transactions.png", [(40, 644), (1061, 1477)], [(168, 437)], 1.15, "pl_05_fees.png")
comp("candle_05_price_list.png", [(54, 1291)], [(130, 676)], 1.0, "candle_05_giftset.png")
comp("candle_04_costing.png", [(46, 847), (1029, 1205)], [(192, 276), (600, 1002)], 1.0, "candle_04_bulk.png")
comp("college_03_my_schools.png", [(36, 367), (470, 655), (1571, 1964)], [(148, 508)], 1.3, "college_03_status2.png")
comp("college_04_todo.png", [(46, 752), (1185, 1554)], [(192, 500), (840, 1122)], 1.0, "college_04_aid.png")
comp("college_03_my_schools.png", [(36, 367), (655, 900), (1650, 1964)], [(148, 692)], 1.3, "college_03_daysleft.png")
comp("college_05_guide.png", [(40, 280), (1191, 1958)], [(253, 792)], 1.13, "college_05_ed2.png")
