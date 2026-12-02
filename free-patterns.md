---
layout: page
title: Free Cross-Stitch and Needlepoint Patterns
permalink: /free-patterns/
description: Free printable cross-stitch and needlepoint patterns, from a strawberry and a heart to a gingerbread man and a snowman. PDF charts with a symbol key, DMC thread numbers and stitch counts.
---
<p class="lede">Small, cheerful designs you can actually finish in a weekend. Each free PDF comes with a color preview, a thread key with DMC numbers and stitch counts, and a crisp symbol chart with a 10 × 10 grid and center arrows.</p>

Every design pulls double duty: work each square as a **full cross on Aida** for cross-stitch, or a **tent stitch on mono canvas** for needlepoint.

<div class="patterns">
{% for p in site.data.patterns %}
<figure class="pattern">
<a href="{{ '/assets/patterns/' | append: p.id | append: '.pdf' | relative_url }}"><img src="{{ '/assets/img/patterns/' | append: p.id | append: '.svg' | relative_url }}" alt="{{ p.name }} pattern preview" loading="lazy"></a>
<figcaption><strong>{{ p.name }}</strong><span>{{ p.blurb }}</span><span class="meta">{{ p.width }} × {{ p.height }} stitches · {{ p.colors }} colors · {{ p.width | divided_by: 14.0 | round: 1 }} × {{ p.height | divided_by: 14.0 | round: 1 }} in on 14 count</span><a class="dl" href="{{ '/assets/patterns/' | append: p.id | append: '.pdf' | relative_url }}" download>Download PDF</a></figcaption>
</figure>
{% endfor %}
</div>

## What you'll need

- **Cross-stitch:** 14 count Aida with a 2-inch margin on all four sides (so 4 inches bigger than the design in both width and height), a size 24 tapestry needle, a hoop, and one skein of DMC stranded floss for each color on the key. Stitch with 2 strands.
- **Needlepoint:** 13 mesh mono canvas with that same 2-inch margin all around, a size 20 tapestry needle, stretcher bars, and wool or #3 pearl cotton. Every key lists exact stitch counts per color, so the [thread calculator]({{ '/tools/thread-calculator/' | relative_url }}) can tell you how many skeins to grab.

Want to stitch one bigger or smaller? The [size calculator]({{ '/tools/canvas-size-calculator/' | relative_url }}) shows the finished size on every common count. First time reading a chart? Start with [how to read a cross-stitch chart]({{ '/learn/how-to-read-a-cross-stitch-chart/' | relative_url }}).

## Try it on screen first

Every pattern here is built right into [Bodkin]({{ '/' | relative_url }}) for free, alongside plenty more. Test-stitch one on your iPhone or iPad, then tap **Stitch It for Real** for a shopping list in your favorite wool or floss—or switch to **Mode → Track My Stitching** to check off squares as you stitch the real thing.

These patterns are free for personal use: stitch them, gift them, share the link. Just please don't sell the charts or repost the PDFs elsewhere.

{% include get-app.html %}
