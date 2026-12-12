---
layout: page
title: Needlepoint Canvas and Cross-Stitch Aida Size Calculator
permalink: /tools/canvas-size-calculator/
description: How big will your design be? Enter its stitch count to get the finished size in inches and centimetres on every common mesh and Aida count, the canvas or fabric to cut, the needle size and the hoop or stretcher bars.
---
Patterns give their size in **stitches**, which doesn't tell you whether you're making a coaster or a pillow until you pick your fabric. Enter your stitch count and choose your mesh or Aida count to see the finished size, how much fabric to cut, and what needle and frame to grab.

<form class="calc" id="size-calc" onsubmit="return false">
<div class="row">
<div><label for="s-craft">Craft</label><select id="s-craft"><option value="needlepoint">Needlepoint</option><option value="cross">Cross-stitch</option></select></div>
<div><label for="s-mesh">Mesh or Aida count</label><select id="s-mesh"></select></div>
</div>
<div class="row">
<div><label for="s-across">Stitches across</label><input id="s-across" type="number" min="1" step="1" value="112" inputmode="numeric"></div>
<div><label for="s-down">Stitches down</label><input id="s-down" type="number" min="1" step="1" value="84" inputmode="numeric"></div>
</div>
<output id="s-out" for="s-craft s-mesh s-across s-down" aria-live="polite"></output>
<table class="ref" id="s-table"></table>
<p class="note">The cut size adds 2 inches of bare canvas or Aida on every side for blocking, framing, or finishing, rounded up to the whole inch.</p>
</form>
<noscript><p>The calculator needs JavaScript. The rule is simple: stitches ÷ count = inches.</p></noscript>

## The rule

**Stitches ÷ mesh (or Aida count) = inches.** A 112-stitch-wide chart finishes at 8 inches on 14 count Aida, or just over 6 inches on 18 count. Then add your margin: 2 inches on all four sides is a safe minimum, and 3 inches makes your framer's life much happier.

Want to scale a design up or down without redrawing a single stitch? Just switch fabric counts. Coarser canvas (10 or 12 mesh) works up bigger and faster; finer counts (18 mesh, or 16 and 18 count Aida) shrink the footprint and sharpen the detail.

New to the lingo? Read [what mesh and Aida count mean]({{ '/learn/what-is-mesh-and-aida-count/' | relative_url }}).

## Needle sizes

Tapestry needles have a blunt tip that glides between threads instead of splitting them. Higher number = finer needle.

<div class="table-wrap">
<table class="ref">
<tr><th>Needlepoint</th><th>Needle</th><th>Cross-stitch</th><th>Needle</th></tr>
<tr><td>10 mesh</td><td>18</td><td>11 count</td><td>22</td></tr>
<tr><td>12–14 mesh</td><td>20</td><td>14 count</td><td>24</td></tr>
<tr><td>18 mesh</td><td>22</td><td>16–18 count</td><td>26</td></tr>
<tr><td></td><td></td><td>20 count and finer</td><td>28</td></tr>
</table>
</div>

## Frames &amp; hoops

- **Needlepoint canvas** belongs on **stretcher bars**: one pair matching your cut canvas width and one matching its height, tacked all around with brass tacks. They keep the canvas drum-tight and save you hours of blocking later (avoid hoops on needlepoint canvas, which can crease the stiff sizing).
- **Aida** goes in an **embroidery hoop** a couple of inches wider than your design. Hand hoops top out around 12 inches; for larger pieces, move an 8–10 inch hoop as you stitch, or switch to a Q-Snap or scroll frame.

## Which thread fits your mesh?

- **10 and 12 mesh:** Appleton tapestry wool (1 strand) covers comfortably, or Persian wool (3 plies).
- **13 and 14 mesh:** Appleton crewel wool (3 strands), Persian wool (2–3 plies), Appleton tapestry wool (1 strand), or **DMC pearl cotton #3** (1 strand).
- **18 mesh:** Appleton crewel wool (2 strands), Persian wool (1–2 plies), **DMC pearl cotton #5** (1 strand), silk, or 4–6 strands of DMC floss.
- **Finer than 18 mesh** (like 24 mesh congress cloth): **DMC pearl cotton #8 or #12**, or 2–3 strands of floss.
- **Cross-stitch:** DMC stranded floss—usually 2 strands on 14 to 18 count Aida.

Ready to figure out how many skeins? Try the [thread calculator]({{ '/tools/thread-calculator/' | relative_url }}).

## Or skip the math in Bodkin

In [Bodkin]({{ '/' | relative_url }}), change the mesh or Aida count on any design or [photo]({{ '/photo-to-needlepoint/' | relative_url }}) and watch the finished size update live. **Stitch It for Real** gives you the exact cut size, tapestry needle, stretcher bars or hoop, and every thread to buy.

{% include get-app.html %}

<script src="{{ '/assets/js/calc.js' | relative_url }}"></script>
