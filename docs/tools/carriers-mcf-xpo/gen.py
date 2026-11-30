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


def fau(x1, y1, x2, y2, name='FAU'):
    return (r(x1, y1, x2, y2, '#ffffff', TEAL, 1.4) + t(x2, y1 - 5, name, 10.5, TEAL, 'end')
            + ln(x1 - 24, (y1 + y2) / 2, x1, (y1 + y2) / 2, TEAL, 2.4))


# ------------------------------------------------------------------ 五種承載
PW, PH = 306, 262


def frame(px, py, no, title, what, light, watch):
    o = [r(px, py, px + PW, py + PH, '#fcfbf8', LINE, 1)]
    o.append(f'<circle cx="{px + 22}" cy="{py + 24}" r="11" fill="{INK}"/>')
    o.append(t(px + 22, py + 28.5, no, 12, '#ffffff', 'middle', True))
    o.append(t(px + 40, py + 29, title, 14, INK, '', True) + t(px + 14, py + 54, what, 11.5, MUT))
    o.append(t(px + 14, py + 232, '光路：' + light, 11.5, TEAL))
    o.append(t(px + 14, py + 250, '要留意：' + watch, 11.5, '#8f2a22'))
    return ''.join(o)


def board(px, py, x1=58, x2=290):
    return (balls(px + x1, px + x2, py + 191) + r(px + 14, py + 196, px + 292, py + 209, *PCB)
            + t(px + 288, py + 206, '電路板', 10, MUT, 'end'))


def p1(px, py):
    o = [frame(px, py, '1', '扇出 RDL', '光引擎與 ASIC 都放在扇出佈線層（模封料＋RDL）上', '聚合物波導＋45° 鏡', '線寬線距下限、翹曲'), board(px, py)]
    o.append(r(px + 56, py + 160, px + 290, py + 187, *RDL))
    o.append(t(px + 285, py + 178, '扇出 RDL', 10.5, '#6f5d33', 'end'))
    o.append(ln(px + 56, py + 173, px + 127, py + 173, '#e3a94a', 7, ' opacity=".8"'))
    o.append(f'<path d="M{px + 119},{py + 181} L{px + 135},{py + 181} L{px + 135},{py + 165} Z" fill="{AMBER}"/>')
    o.append(t(px + 140, py + 184, '45° 鏡', 10, AMBER))
    o.append(bumps(px + 84, px + 170, py + 155) + bumps(px + 198, px + 286, py + 155))
    o.append(chip(px + 84, py + 127, px + 170, py + 155, TEAL, 'PIC') + seam(px + 92, px + 162, py + 125))
    o.append(chip(px + 92, py + 97, px + 162, py + 123, SLATE, 'EIC') + chip(px + 198, py + 118, px + 286, py + 155, INK, 'ASIC'))
    o.append(fau(px + 36, py + 158, px + 56, py + 188))
    path = f'M{px + 12},{py + 173} L{px + 127},{py + 173} L{px + 127},{py + 146}'
    o.append(f'<path d="{path}" fill="none" stroke="{LIGHT}" stroke-width="1.8"/>' + dot(path, 2.6))
    return ''.join(o)


