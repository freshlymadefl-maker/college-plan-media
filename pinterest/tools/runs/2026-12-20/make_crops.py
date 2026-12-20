"""Crops for the Dec 20 weekly run. Coordinates = DISPLAY px of the Read preview; s = scale to originals."""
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

comp("college_03_my_schools.png", [(36, 367), (900, 1170)], [(150, 692)], 1.30, "college_03_essays.png")
comp("college_02_dashboard.png", [(749, 1186), (1551, 1963)], [(196, 531)], 1.27, "college_02_leftper.png")
comp("college_05_guide.png", [(40, 280), (837, 1191)], [(255, 485), (548, 640)], 1.13, "college_05_howmany.png")
comp("bake_04_any_unit.png", [(47, 283), (641, 831), (1025, 1203)], [(193, 275), (527, 767)], 1.0, "bake_04_eggs.png")
comp("bake_04_any_unit.png", [(47, 283), (831, 1203)], [(193, 527)], 1.0, "bake_04_grams.png")
comp("candle_04_costing.png", [(47, 319), (665, 847), (1029, 1203)], [(193, 275), (435, 601)], 1.0, "candle_04_fragrance.png")
comp("candle_04_costing.png", [(47, 319), (665, 847), (1029, 1203)], [(193, 275), (681, 921)], 1.0, "candle_04_jars.png")
comp("ord_03_orders.png", [(36, 211), (321, 455), (1391, 1963)], [(150, 190), (495, 800)], 1.29, "ord_03_duedates.png")
comp("ord_05_products.png", [(47, 995)], [(193, 647)], 1.0, "ord_05_category.png")
comp("pl_02_dashboard.png", [(37, 569)], [(200, 510)], 1.24, "pl_02_margin.png")
comp("pl_02_dashboard.png", [(602, 810), (1591, 1962)], [(200, 244), (347, 555)], 1.24, "pl_02_redmonth.png")
comp("fsa_02_dashboard.png", [(46, 1155)], [(638, 806), (995, 1165)], 1.0, "fsa_02_sentence.png")
comp("fsa_04_spend_plan.png", [(38, 820)], [(155, 470)], 1.24, "fsa_04_family.png")
comp("psp_03_savings_goals.png", [(38, 484), (831, 1129)], [(155, 424)], 1.24, "psp_03_emergency.png")
comp("psp_03_savings_goals.png", [(38, 307), (657, 979), (1506, 1629)], [(155, 424)], 1.24, "psp_03_already.png")
