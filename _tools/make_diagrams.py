#!/usr/bin/env python3
"""Draws the how-to diagrams in assets/img/learn/. Run: python3 _tools/make_diagrams.py"""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img', 'learn')
INK, TEAL, MUTED = '#2b2433', '#0f7b6c', '#5d5566'
RED, GREEN, BROWN, WHITE, BLACK = '#c72b3b', '#7fa33a', '#8a5a3b', '#fbfbf8', '#222'
CANVAS, THREAD = '#f6efdc', '#d2bd8f'
WOOL_A, WOOL_B = '#2f6f9f', '#7aa8cf'
FONT = "font-family='-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif'"


def svg(w, h, body, title):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' role='img' aria-label='{title}' {FONT}>"
            f"<title>{title}</title>{''.join(body)}</svg>\n")


def badge(x, y, n):
    return (f"<circle cx='{x}' cy='{y}' r='11' fill='{TEAL}' stroke='#fff' stroke-width='2'/>"
            f"<text x='{x}' y='{y + 4.5}' text-anchor='middle' font-size='13' font-weight='700' fill='#fff'>{n}</text>")


def text(x, y, s, size=14, anchor='middle', weight=400, fill=INK):
    return f"<text x='{x}' y='{y}' text-anchor='{anchor}' font-size='{size}' font-weight='{weight}' fill='{fill}'>{s}</text>"


def line(x1, y1, x2, y2, color, w, cap='round', extra=''):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{w}' stroke-linecap='{cap}' {extra}/>"


