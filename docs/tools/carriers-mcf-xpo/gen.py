# 三張示意圖：第 06 章「CPO 的五種承載做法」「可插拔模組大小」、第 03 章「一根光纖走更多資料」
# python gen.py          輸出 carrier5.svg、xpo.svg、mcf.svg 與 preview.html
# python gen.py --apply  塞進 CPO.html 的 carrier5 / xpo / mcf 標記之間，並複製成 index.html
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FONT = "font-family=\"'Noto Sans TC','Microsoft JhengHei',sans-serif\""
SERIF = "font-family=\"Georgia,'PMingLiU',serif\""
INK, SLATE, TEAL, RED, AMBER, PURPLE = '#1c1f26', '#46536a', '#0e6e8c', '#b3362c', '#a96812', '#7a5cb8'
GREY, MUT, LINE = '#8b94a3', '#5d6675', '#d3ccbc'
LIGHT = '#d0453a'
# 承載材料：底色、邊線
RDL, ORG, SI, GLASS = ('#f1e6cf', '#a9956a'), ('#e2ebd3', '#86a064'), ('#dde1e9', '#7e8a9c'), ('#dcf0f5', '#3f93ad')
PKG, PCB = ('#efece3', '#9d9483'), ('#e4e9dd', '#9aa58a')


def t(x, y, s, size=11, fill=INK, anchor='', bold=False, extra=''):
    a = f' text-anchor="{anchor}"' if anchor else ''
    b = ' font-weight="bold"' if bold else ''
    return f'<text x="{x}" y="{y}"{a} font-size="{size}"{b} fill="{fill}"{extra}>{s}</text>'


def r(x1, y1, x2, y2, fill, stroke='', sw=1.1, rx=0, extra=''):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    k = f' rx="{rx}"' if rx else ''
    return f'<rect x="{x1}" y="{y1}" width="{round(x2 - x1, 1)}" height="{round(y2 - y1, 1)}"{k} fill="{fill}"{s}{extra}/>'