def p2(px, py):
    o = [frame(px, py, '2', '有機中介層', '多一層有機中介層，光路埋在裡面', '內埋的聚合物波導＋45° 鏡', '熱膨脹（8–18 ppm/°C）'), board(px, py)]
    o.append(r(px + 56, py + 171, px + 290, py + 187, *PKG) + t(px + 285, py + 183, '封裝基板', 10.5, MUT, 'end'))
    o.append(bumps(px + 58, px + 288, py + 166, 5, 12))
    o.append(r(px + 56, py + 137, px + 290, py + 166, *ORG) + t(px + 285, py + 156, '有機中介層', 10.5, '#4d6532', 'end'))
    o.append(ln(px + 56, py + 152, px + 127, py + 152, '#e3a94a', 7, ' opacity=".8"'))
    o.append(f'<path d="M{px + 119},{py + 160} L{px + 135},{py + 160} L{px + 135},{py + 144} Z" fill="{AMBER}"/>')
    o.append(t(px + 140, py + 162, '45° 鏡', 10, AMBER))
    o.append(bumps(px + 84, px + 170, py + 132) + bumps(px + 198, px + 286, py + 132))
    o.append(chip(px + 84, py + 105, px + 170, py + 132, TEAL, 'PIC') + seam(px + 92, px + 162, py + 103))
    o.append(chip(px + 92, py + 75, px + 162, py + 101, SLATE, 'EIC') + chip(px + 198, py + 95, px + 286, py + 132, INK, 'ASIC'))
    o.append(fau(px + 36, py + 137, px + 56, py + 167))
    path = f'M{px + 12},{py + 152} L{px + 127},{py + 152} L{px + 127},{py + 124}'
    o.append(f'<path d="{path}" fill="none" stroke="{LIGHT}" stroke-width="1.8"/>' + dot(path, 2.6))
    return ''.join(o)


def p3(px, py):
    o = [frame(px, py, '3', '矽中介層＋矽橋', 'PIC、EIC、ASIC 並排，用小塊矽橋接起來', '從晶片側邊直接進', '光罩面積、TSV 成本、側邊對位'), board(px, py)]
    o.append(r(px + 56, py + 171, px + 290, py + 187, *PKG) + t(px + 285, py + 183, '封裝基板', 10.5, MUT, 'end'))
    o.append(bumps(px + 58, px + 288, py + 166, 5, 12))
    o.append(r(px + 56, py + 134, px + 290, py + 166, *SI))
    for x in range(66, 290, 12):
        o.append(ln(px + x, py + 151, px + x, py + 166, '#9aa5b5', 1.2))
    o.append(t(px + 72, py + 163, '矽中介層（TSV）', 10.5, '#3f4b5e', '', False, ' stroke="#dde1e9" stroke-width="3" paint-order="stroke"'))
    for a, b in ((104, 150), (176, 222)):
        o.append(r(px + a, py + 135, px + b, py + 149, '#5f6b7d', rx=1) + t(px + (a + b) / 2, py + 146, '矽橋', 10, '#ffffff', 'middle'))
        o.append(seam(px + a, px + b, py + 131.5))
    for a, b in ((62, 104), (222, 286)):
        o.append(bumps(px + a, px + b, py + 129))
    o.append(chip(px + 62, py + 101, px + 120, py + 129, TEAL, 'PIC') + chip(px + 134, py + 101, px + 192, py + 129, SLATE, 'EIC'))
    o.append(chip(px + 206, py + 101, px + 286, py + 129, INK, 'ASIC'))
    o.append(fau(px + 38, py + 101, px + 60, py + 129))
    path = f'M{px + 14},{py + 115} L{px + 78},{py + 115}'
    o.append(f'<path d="{path}" fill="none" stroke="{LIGHT}" stroke-width="1.8"/>' + dot(path, 1.8))
    return ''.join(o)


def p4(px, py):
    o = [frame(px, py, '4', '玻璃中介層（TGV）', 'EIC 在玻璃上面、PIC 在玻璃下面', '玻璃波導＋耦合器', '玻璃導熱差（k 不到 2 W/m·K）'), board(px, py)]
    o.append(r(px + 56, py + 171, px + 290, py + 187, *PKG) + t(px + 285, py + 183, '封裝基板', 10.5, MUT, 'end'))
    for x in (64, 168):
        o.append(r(px + x, py + 132, px + x + 9, py + 171, '#cf9a55'))
    o.append(r(px + 56, py + 108, px + 184, py + 132, *GLASS))
    for x in (68, 78, 158, 168, 176):
        o.append(ln(px + x, py + 108, px + x, py + 132, '#3f93ad', 1.4))
    o.append(t(px + 120, py + 124, '玻璃中介層', 10.5, '#0b5a73', 'middle'))
    o.append(seam(px + 92, px + 150, py + 106) + chip(px + 92, py + 78, px + 150, py + 104, SLATE, 'EIC'))
    o.append(seam(px + 92, px + 150, py + 134) + chip(px + 88, py + 136, px + 154, py + 161, TEAL, 'PIC'))
    o.append(ln(px + 56, py + 128.5, px + 96, py + 128.5, '#59b3cc', 5, ' opacity=".9"'))
    o.append(r(px + 87, py + 130, px + 97, py + 138, '#0b5a73'))
    o.append(bumps(px + 202, px + 286, py + 166))
    o.append(chip(px + 202, py + 129, px + 286, py + 166, INK, 'ASIC'))
    o.append(fau(px + 36, py + 114, px + 56, py + 143, '耦合器'))
    path = f'M{px + 12},{py + 128.5} L{px + 94},{py + 128.5}'
    o.append(f'<path d="{path}" fill="none" stroke="{LIGHT}" stroke-width="1.8"/>' + dot(path, 2.2))
    return ''.join(o)