# ---------- Chart anatomy ----------
def chart():
    s, ox, oy, W, H = 22, 40, 40, 20, 16
    apple = ["......BG.....",
             "......B.GG...",
             "..RRRRRRRR...",
             ".RRRRRRRRRR..",
             "RRRRRRRRRRRR.",
             "RRRRRRRRRRRR.",
             "RRRRRRRRRRRR.",
             "RRRRRRRRRRRR.",
             ".RRRRRRRRRR..",
             ".RRRRRRRRRR..",
             "..RRRRRRRR...",
             "...RRR.RRR..."]
    ax, ay = 4, 2
    fills = {'R': RED, 'G': GREEN, 'B': BROWN}
    b = [f"<rect width='100%' height='100%' fill='#fff'/>"]

    def sym(k, cx, cy):
        r = s * .22
        if k == 'R':
            return line(cx - r, cy - r, cx + r, cy + r, '#fff', 2) + line(cx - r, cy + r, cx + r, cy - r, '#fff', 2)
        if k == 'G':
            return f"<path d='M{cx} {cy - r}L{cx + r} {cy + r}H{cx - r}Z' fill='none' stroke='{INK}' stroke-width='1.6'/>"
        return f"<rect x='{cx - r * .8}' y='{cy - r * .8}' width='{r * 1.6}' height='{r * 1.6}' fill='#fff'/>"

    for r, row in enumerate(apple):
        for c, k in enumerate(row):
            if k in fills:
                x, y = ox + (ax + c) * s, oy + (ay + r) * s
                b.append(f"<rect x='{x}' y='{y}' width='{s}' height='{s}' fill='{fills[k]}'/>")
                b.append(sym(k, x + s / 2, y + s / 2))
    # Three-quarter stitches round off the apple: (col, row, triangle corners as unit offsets).
    for c, r, tri in [(1, 2, [(1, 0), (1, 1), (0, 1)]), (10, 2, [(0, 0), (1, 1), (0, 1)]),
                      (0, 3, [(1, 0), (1, 1), (0, 1)]), (11, 3, [(0, 0), (1, 1), (0, 1)]),
                      (0, 8, [(0, 0), (1, 0), (1, 1)]), (11, 8, [(0, 0), (1, 0), (0, 1)])]:
        x, y = ox + (ax + c) * s, oy + (ay + r) * s
        pts = ' '.join(f"{x + dx * s},{y + dy * s}" for dx, dy in tri)
        b.append(f"<polygon points='{pts}' fill='{RED}'/>")
    # Grid: thin lines, bold every 10.
    for i in range(W + 1):
        b.append(line(ox + i * s, oy, ox + i * s, oy + H * s, INK if i % 10 == 0 else '#c9c3cf', 2.2 if i % 10 == 0 else .8, 'butt'))
    for j in range(H + 1):
        b.append(line(ox, oy + j * s, ox + W * s, oy + j * s, INK if j % 10 == 0 else '#c9c3cf', 2.2 if j % 10 == 0 else .8, 'butt'))
    # Backstitch: a vein down the leaf, in black, hole to hole.
    p = lambda hx, hy: f"{ox + (ax + hx) * s},{oy + (ay + hy) * s}"
    b.append(f"<polyline points='{p(7, 1)} {p(9, 1)} {p(10, 2)}' fill='none' stroke='{BLACK}' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/>")
    # French knot: a highlight, on a hole.
    kx, ky = ox + (ax + 3) * s, oy + (ay + 4) * s
    b.append(f"<circle cx='{kx}' cy='{ky}' r='5.5' fill='{WHITE}' stroke='{INK}' stroke-width='1.5'/>")
    # Center arrows and numbers along the edges.
    cx, cy = ox + 10 * s, oy + 8 * s
    b.append(f"<path d='M{cx - 8} {oy - 20}H{cx + 8}L{cx} {oy - 6}Z' fill='{INK}'/>")
    b.append(f"<path d='M{ox - 20} {cy - 8}V{cy + 8}L{ox - 6} {cy}Z' fill='{INK}'/>")
    b.append(text(ox + 10 * s, oy + H * s + 18, '10', 12, fill=MUTED))
    b.append(text(ox - 10, oy + 10 * s + 4, '10', 12, 'end', fill=MUTED))
    # Callouts.
    b += [badge(ox + (ax + 6.5) * s, oy + (ay + 6.5) * s, 1), badge(ox + 10 * s, oy + 15 * s, 2),
          badge(cx + 26, oy - 13, 3), badge(ox + (ax + 1) * s - 4, oy + (ay + 1) * s + 2, 4),
          badge(ox + (ax + 10) * s + 14, oy + (ay + 0.6) * s, 5), badge(kx - 18, ky - 16, 6)]
    # Key.
    kx0, ky0 = ox, oy + H * s + 34
    b.append(text(kx0, ky0 + 10, 'Key', 16, 'start', 700))
    rows = [('R', RED, '321', 'Red'), ('G', GREEN, '3347', 'Medium Yellow Green'), ('B', BROWN, '433', 'Medium Brown')]
    for i, (k, col, num, name) in enumerate(rows):
        y = ky0 + 28 + i * 34
        b.append(f"<rect x='{kx0}' y='{y}' width='{s}' height='{s}' fill='{col}' stroke='#c9c3cf'/>")
        b.append(sym(k, kx0 + s / 2, y + s / 2))
        b.append(text(kx0 + s + 10, y + 16, f'DMC {num}', 14, 'start', 600))
        b.append(text(kx0 + s + 104, y + 16, name, 13, 'start', fill=MUTED))
    y = ky0 + 28 + 3 * 34
    b.append(line(kx0 + 2, y + s / 2, kx0 + s - 2, y + s / 2, BLACK, 3))
    b.append(text(kx0 + s + 10, y + 16, 'DMC 310', 14, 'start', 600))
    b.append(text(kx0 + s + 104, y + 16, 'Black, backstitch', 13, 'start', fill=MUTED))
    y += 34
    b.append(f"<circle cx='{kx0 + s / 2}' cy='{y + s / 2}' r='5.5' fill='{WHITE}' stroke='{INK}' stroke-width='1.5'/>")
    b.append(text(kx0 + s + 10, y + 16, 'DMC B5200', 14, 'start', 600))
    b.append(text(kx0 + s + 104, y + 16, 'Snow White, French knot', 13, 'start', fill=MUTED))
    return svg(ox + W * s + 30, ky0 + 28 + 5 * 34 + 6, b, 'Parts of a cross-stitch chart: an apple with a key')


# ---------- Needlepoint canvas helpers ----------
def basketweave_rows(m, count=None):
    """Diagonal rows from the upper right corner of an m x m area of intersections, alternately up and down.
    Cells are (col, row) of canvas intersections; a tent stitch over (c, r) runs from hole (c, r+1) up to (c+1, r)."""
    rows = []
    for t in range(2 * m - 1 if count is None else count):
        cells = [(m - 1 - t + r, r) for r in range(max(0, t - (m - 1)), min(t, m - 1) + 1)]
        down = t % 2 == 1
        rows.append((cells if down else cells[::-1], down))
    return rows


