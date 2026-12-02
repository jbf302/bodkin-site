---
layout: page
title: Needlepoint Canvas and Cross-Stitch Aida Size Calculator
permalink: /tools/canvas-size-calculator/
description: How big will your design be? Enter its stitch count to get the finished size in inches and centimetres on every common mesh and Aida count, the canvas or fabric to cut, the needle size and the hoop or stretcher bars.
---
Charts give their size in **stitches**. How big that is in inches depends on your canvas mesh or Aida count: the number of stitches per inch. Enter the stitch count and pick your fabric.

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
<p class="note">The cut size adds 2 inches of bare canvas or Aida on every side, for blocking, framing or finishing, rounded up to the whole inch.</p>
</form>
<noscript><p>The calculator needs JavaScript. The rule is simple: stitches ÷ count = inches.</p></noscript>

## The rule

**Stitches ÷ mesh (or Aida count) = inches.** 112 stitches on 14 count Aida is 8 inches; the same chart on 18 count is just over 6. Then add a margin: 2 inches on every side is a safe minimum, 3 if it's going to a framer.

To make a design bigger or smaller without changing the chart, change the count. Coarser canvas (10 or 12 mesh) stitches up larger and faster; finer (18 mesh, or 16 and 18 count Aida) gives a smaller piece with more detail.

New to the terms? See [what mesh and Aida count mean]({{ '/learn/what-is-mesh-and-aida-count/' | relative_url }}).

## Needle sizes

Tapestry needles have a blunt tip that slips between threads. The higher the number, the finer the needle.

<table class="ref">
<tr><th>Needlepoint</th><th>Needle</th><th>Cross-stitch</th><th>Needle</th></tr>
<tr><td>10 mesh</td><td>18</td><td>11 count</td><td>22</td></tr>
<tr><td>12–14 mesh</td><td>20</td><td>14 count</td><td>24</td></tr>
<tr><td>18 mesh</td><td>22</td><td>16–18 count</td><td>26</td></tr>
<tr><td></td><td></td><td>20 count and finer</td><td>28</td></tr>
</table>

## Frames

- **Needlepoint canvas** goes on **stretcher bars**: one pair the width of your cut canvas and one pair its height, tacked all round. It keeps the canvas square while you work.
- **Aida** goes in an **embroidery hoop** a couple of inches bigger than the design. Hand hoops stop at about 12 inches; for bigger pieces, move a smaller hoop as you work, or use a Q-Snap or scroll frame.

## Which thread?

On 10 and 12 mesh, **Appleton tapestry wool** (one strand) covers well. On 13 to 18 mesh, **Appleton crewel wool** in 2 to 4 strands, or **Persian wool**. Finer than 18, **DMC pearl cotton #5**. Cross-stitch is usually **DMC floss**, 2 strands on 14 count. The [thread calculator]({{ '/tools/thread-calculator/' | relative_url }}) works out how much.

## Do it in the app

In [Bodkin]({{ '/' | relative_url }}), pick a mesh or Aida count for any design or [photo]({{ '/photo-to-needlepoint/' | relative_url }}) and the finished size updates as you go. **Stitch It for Real** gives you the canvas or Aida to cut, the needle, the stretcher bars or hoop, and every thread.

{% include get-app.html %}

<script src="{{ '/assets/js/calc.js' | relative_url }}"></script>