def p5(px, py):
    o = [frame(px, py, '5', '玻璃載板，PIC 埋在裡面', '載板本身就是玻璃，PIC 放進凹槽', '玻璃波導', '凹槽良率、壞了難重工'), board(px, py)]
    o.append(r(px + 56, py + 136, px + 290, py + 184, *GLASS))
    for y in (133, 182):
        o.append(r(px + 56, py + y, px + 290, py + y + 4, '#b8a6d8'))
    for x in range(192, 288, 13):
        o.append(ln(px + x, py + 138, px + x, py + 182, '#3f93ad', 1.4))
    o.append(t(px + 239, py + 164, '玻璃載板（TGV）', 10.5, '#0b5a73', 'middle', False, ' stroke="#dcf0f5" stroke-width="4" paint-order="stroke"'))
    o.append(r(px + 92, py + 137, px + 166, py + 172, '#f6fbfc', '#3f93ad', 1, 0, ' stroke-dasharray="3 2"'))
    o.append(chip(px + 96, py + 140, px + 162, py + 164, TEAL, 'PIC') + r(px + 96, py + 164, px + 162, py + 170, '#c9b48a'))
    o.append(seam(px + 102, px + 156, py + 136.5) + chip(px + 100, py + 108, px + 158, py + 134, SLATE, 'EIC'))
    o.append(bumps(px + 194, px + 286, py + 128))
    o.append(chip(px + 194, py + 92, px + 286, py + 128, INK, 'ASIC'))
    o.append(ln(px + 56, py + 152, px + 96, py + 152, '#59b3cc', 6, ' opacity=".9"'))
    o.append(fau(px + 36, py + 138, px + 56, py + 167, '耦合器'))
    path = f'M{px + 12},{py + 152} L{px + 112},{py + 152}'
    o.append(f'<path d="{path}" fill="none" stroke="{LIGHT}" stroke-width="1.8"/>' + dot(path, 1.9))
    return ''.join(o)


def p6(px, py):
    o = [r(px, py, px + PW, py + PH, '#f4f1e9', LINE, 1), t(px + 18, py + 30, '越後面越貴，電性越好', 14.5, INK, '', True)]
    o.append(f'<path d="M{px + 24},{py + 62} H{px + 268}" stroke="{RED}" stroke-width="2"/>'
             f'<path d="M{px + 268},{py + 56} L{px + 282},{py + 62} L{px + 268},{py + 68} Z" fill="{RED}"/>')
    for i in range(5):
        x = px + 34 + i * 54
        o.append(f'<circle cx="{x}" cy="{py + 62}" r="11" fill="{INK}"/>' + t(x, py + 66.5, str(i + 1), 12, '#ffffff', 'middle', True))
    rows = (('#e3a94a', '1、2　聚合物波導', '便宜；光要靠 45° 鏡轉進晶片'),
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
    for col, name, w in ((INK, 'ASIC 交換晶片', 108), (SLATE, 'EIC 電晶片', 92), (TEAL, 'PIC 光晶片', 92), ('#d98a2b', '銅對銅混合鍵合', 122), (LIGHT, '光路', 60)):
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