def back_segments(rows):
    """Thread on the back between consecutive stitches of a row: from one stitch's top hole to the next one's bottom hole."""
    return [((a[0] + 1, a[1]), (b[0], b[1] + 1)) for cells in rows for a, b in zip(cells, cells[1:])]
def canvas(ox, oy, cols, rows, s):
    """Mono canvas: threads at half-hole offsets; holes at integer points."""
    x0, y0, x1, y1 = ox - .8 * s, oy - .8 * s, ox + (cols + .8) * s, oy + (rows + .8) * s
    b = [f"<rect x='{x0}' y='{y0}' width='{x1 - x0}' height='{y1 - y0}' fill='{CANVAS}' rx='6'/>"]
    for i in range(-1, cols + 1):
        b.append(line(ox + (i + .5) * s, y0, ox + (i + .5) * s, y1, THREAD, s * .32, 'butt'))
    for j in range(-1, rows + 1):
        b.append(line(x0, oy + (j + .5) * s, x1, oy + (j + .5) * s, THREAD, s * .32, 'butt'))
    return b


def basketweave():
    s, ox, oy, n = 46, 60, 84, 6
    b = canvas(ox, oy, n, n, s)
    rows = basketweave_rows(n, 5)
    order = [c for cells, _ in rows for c in cells]
    hole = lambda hx, hy: (ox + hx * s, oy + hy * s)
    for i, (c, r) in enumerate(order):
        x1, y1 = hole(c + .5 - .5, r + .5 + .5)
        x2, y2 = hole(c + .5 + .5, r + .5 - .5)
        col = WOOL_A if any((c, r) in cells and down for cells, down in rows) else WOOL_B
        b.append(line(x1 + 5, y1 - 5, x2 - 5, y2 + 5, col, s * .3))
    for i, (c, r) in enumerate(order):
        x, y = hole(c + .5, r + .5)
        b.append(f"<circle cx='{x}' cy='{y}' r='9' fill='#fff' opacity='.9'/>")
        b.append(text(x, y + 4.5, i + 1, 12, weight=700))
    b.append(text(ox + n * s / 2, 26, 'Start in the upper right corner', 14, weight=600))
    lx = ox + n * s + 64
    b.append(line(lx, 110, lx + 30, 110, WOOL_A, 12))
    b.append(text(lx + 42, 115, 'Rows worked down', 14, 'start'))
    b.append(text(lx + 42, 133, 'vertical thread on top', 13, 'start', fill=MUTED))
    b.append(line(lx, 165, lx + 30, 165, WOOL_B, 12))
    b.append(text(lx + 42, 170, 'Rows worked up', 14, 'start'))
    b.append(text(lx + 42, 188, 'horizontal thread on top', 13, 'start', fill=MUTED))
    b.append(text(lx, 230, 'Each diagonal row goes the', 13, 'start', fill=MUTED))
    b.append(text(lx, 247, 'opposite way to the last.', 13, 'start', fill=MUTED))
    return svg(lx + 240, oy + n * s + 56, b, 'Basketweave stitch order: diagonal rows from the upper right corner, alternately down and up')


def backs():
    s, n, gap = 34, 5, 94
    w = n * s
    b = [f"<rect width='100%' height='100%' fill='#fff'/>"]
    bw = back_segments([cells for cells, _ in basketweave_rows(n)])
    continental = back_segments([[(c, r) for c in range(n - 1, -1, -1)] for r in range(n)])  # right to left
    half_cross = back_segments([[(c, r) for c in range(n)] for r in range(n)])  # left to right

    panels = [('Basketweave', bw, 'woven: rows alternate'), ('Continental', continental, 'long slants'),
              ('Half cross', half_cross, 'short upright stitches')]
    for i, (title, segs, note) in enumerate(panels):
        ox, oy = 48 + i * (w + gap), 72
        b += canvas(ox, oy, n, n, s)
        for (x1, y1), (x2, y2) in segs:
            # Seen from the back, so mirror left to right.
            X = lambda x: ox + (n - x) * s
            b.append(line(X(x1), oy + y1 * s, X(x2), oy + y2 * s, WOOL_A, s * .26))
        b.append(text(ox + w / 2, 26, title, 16, weight=700))
        b.append(text(ox + w / 2, oy + n * s + 50, note, 13, fill=MUTED))
    return svg(96 + 3 * w + 2 * gap, 72 + n * s + 62, b, 'The back of the canvas for basketweave, continental and half cross')