def ln(x1, y1, x2, y2, stroke, sw=1.4, extra=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{extra}/>'


def dot(path, dur, rad=3):
    return (f'<circle r="{rad}" fill="{LIGHT}" stroke="#ffffff" stroke-width="0.8">'
            f'<animateMotion dur="{dur}s" repeatCount="indefinite" path="{path}"/></circle>')


def chip(x1, y1, x2, y2, fill, name, size=12):
    return r(x1, y1, x2, y2, fill, rx=2) + t((x1 + x2) / 2, (y1 + y2) / 2 + size * .36, name, size, '#ffffff', 'middle', True)


def bumps(x1, x2, y, h=5, step=9, color=GREY):
    o, x = [], x1 + 4
    while x + 4 <= x2:
        o.append(r(x, y, x + 4, y + h, color))
        x += step
    return ''.join(o)


def balls(x1, x2, cy, step=21, rad=4.2):
    o, x = [], x1 + 8
    while x <= x2 - 4:
        o.append(f'<circle cx="{x}" cy="{cy}" r="{rad}" fill="{GREY}"/>')
        x += step
    return ''.join(o)


def seam(x1, x2, y):      # 銅對銅混合鍵合
    return ln(x1, y, x2, y, '#d98a2b', 4, ' stroke-dasharray="3 2"')


WG = ('#f2c878', '#a96812')      # 聚合物波導：底色、邊線與鏡面
TSV, JOINT = '#f3d6a2', '#0b5a73'      # PIC 裡的直通導線、波導接 PIC 的耦合介面


def mirror(x1, y1, x2, y2):
    return ln(x1, y1, x2, y2, WG[1], 2.6, ' stroke-linecap="round"')


def fau(px, py, x1, y1, x2, y2, name, fy):      # 立在承載上或晶片旁的方塊：光從左邊水平進來
    return (r(px + x1, py + y1, px + x2, py + y2, '#ffffff', TEAL, 1.4) + t(px + (x1 + x2) / 2, py + y1 - 10, name, 10.5, TEAL, 'middle')
            + ln(px + x2, py + fy, px + 301, py + fy, TEAL, 2.6))


def fau45(px, py, xm, ym, base, x2, leg=None):      # 蓋在承載上面的 FAU：光從光纖水平進來，打到左上的 45° 斜面轉成往下；leg＝(左緣 x, 底 y) 是站到電路板上的光纖座
    x0 = xm - 16
    foot = ((x2, leg[1]), (leg[0], leg[1]), (leg[0], base)) if leg else ((x2, base),)
    pts = ((x0, base), (x0, ym + 16), (xm + 10, ym - 10), (x2, ym - 10)) + foot
    return ('<path d="M' + ' L'.join(f'{px + a},{py + b}' for a, b in pts) + f' Z" fill="#ffffff" stroke="{TEAL}" stroke-width="1.4"/>'
            + mirror(px + x0, py + ym + 16, px + xm + 10, py + ym - 10)
            + t(px + xm + 18, py + base - 9, 'FAU', 10.5, TEAL, 'middle', True)
            + t(px + x0 - 3, py + ym + 10, '45° 鏡', 10, WG[1], 'end')
            + ln(px + x2, py + ym, px + 301, py + ym, TEAL, 2.6))


def trough(px, py, x1, x2, y1, depth=16):      # 梯形的聚合物波導槽，兩端斜面就是 45° 鏡
    pts = ((x1, y1), (x2, y1), (x2 - depth, y1 + depth), (x1 + depth, y1 + depth))
    return ('<path d="M' + ' L'.join(f'{px + a},{py + b}' for a, b in pts) + f' Z" fill="{WG[0]}"/>'
            + mirror(px + x1, py + y1, px + x1 + depth, py + y1 + depth) + mirror(px + x2, py + y1, px + x2 - depth, py + y1 + depth))


def arrow(x, y, d):      # 光的方向：d＝down／up／left
    p = {'down': ((-4, -4), (0, 4), (4, -4)), 'up': ((-4, 4), (0, -4), (4, 4)), 'left': ((4, -4), (-4, 0), (4, 4))}[d]
    return '<path d="M' + ' L'.join(f'{x + a},{y + b}' for a, b in p) + f' Z" fill="{LIGHT}"/>'


def light(path, dur):
    return f'<path d="{path}" fill="none" stroke="{LIGHT}" stroke-width="1.8"/>' + dot(path, dur)


# ------------------------------------------------------------------ 五種承載（對照 Lau 講義 PDF 第 51、52、21 與 40、49、48 頁；講座那份是簡化圖，FAU 位置以 Lau 為準；光畫的是進來的方向：FAU 往下射進孔 → 波導 → PIC）
PW, PH = 306, 262


def frame(px, py, no, title, what, path, watch):
    o = [r(px, py, px + PW, py + PH, '#fcfbf8', LINE, 1)]
    o.append(f'<circle cx="{px + 22}" cy="{py + 24}" r="11" fill="{INK}"/>')
    o.append(t(px + 22, py + 28.5, no, 12, '#ffffff', 'middle', True))
    o.append(t(px + 40, py + 29, title, 14, INK, '', True) + t(px + 14, py + 54, what, 11.5, MUT))
    o.append(t(px + 14, py + 232, '光路：' + path, 11.5, TEAL))
    o.append(t(px + 14, py + 250, '要留意：' + watch, 11.5, '#8f2a22'))
    return ''.join(o)


def board(px, py):
    return (balls(px + 24, px + 288, py + 191) + r(px + 14, py + 196, px + 292, py + 209, *PCB)
            + t(px + 288, py + 206, '電路板', 10, MUT, 'end'))


def package(px, py, bump=True):
    return (r(px + 24, py + 171, px + 288, py + 187, *PKG) + t(px + 283, py + 183, '封裝基板', 10.5, MUT, 'end')
            + (bumps(px + 26, px + 286, py + 166, 5, 12) if bump else ''))


def stack(px, py, top):      # EIC 疊在 PIC 上；PIC 底在 top+56，凸塊再下去 6
    return (bumps(px + 112, px + 162, py + top + 56, 6) + bumps(px + 172, px + 190, py + top + 56, 6)
            + chip(px + 112, py + top + 28, px + 190, py + top + 56, TEAL, 'PIC') + seam(px + 118, px + 184, py + top + 27)
            + r(px + 113, py + top + 28, px + 117, py + top + 56, TSV) + r(px + 185, py + top + 28, px + 189, py + top + 56, TSV)
            + chip(px + 118, py + top, px + 184, py + top + 26, SLATE, 'EIC')
            + bumps(px + 28, px + 100, py + top + 56, 6) + chip(px + 28, py + top + 22, px + 100, py + top + 56, INK, 'ASIC'))


def hole(px, py, x, y1, y2):
    return r(px + x - 4, py + y1, px + x + 4, py + y2, '#fffdf8')


def p1(px, py):
    o = [frame(px, py, '1', '扇出 RDL', '光引擎與 ASIC 放在薄薄一層扇出佈線層上', 'FAU 往下射進孔 → 電路板裡的波導 → PIC', '線寬線距下限、翹曲')]
    o.append(r(px + 14, py + 166, px + 292, py + 211, *PCB) + t(px + 22, py + 206, '電路板', 10, MUT))
    o.append(trough(px, py, 158, 258, 166) + t(px + 208, py + 195, '聚合物波導（橋）', 10, '#7a4a08', 'middle'))
    o.append(t(px + 155, py + 181, '45° 鏡', 10, WG[1], 'end') + t(px + 261, py + 181, '45° 鏡', 10, WG[1]))
    for x in (38, 66, 94, 122, 260):
        o.append(f'<circle cx="{px + x}" cy="{py + 161}" r="5" fill="{GREY}"/>')
    o.append(r(px + 24, py + 142, px + 268, py + 156, *RDL) + t(px + 30, py + 152.5, '扇出 RDL', 10, '#6f5d33'))
    o.append(hole(px, py, 168, 141, 157) + hole(px, py, 248, 141, 157) + t(px + 176, py + 152.5, '孔', 10, '#6f5d33') + t(px + 256, py + 152.5, '孔', 10, '#6f5d33'))
    o.append(stack(px, py, 80) + fau45(px, py, 248, 104, 142, 290, (273, 166)))
    o.append(light(f'M{px + 301},{py + 104} L{px + 248},{py + 104} L{px + 248},{py + 176} L{px + 168},{py + 176} L{px + 168},{py + 124}', 3.2))
    o.append(arrow(px + 248, py + 126, 'down') + arrow(px + 208, py + 176, 'left') + arrow(px + 168, py + 149, 'up'))
    return ''.join(o)


def p2(px, py):
    o = [frame(px, py, '2', '有機中介層', '改用有機中介層、下面多一層封裝基板，波導埋在裡面', 'FAU 往下射進孔 → 中介層裡的波導 → PIC', '熱膨脹（8–18 ppm/°C）'), board(px, py), package(px, py)]
    o.append(r(px + 24, py + 128, px + 288, py + 166, *ORG) + t(px + 30, py + 151, '有機中介層', 10.5, '#4d6532'))
    o.append(trough(px, py, 160, 256, 139, 14) + t(px + 208, py + 163.5, '聚合物波導（橋）', 10, '#7a4a08', 'middle'))
    o.append(t(px + 157, py + 151, '45° 鏡', 10, WG[1], 'end') + t(px + 259, py + 151, '45° 鏡', 9.5, WG[1]))
    o.append(hole(px, py, 168, 127, 140) + hole(px, py, 248, 127, 140) + t(px + 175, py + 137.5, '孔', 10, '#4d6532') + t(px + 255, py + 137.5, '孔', 10, '#4d6532'))
    o.append(stack(px, py, 66) + fau45(px, py, 248, 90, 128, 284))
    o.append(light(f'M{px + 301},{py + 90} L{px + 248},{py + 90} L{px + 248},{py + 147} L{px + 168},{py + 147} L{px + 168},{py + 110}', 3.2))
    o.append(arrow(px + 248, py + 112, 'down') + arrow(px + 208, py + 147, 'left') + arrow(px + 168, py + 133, 'up'))
    return ''.join(o)


def p3(px, py):
    o = [frame(px, py, '3', '矽中介層＋矽橋', 'PIC、EIC、ASIC 並排，用小塊矽橋接起來', 'FAU 直接對 PIC 側邊，中間沒有波導橋', '光罩面積上限、TSV 成本、側邊對位'), board(px, py), package(px, py)]
    o.append(r(px + 24, py + 134, px + 288, py + 166, *SI))
    for x in range(34, 288, 12):
        o.append(ln(px + x, py + (149 if 92 <= x <= 138 or 164 <= x <= 210 else 134), px + x, py + 166, '#9aa5b5', 1.2))
    o.append(t(px + 282, py + 163, '矽中介層（TSV）', 10.5, '#3f4b5e', 'end', False, ' stroke="#dde1e9" stroke-width="3" paint-order="stroke"'))
    for a, b in ((92, 138), (164, 210)):
        o.append(r(px + a, py + 135, px + b, py + 149, '#5f6b7d', rx=1) + t(px + (a + b) / 2, py + 146, '矽橋', 10, '#ffffff', 'middle'))
    for a, b in ((92, 108), (122, 138), (164, 180), (194, 210)):
        o.append(seam(px + a, px + b, py + 131.5))
    for a, b in ((28, 92), (138, 164), (210, 252)):
        o.append(bumps(px + a, px + b, py + 129))
    o.append(chip(px + 28, py + 101, px + 108, py + 129, INK, 'ASIC') + chip(px + 122, py + 101, px + 180, py + 129, SLATE, 'EIC'))
    o.append(chip(px + 194, py + 101, px + 252, py + 129, TEAL, 'PIC'))
    o.append(fau(px, py, 254, 97, 280, 134, 'FAU', 115))
    o.append(light(f'M{px + 301},{py + 115} L{px + 238},{py + 115}', 1.8) + arrow(px + 266, py + 115, 'left'))
    return ''.join(o)


def p4(px, py):
    o = [frame(px, py, '4', '玻璃中介層（TGV）', 'EIC 在玻璃上面、PIC 在玻璃下面', '光纖耦合器 → 玻璃底面波導 → 耦合介面 → PIC', '玻璃導熱差（k 不到 2 W/m·K）'), board(px, py), package(px, py, False)]
    for x in (118, 230):
        o.append(r(px + x, py + 132, px + x + 9, py + 171, '#9a8f7c'))
    o.append(r(px + 114, py + 108, px + 250, py + 132, *GLASS))
    for x in (121, 128, 135):
        o.append(ln(px + x, py + 108, px + x, py + 132, '#3f93ad', 1.4))
    o.append(t(px + 168, py + 124, '玻璃中介層', 10.5, '#0b5a73', 'middle') + t(px + 226, py + 121, '波導（橋）', 9.5, '#0b5a73', 'middle'))
    o.append(seam(px + 146, px + 196, py + 106) + chip(px + 142, py + 78, px + 200, py + 104, SLATE, 'EIC'))
    o.append(seam(px + 142, px + 186, py + 134) + chip(px + 138, py + 136, px + 206, py + 161, TEAL, 'PIC'))
    o.append(ln(px + 194, py + 128.5, px + 250, py + 128.5, '#59b3cc', 5, ' opacity=".95"') + r(px + 194, py + 131, px + 204, py + 138, JOINT))
    o.append(bumps(px + 28, px + 98, py + 166) + chip(px + 28, py + 129, px + 98, py + 166, INK, 'ASIC'))
    o.append(fau(px, py, 252, 114, 278, 171, '光纖耦合器', 128.5))
    o.append(light(f'M{px + 301},{py + 128.5} L{px + 199},{py + 128.5} L{px + 199},{py + 150}', 2.4))
    o.append(arrow(px + 265, py + 128.5, 'left') + arrow(px + 199, py + 143, 'down'))
    return ''.join(o)


def p5(px, py):
    o = [frame(px, py, '5', '玻璃載板，PIC 埋在裡面', '載板本身就是玻璃，PIC 放進凹槽', '光纖耦合器 → 玻璃表面波導 → 耦合介面 → PIC', '凹槽良率、壞了難重工'), board(px, py)]
    o.append(r(px + 24, py + 140, px + 288, py + 184, *GLASS) + r(px + 24, py + 136, px + 208, py + 140, '#b8a6d8') + r(px + 24, py + 182, px + 288, py + 186, '#b8a6d8'))
    for x in range(36, 148, 13):
        o.append(ln(px + x, py + 140, px + x, py + 182, '#3f93ad', 1.4))
    o.append(t(px + 86, py + 165, '玻璃載板（TGV）', 10.5, '#0b5a73', 'middle', False, ' stroke="#dcf0f5" stroke-width="4" paint-order="stroke"'))
    o.append(r(px + 150, py + 141, px + 230, py + 174, '#f6fbfc', '#3f93ad', 1, 0, ' stroke-dasharray="3 2"'))
    o.append(chip(px + 154, py + 142, px + 226, py + 165, TEAL, 'PIC') + r(px + 154, py + 165, px + 226, py + 171, '#c9b48a'))
    o.append(seam(px + 160, px + 202, py + 138) + chip(px + 156, py + 108, px + 206, py + 134, SLATE, 'EIC'))
    o.append(bumps(px + 28, px + 118, py + 130, 6) + chip(px + 28, py + 94, px + 118, py + 130, INK, 'ASIC'))
    o.append(ln(px + 210, py + 137.5, px + 256, py + 137.5, '#59b3cc', 5, ' opacity=".95"') + t(px + 258, py + 154, '波導（橋）', 10, '#0b5a73', 'middle'))
    o.append(r(px + 212, py + 139, px + 222, py + 146, JOINT) + fau(px, py, 256, 106, 284, 140, '光纖耦合器', 122))
    o.append(light(f'M{px + 301},{py + 122} L{px + 264},{py + 122} L{px + 264},{py + 137.5} L{px + 217},{py + 137.5} L{px + 217},{py + 155}', 2.4))
    o.append(arrow(px + 264, py + 131, 'down') + arrow(px + 240, py + 137.5, 'left') + arrow(px + 217, py + 148, 'down'))
    return ''.join(o)


def p6(px, py):
    o = [r(px, py, px + PW, py + PH, '#f4f1e9', LINE, 1), t(px + 18, py + 30, '越後面越貴，電性越好', 14.5, INK, '', True)]
    o.append(f'<path d="M{px + 24},{py + 62} H{px + 268}" stroke="{RED}" stroke-width="2"/>'
             f'<path d="M{px + 268},{py + 56} L{px + 282},{py + 62} L{px + 268},{py + 68} Z" fill="{RED}"/>')
    for i in range(5):
        x = px + 34 + i * 54
        o.append(f'<circle cx="{x}" cy="{py + 62}" r="11" fill="{INK}"/>' + t(x, py + 66.5, str(i + 1), 12, '#ffffff', 'middle', True))
    rows = (('#e3a94a', '1、2　聚合物波導', '便宜；FAU 往下射進孔，走波導到 PIC'),
            (SI[1], '3　矽', '導熱好、線路最細；精密線路只做在小塊矽橋上'),
            (GLASS[1], '4、5　玻璃', '介電損耗低、尺寸穩，適合做大；導熱比矽差'),
            (RED, '5　最難', '載板挖槽、把 PIC 埋進去，壞了不好重工'))
    y = py + 100
    for col, a, b in rows:
        o.append(r(px + 18, y - 10, px + 24, y + 22, col) + t(px + 34, y, a, 12.5, INK, '', True) + t(px + 34, y + 19, b, 11.5, MUT))
        y += 43
    return ''.join(o)


def carrier5():
    W, H = 960, 640
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="CPO 的五種承載做法：扇出 RDL、有機中介層、矽中介層加矽橋、玻璃中介層、玻璃載板" {FONT}>']
    o.append(r(0, 0, W, H, '#ffffff'))
    o.append(f'<text x="480" y="28" text-anchor="middle" {SERIF} font-size="16" font-weight="bold" fill="{INK}">CPO 的五種承載做法</text>')
    o.append(t(480, 48, '1、2 是 EIC 疊在 PIC 上；3 是三顆並排；4 是 EIC、PIC 分在玻璃兩面；5 是 PIC 埋進玻璃、EIC 疊在上面', 12, GREY, 'middle'))
    xs, ys = (10, 327, 644), (62, 336)
    for i, f in enumerate((p1, p2, p3, p4, p5, p6)):
        o.append(f(xs[i % 3], ys[i // 3]))
    x = 14
    for col, name, w in ((INK, 'ASIC 交換晶片', 108), (SLATE, 'EIC 電晶片', 92), (TEAL, 'PIC 光晶片', 92), ('#d98a2b', '銅對銅混合鍵合', 122), (TSV, 'PIC 裡的直通導線', 124), (JOINT, '耦合介面', 72), (LIGHT, '光路', 60)):
        o.append(r(x, 613, x + 12, 625, col) + t(x + 18, 623.5, name, 11.5, MUT))
        x += w + 18
    o.append(t(950, 623.5, '示意圖，非實際比例', 11, GREY, 'end') + '</svg>')
    return '\n'.join(o)


# ------------------------------------------------------------------ 可插拔模組大小
def xpo():
    W, H = 900, 236
    k = 4.6
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="OSFP、USFP、XPO 三種可插拔模組的寬度與頻寬" {FONT}>', r(0, 0, W, H, '#ffffff')]
    o.append(f'<text x="450" y="28" text-anchor="middle" {SERIF} font-size="16" font-weight="bold" fill="{INK}">同樣插在面板上，一隻能走多少</text>')
    o.append(t(450, 48, '寬度照比例：XPO 60.8 mm，約是 OSFP 的 2.7 倍；USFP 跟 OSFP 一樣大', 12, GREY, 'middle'))
    data = ((60, 22.5, '#8b94a3', 'OSFP（現在）', '1.6T', '', '8 通道 × 200G', '約 30 W'),
            (262, 22.5, TEAL, 'USFP', '6.4T', '→ 12.8T', '16 → 32 通道 × 400G', '規格上限 100 W，模組裡不用另做液冷'),
            (560, 60.8, RED, 'XPO', '12.8T', '→ 25.6T', '64 通道 × 200G → 400G', '液冷冷板做在模組裡，最高散 400 W'))
    for x, mm, col, name, big, nxt, lane, heat in data:
        w = mm * k
        o.append(r(x, 72, round(x + w, 1), 142, col, rx=4))
        cx = round(x + w / 2, 1)
        o.append(t(cx, 106 if nxt else 115, big, 22, '#ffffff', 'middle', True))
        if nxt:
            o.append(t(cx, 127, nxt, 13, '#ffffff', 'middle'))
        o.append(t(cx, 166, name, 15, INK, 'middle', True) + t(cx, 186, lane, 12.5, MUT, 'middle') + t(cx, 205, heat, 12.5, MUT, 'middle'))
    o.append(t(890, 228, '箭頭後面是規劃中的下一步；OSFP 是現在的耗電，USFP、XPO 是規格上限', 11, GREY, 'end') + '</svg>')
    return '\n'.join(o)


# ------------------------------------------------------------------ 光纖容量
def mcf():
    W, H = 900, 262
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="一般單模光纖、四核光纖、七核光纖的截面，與 212 Gbps 乘 23 波長乘 7 芯等於 34.132 Tbps" {FONT}>', r(0, 0, W, H, '#ffffff')]
    o.append(f'<text x="450" y="28" text-anchor="middle" {SERIF} font-size="16" font-weight="bold" fill="{INK}">一根光纖走更多資料：多放幾條芯，每條芯走多種波長</text>')

    def fib(cx, cy, rad, cores, name, sub):
        s = f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="#eef7fb" stroke="{TEAL}" stroke-width="1.5"/>'
        for dx, dy in cores:
            s += (f'<circle cx="{round(cx + dx, 1)}" cy="{round(cy + dy, 1)}" r="9" fill="{LIGHT}" opacity=".18"/>'
                  f'<circle cx="{round(cx + dx, 1)}" cy="{round(cy + dy, 1)}" r="4.5" fill="{LIGHT}"/>')
        return s + t(cx, 226, name, 13.5, INK, 'middle', True) + t(cx, 246, sub, 11.5, MUT, 'middle')
    hexa = [(0, 0)] + [(41.5 * c, 41.5 * d) for c, d in ((1, 0), (.5, .866), (-.5, .866), (-1, 0), (-.5, -.866), (.5, -.866))]
    o.append(fib(96, 128, 62.5, [(0, 0)], '一般單模', '1 條芯，外徑 125 µm'))
    o.append(fib(272, 128, 62.5, [(a, b) for a in (-20, 20) for b in (-20, 20)], '四核（SDM4 規格）', '4 條芯，外徑一樣 125 µm'))
    o.append(ln(252, 96, 292, 96, MUT, 1) + t(272, 91, '芯距 40 µm', 10.5, MUT, 'middle'))
    o.append(fib(456, 128, 70, hexa, '七核（實驗用）', '7 條芯，芯距 41.5 µm（外徑示意）'))
    rows = ((INK, '212 Gbps', '單通道（PAM4）'), (TEAL, '× 23', '種波長，一顆量子點梳狀雷射就有'), (PURPLE, '× 7', '條芯，七核光纖'), (RED, '＝ 34.132 Tbps', '一根七核光纖，實驗室累計'))
    y = 52
    for col, a, b in rows:
        o.append(r(566, y, 886, y + 42, '#fcfbf8', LINE, 1) + r(566, y, 572, y + 42, col))
        o.append(t(586, y + 27, a, 17, col, '', True) + t(876, y + 26, b, 11.5, MUT, 'end'))
        y += 50
    o.append('</svg>')
    return '\n'.join(o)


figs = {'carrier5': carrier5(), 'xpo': xpo(), 'mcf': mcf()}
for k, v in figs.items():
    (HERE / f'{k}.svg').write_text(v, encoding='utf-8', newline='\n')
    print(k, len(v))

if '--preview' in sys.argv:
    out = ROOT / '.tmp-cpo' / 'preview.html'
    out.write_text('<!doctype html><meta charset="utf-8"><body style="margin:20px;width:1000px;background:#fff">' + '<hr>'.join(figs.values()), encoding='utf-8')

if '--apply' in sys.argv:
    page = ROOT / 'CPO.html'
    with open(page, encoding='utf-8', newline='') as f:
        s = f.read()
    for k, v in figs.items():
        a, b = f'<!-- {k}-start -->', f'<!-- {k}-end -->'
        if s.count(a) != 1 or s.count(b) != 1:
            sys.exit(f'CPO.html 找不到 {k} 標記')
        i, j = s.index(a) + len(a), s.index(b)
        s = s[:i] + '\r\n' + v.replace('\n', '\r\n') + '\r\n' + s[j:]
    with open(page, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    shutil.copyfile(page, ROOT / 'index.html')
    print('已套進 CPO.html 並複製成 index.html')
