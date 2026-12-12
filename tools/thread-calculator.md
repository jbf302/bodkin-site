---
layout: page
title: Needlepoint and Cross-Stitch Thread Calculator
permalink: /tools/thread-calculator/
description: How much yarn or floss do you need? Enter your stitch count and mesh or Aida count to get yards, metres and skeins of Appleton wool, Persian wool, DMC pearl cotton or DMC floss.
---
Nothing stalls a project quite like running out of your background color ten rows from the finish—and discovering the dye lot is gone. Enter a color's stitch count (for a solid background, stitches across × stitches down), pick your fabric and thread, and this calculator tells you how many yards and skeins to buy.

<form class="calc" id="thread-calc" onsubmit="return false">
<div class="row">
<div><label for="t-craft">Craft</label><select id="t-craft"><option value="needlepoint">Needlepoint</option><option value="cross">Cross-stitch</option></select></div>
<div><label for="t-mesh">Mesh or Aida count</label><select id="t-mesh"></select></div>
</div>
<div class="row">
<div><label for="t-stitches">Number of stitches</label><input id="t-stitches" type="number" min="0" step="1" value="1000" inputmode="numeric"></div>
<div><label for="t-stitch">Stitch</label><select id="t-stitch"></select></div>
</div>
<div class="row">
<div><label for="t-thread">Thread</label><select id="t-thread"></select></div>
<div><label for="t-strands">Strands</label><input id="t-strands" type="number" min="1" max="12" step="1" inputmode="numeric"></div>
</div>
<output id="t-out" for="t-craft t-mesh t-stitches t-stitch t-thread t-strands" aria-live="polite"></output>
<p class="note">Includes 15% extra for starting and ending tails, rounded up to the half yard. Strands auto-fill with the usual number for your mesh—adjust them if you like plumper or lighter coverage. Every stitcher's tension is different, so grab an extra skein of your background color and buy it all from the same dye lot.</p>
</form>
<noscript><p>The calculator needs JavaScript. The tables below work without it.</p></noscript>

## How the math works

Stitchers usually cut threads about **18 inches** long—longer and the fibers fuzz up from pulling through the canvas over and over. How far one 18-inch length stretches depends on your mesh or count:

<table class="ref">
<tr><th>Needlepoint mesh</th><th>Tent stitches per 18 in length</th></tr>
<tr><td>10 and coarser</td><td>about 45</td></tr>
<tr><td>12 to 14</td><td>about 60</td></tr>
<tr><td>18 and finer</td><td>about 80</td></tr>
</table>

<table class="ref">
<tr><th>Aida count</th><th>Full crosses per 18 in length</th></tr>
<tr><td>11 and 14</td><td>about 40</td></tr>
<tr><td>16</td><td>about 45</td></tr>
<tr><td>18 and finer</td><td>about 50</td></tr>
</table>

A full cross takes roughly twice the thread of a half stitch.

## Skein lengths

<table class="ref">
<tr><th>Thread</th><th>Length</th></tr>
<tr><td>Appleton tapestry wool</td><td>10 m (about 11 yd) skein; 55 m hank</td></tr>
<tr><td>Appleton crewel wool</td><td>25 m (about 27 yd) skein; 180 m hank</td></tr>
<tr><td>Persian wool (Paternayan numbers)</td><td>8 yd card of 3-ply yarn (24 yd of single plies); also sold by the strand and in hanks</td></tr>
<tr><td>DMC pearl cotton #3</td><td>15 m (about 16 yd) skein</td></tr>
<tr><td>DMC pearl cotton #5</td><td>25 m (about 27 yd) skein</td></tr>
<tr><td>DMC stranded floss</td><td>8 m (about 8.7 yd) of six strands</td></tr>
</table>

## Usual strands for your mesh

<div class="table-wrap">
<table class="ref">
<tr><th>Thread</th><th>10 mesh</th><th>12–14 mesh</th><th>18 mesh</th></tr>
<tr><td>Appleton tapestry wool</td><td>1</td><td>1</td><td>too thick</td></tr>
<tr><td>Appleton crewel wool</td><td>4</td><td>3</td><td>2</td></tr>
<tr><td>Persian wool (plies)</td><td>3</td><td>2 (or 3 for plush coverage)</td><td>1 (or 2 for plush coverage)</td></tr>
<tr><td>DMC pearl cotton</td><td>#3, 2 strands</td><td>#3, 1 strand</td><td>#5, 1 strand</td></tr>
<tr><td>DMC stranded floss</td><td>12*</td><td>8*</td><td>6</td></tr>
</table>
</div>

*\*You can stitch coarse needlepoint canvas with 8–12 strands of stranded floss, though most stitchers reach for wool or #3 pearl cotton so they're not wrangling a thick bundle of strands.*

For cross-stitch in DMC floss: **3 strands** on 11 count, **2 strands** on 14 to 18 count (and 20 count), and **1 strand** on fine linen or evenweave stitched over one. Backstitch is almost always 1 strand. More in [how many strands of floss]({{ '/learn/how-many-strands-of-floss-for-cross-stitch/' | relative_url }}).

## Or let Bodkin do the counting

[Bodkin]({{ '/' | relative_url }}) counts every stitch in every color for you. **Stitch It for Real** builds a shopping list with thread numbers, skein counts, canvas or Aida, needle, and frame using this exact math—and skips anything you've already checked off in **My Stash**.

Also see the [canvas and Aida size calculator]({{ '/tools/canvas-size-calculator/' | relative_url }}).

{% include get-app.html %}

<script src="{{ '/assets/js/calc.js' | relative_url }}"></script>