# ---------- Fractionals on Aida ----------
def fractionals():
    S, pw, top = 110, 150, 40
    b = [f"<rect width='100%' height='100%' fill='#fff'/>"]
    F, A = RED, GREEN

    def block(ox, oy):
        g = [f"<rect x='{ox - 8}' y='{oy - 8}' width='{S + 16}' height='{S + 16}' rx='10' fill='{CANVAS}'/>",
             f"<rect x='{ox + 4}' y='{oy + 4}' width='{S - 8}' height='{S - 8}' rx='8' fill='#fffaf0' stroke='{THREAD}'/>"]
        for hx in (0, 1):
            for hy in (0, 1):
                g.append(f"<circle cx='{ox + hx * S}' cy='{oy + hy * S}' r='6' fill='{INK}'/>")
        return g

    def leg(ox, oy, a, c, col, w=11):
        return line(ox + a[0] * S, oy + a[1] * S, ox + c[0] * S, oy + c[1] * S, col, w)

    LL, UL, UR, LR, C = (0, 1), (0, 0), (1, 0), (1, 1), (.5, .5)
    panels = [
        ('Full cross', [(LL, UR, F), (LR, UL, F)], [((0, 0), (1, 0), (1, 1), (0, 1), F)], 'Two legs, hole to hole'),
        ('Half stitch', [(LL, UR, F)], 'half', 'One leg, corner to corner'),
        ('Quarter stitch', [(LL, C, F)], 'quarter', 'Corner to the center'),
        ('Three-quarter', [(LL, UR, F), (UL, C, F)], [((0, 0), (1, 0), (0, 1), F)], 'Half stitch + quarter leg'),
        ('Two colors', [(LL, UR, F), (UL, C, F), (LR, C, A)], [((0, 0), (1, 0), (0, 1), F), ((1, 0), (1, 1), (0, 1), A)], '¾ in one, ¼ in the other'),
    ]
    for i, (title, legs, chart, note) in enumerate(panels):
        ox, oy = 20 + i * pw + (pw - S) / 2 - 10, top + 12
        b.append(text(ox + S / 2, 26, title, 15, weight=700))
        b += block(ox, oy)
        for a, c, col in legs:
            b.append(leg(ox, oy, a, c, col))
        if any(C in (a, c) for a, c, _ in legs):
            b.append(f"<circle cx='{ox + S / 2}' cy='{oy + S / 2}' r='4' fill='#fff' stroke='{INK}' stroke-width='1.5'/>")
        b.append(text(ox + S / 2, oy + S + 30, note, 12, fill=MUTED))
        # How the chart shows it.
        cs, cx, cy = 40, ox + S / 2 - 20, oy + S + 52
        b.append(f"<rect x='{cx}' y='{cy}' width='{cs}' height='{cs}' fill='#fff' stroke='#c9c3cf'/>")
        if chart == 'half':
            b.append(line(cx + 4, cy + cs - 4, cx + cs - 4, cy + 4, F, 4))
        elif chart == 'quarter':
            b.append(f"<rect x='{cx + 3}' y='{cy + cs / 2 + 1}' width='{cs / 2 - 4}' height='{cs / 2 - 4}' fill='{F}'/>")
        else:
            for *pts, col in chart:
                b.append(f"<polygon points='{' '.join(f'{cx + x * cs},{cy + y * cs}' for x, y in pts)}' fill='{col}'/>")
        b.append(f"<rect x='{cx}' y='{cy}' width='{cs}' height='{cs}' fill='none' stroke='#9d97a3'/>")
    y = top + 12 + S + 52 + 40 + 26
    b.append(text(20, y, 'Top: on the Aida block. Black dots are the holes; a white dot is the center, where there is no hole and the needle pierces the fabric.', 12, 'start', fill=MUTED))
    b.append(text(20, y + 18, 'Below: how the chart shows it.', 12, 'start', fill=MUTED))
    return svg(20 + 5 * pw + 10, y + 30, b, 'Full, half, quarter and three-quarter cross stitches on an Aida block, and how a chart shows each')


for name, fn in [('chart-anatomy', chart), ('basketweave-order', basketweave), ('tent-backs', backs), ('fractional-stitches', fractionals)]:
    with open(os.path.join(OUT, name + '.svg'), 'w') as f:
        f.write(fn())
    print('wrote', name)
