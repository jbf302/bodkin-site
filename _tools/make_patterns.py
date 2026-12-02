#!/usr/bin/env python3
"""Makes the free pattern downloads from the app's own designs.

Run: python3 _tools/make_patterns.py [path/to/needlepoint-ios]
Reads Templates.swift and Colors.swift, writes assets/img/patterns/<id>.svg (preview),
assets/patterns/<id>.pdf (printed with headless Chrome) and _data/patterns.yml.
Only the app's original pixel designs; never imported or sample charts.
"""
import base64, math, os, re, subprocess, sys, tempfile

IDS = ['strawberry', 'heart', 'kitty', 'mushroom', 'bee', 'whale', 'gingerbread', 'snowman']
SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
APP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(SITE, '..', 'needlepoint-ios'))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
SYMBOLS = ['×', '●', '▲', '■', '◆', '○', '□', '△', '♥', '★', '+', '◇']

src = open(os.path.join(APP, 'Needlepoint/Model/Templates.swift')).read()
colors = {n: (h, dmc) for n, h, dmc in re.findall(r'\("([^"]+)", 0x([0-9A-Fa-f]{6}), "([^"]+)"\)',
                                                   open(os.path.join(APP, 'Needlepoint/Model/Colors.swift')).read())}


def template(tid):
    m = re.search(r'static let \w+ = pixel\(\s*id: "' + tid + r'"(.*?)\n        \]\)', src, re.S)
    body = m.group(1)
    assert 'chartedCurves' not in body and 'guide:' not in body, tid + ': only plain full-stitch designs'
    get = lambda k, d=None: (re.search(k + r': "([^"]*)"', body) or [None, d])[1]
    margin = int((re.search(r'margin: (\d+)', body) or [None, 3])[1])
    key = re.findall(r'\("(.)", "([^"]+)"\)', body.split('rows:')[0])
    rows = re.findall(r'^\s*"([^"]*)",?\s*$', body.split('rows:')[1], re.M)
    w, h = max(map(len, rows)) + 2 * margin, len(rows) + 2 * margin
    names = []  # palette in key order, merged by thread like the app does
    for _, n in key:
        if n not in names:
            names.append(n)
    look = {c: names.index(n) for c, n in key}
    grid = [[look[key[0][0]]] * w for _ in range(h)]
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            grid[y + margin][x + margin] = look.get(c, look[key[0][0]])
    border = get('border')
    if border:
        if border not in names:
            names.append(border)
        b = names.index(border)
        for x in range(w):
            grid[0][x] = grid[h - 1][x] = b
        for y in range(h):
            grid[y][0] = grid[y][w - 1] = b
    for n in names:
        assert n in colors, 'unknown thread ' + n
    return dict(id=tid, name=get('name'), blurb=get('blurb'), w=w, h=h, grid=grid, names=names)


def lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return .299 * r + .587 * g + .114 * b


def preview_svg(t, s=10):
    rects = ''.join(f"<rect x='{x * s}' y='{y * s}' width='{s}' height='{s}' fill='#{colors[t['names'][c]][0]}'/>"
                    for y, row in enumerate(t['grid']) for x, c in enumerate(row))
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {t['w'] * s} {t['h'] * s}' shape-rendering='crispEdges' "
            f"role='img' aria-label='{t['name']}'>{rects}</svg>\n")


def floss_skeins(stitches):
    # Same as the site calculator and the app: full crosses on 14 count, 2 strands of DMC floss.
    yards = math.ceil(stitches * 2 * (0.5 / 80) * 1.15 * 2) / 2
    return max(1, math.ceil(yards * 2 / 52.2))


