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
comp("ord_05_products.png", [(46, 1434)], [(193, 648)], 1.0, "ord_05_namesign.png")
comp("ord_03_orders.png", [(211, 455), (656, 900), (971, 1112), (1568, 1723)], [(150, 800)], 1.29, "ord_03_status.png")
comp("pl_04_monthly.png", [(36, 416), (1559, 1709), (1808, 1963)], [(150, 191), (385, 424), (618, 657), (928, 1044)], 1.29, "pl_04_novcol.png")
comp("pl_03_statement.png", [(46, 1042)], [(292, 776)], 1.0, "pl_03_gross.png")
comp("candle_02_price_it.png", [(38, 349), (801, 941), (1157, 1351), (1562, 1844)], [(155, 406)], 1.24, "candle_02_profitjar.png")
comp("candle_03_wholesale.png", [(42, 611), (776, 1390)], [(176, 490)], 1.1, "candle_03_half.png")
comp("bake_02_price_it.png", [(38, 340), (957, 1356)], [(155, 406)], 1.24, "bake_02_round.png")
comp("bake_02_price_it.png", [(38, 546), (820, 957), (1167, 1356)], [(155, 406)], 1.24, "bake_02_cupcakes.png")
comp("fsa_02_dashboard.png", [(46, 1153)], [(245, 301), (357, 469), (807, 919)], 1.0, "fsa_02_twodates.png")
comp("fsa_02_dashboard.png", [(46, 1153)], [(807, 975), (1030, 1162)], 1.0, "fsa_02_stand.png")
comp("psp_04_paydays.png", [(55, 1327)], [(163, 605)], 1.0, "psp_04_first6.png")
comp("psp_03_savings_goals.png", [(38, 484), (979, 1129), (1629, 1961)], [(155, 425)], 1.24, "psp_03_status.png")
comp("college_02_dashboard.png", [(802, 1330), (1612, 1963)], [(560, 877)], 1.27, "college_02_todos.png")
comp("college_03_my_schools.png", [(36, 367), (1170, 1308), (1571, 1650)], [(148, 630)], 1.3, "college_03_scores.png")
comp("college_04_todo.png", [(46, 620), (1295, 1553)], [(193, 246), (842, 1120)], 1.0, "college_04_break.png")