def chart_html(t):
    counts = [sum(row.count(i) for row in t['grid']) for i in range(len(t['names']))]
    cell = round(min(7.0 / t['w'], 8.6 / t['h'], 0.3), 3)  # inches: as big as the page allows
    cells = []
    for y, row in enumerate(t['grid']):
        for x, c in enumerate(row):
            hexc = colors[t['names'][c]][0]
            ink = '#000' if lum(hexc) > .55 else '#fff'
            cells.append(f"<div style='background:#{hexc};color:{ink}'>{SYMBOLS[c]}</div>")
    lines = ''.join(f"<i class='v{' b' if x % 10 == 0 else ''}' style='left:{x * cell}in'></i>" for x in range(t['w'] + 1))
    lines += ''.join(f"<i class='h{' b' if y % 10 == 0 else ''}' style='top:{y * cell}in'></i>" for y in range(t['h'] + 1))
    nums = ''.join(f"<span class='nx' style='left:{x * cell}in'>{x}</span>" for x in range(10, t['w'], 10))
    nums += ''.join(f"<span class='ny' style='top:{y * cell}in'>{y}</span>" for y in range(10, t['h'], 10))
    arrows = (f"<span class='ax' style='left:{t['w'] / 2 * cell}in'>▼</span>"
              f"<span class='ay' style='top:{t['h'] / 2 * cell}in'>▶</span>")
    key = ''.join(
        f"<tr><td><span class='sw' style='background:#{colors[n][0]};color:{'#000' if lum(colors[n][0]) > .55 else '#fff'}'>{SYMBOLS[i]}</span></td>"
        f"<td>DMC {colors[n][1]}</td><td>{n}</td><td class='r'>{counts[i]}</td><td class='r'>{floss_skeins(counts[i])}</td></tr>"
        for i, n in enumerate(t['names']))
    size = lambda m: f"{t['w'] / m:.1f} × {t['h'] / m:.1f} in"
    foot = "Free pattern from Bodkin · bodkinapp.com · For personal use: please don't sell or republish this chart."
    return f"""<!doctype html><meta charset='utf-8'><style>
@page{{size:letter;margin:.5in}} body{{font:11pt -apple-system,Helvetica,Arial,sans-serif;color:#2b2433;margin:0}}
h1{{font-size:22pt;margin:0 0 .05in}} .blurb{{color:#5d5566;margin:0 0 .2in}}
.page{{page-break-after:always;position:relative;min-height:9.6in}} .page:last-child{{page-break-after:auto}}
.foot{{position:absolute;bottom:0;left:0;right:0;font-size:8pt;color:#5d5566;text-align:center}}
.top{{display:flex;gap:.3in;align-items:flex-start}} .prev{{width:2.6in;border:1px solid #ccc}}
table{{border-collapse:collapse;font-size:10pt}} td,th{{padding:.04in .08in;border-bottom:1px solid #e5e0d5;text-align:left}} .r{{text-align:right}}
.sw{{display:inline-block;width:.22in;height:.22in;line-height:.22in;text-align:center;border:1px solid #999;font-size:9pt}}
.info p{{margin:.03in 0}} h2{{font-size:13pt;margin:.25in 0 .08in}} ul{{margin:.05in 0;padding-left:.2in}}
.chart{{position:relative;margin:.35in 0 0 .35in;width:{t['w'] * cell}in;height:{t['h'] * cell}in}}
.cells{{display:grid;grid-template-columns:repeat({t['w']},{cell}in);grid-auto-rows:{cell}in}}
.cells div{{font-size:{cell * 40:.1f}pt;line-height:{cell}in;text-align:center;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.sw{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
i{{position:absolute;background:#8f8899}} i.v{{top:0;bottom:0;width:.4pt}} i.h{{left:0;right:0;height:.4pt}} i.b{{background:#000}} i.v.b{{width:1.4pt}} i.h.b{{height:1.4pt}}
.nx,.ny,.ax,.ay{{position:absolute;font-size:7pt;color:#5d5566}} .nx{{top:-.16in;transform:translateX(-50%)}} .ny{{left:-.25in;transform:translateY(-50%)}}
.ax{{top:-.3in;transform:translateX(-50%);color:#000;font-size:9pt}} .ay{{left:-.33in;transform:translateY(-50%);color:#000;font-size:9pt}}
</style>
<div class='page'>
<h1>{t['name']}</h1><p class='blurb'>{t['blurb']}</p>
<div class='top'><img class='prev' src='data:image/svg+xml;base64,{base64.b64encode(preview_svg(t, 10).encode()).decode()}'>
<div class='info'>
<p><b>{t['w']} × {t['h']} stitches</b>, {len(t['names'])} colors</p>
<p>On 13 mesh canvas: {size(13)}</p><p>On 14 count Aida: {size(14)}</p><p>On 18 count Aida or 18 mesh: {size(18)}</p>
<p>Add 2 in of margin on every side.</p>
</div></div>
<h2>Key</h2>
<table><tr><th></th><th>Thread</th><th>Color</th><th class='r'>Stitches</th><th class='r'>Skeins*</th></tr>{key}</table>
<p style='font-size:9pt;color:#5d5566'>*DMC stranded floss, full crosses on 14 count Aida in 2 strands. For needlepoint wool, enter the stitch counts in the thread calculator at bodkinapp.com/tools/thread-calculator.</p>
<h2>How to stitch it</h2>
<ul><li><b>Cross-stitch:</b> each square is one full cross on Aida. Start at the center (the arrows on the chart) and work out. You can leave the background color unstitched if you like the fabric showing.</li>
<li><b>Needlepoint:</b> each square is one tent stitch. Stitch the design first, then the background in basketweave.</li>
<li>Bold lines mark every 10 squares.</li></ul>
<div class='foot'>{foot}</div></div>
<div class='page'><h1 style='font-size:14pt'>{t['name']} · chart</h1>
<div class='chart'><div class='cells'>{''.join(cells)}</div>{lines}{nums}{arrows}</div>
<div class='foot'>{foot}</div></div>"""


os.makedirs(os.path.join(SITE, 'assets/img/patterns'), exist_ok=True)
os.makedirs(os.path.join(SITE, 'assets/patterns'), exist_ok=True)
os.makedirs(os.path.join(SITE, '_data'), exist_ok=True)
data = []
for tid in IDS:
    t = template(tid)
    assert len(t['names']) <= len(SYMBOLS)
    open(os.path.join(SITE, f'assets/img/patterns/{tid}.svg'), 'w').write(preview_svg(t))
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(chart_html(t))
    pdf = os.path.join(SITE, f'assets/patterns/{tid}.pdf')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={pdf}', 'file://' + f.name],
                   check=True, capture_output=True)
    os.unlink(f.name)
    data.append(f"- id: {tid}\n  name: \"{t['name']}\"\n  blurb: \"{t['blurb']}\"\n  width: {t['w']}\n  height: {t['h']}\n  colors: {len(t['names'])}\n")
    print('made', tid, t['w'], 'x', t['h'], len(t['names']), 'colors')
open(os.path.join(SITE, '_data/patterns.yml'), 'w').write('# Written by _tools/make_patterns.py\n' + ''.join(data))
