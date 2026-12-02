---
layout: page
title: Free Cross-Stitch and Needlepoint Patterns
permalink: /free-patterns/
description: Free printable cross-stitch and needlepoint patterns, from a strawberry and a heart to a gingerbread man and a snowman. PDF charts with a symbol key, DMC thread numbers and stitch counts.
---
<p class="lede">Small, cheerful designs to stitch this weekend. Each is a free PDF: a color preview, a key with DMC thread numbers and stitch counts, and a symbol chart with a 10 × 10 grid and center arrows.</p>

Every pattern works for both crafts. Stitch each square as a **full cross on Aida** for cross-stitch, or as a **tent stitch on canvas** for needlepoint.

<div class="patterns">
{% for p in site.data.patterns %}
<figure class="pattern">
<a href="{{ '/assets/patterns/' | append: p.id | append: '.pdf' | relative_url }}"><img src="{{ '/assets/img/patterns/' | append: p.id | append: '.svg' | relative_url }}" alt="{{ p.name }} pattern preview" loading="lazy"></a>
<figcaption><strong>{{ p.name }}</strong><span>{{ p.blurb }}</span><span class="meta">{{ p.width }} × {{ p.height }} stitches · {{ p.colors }} colors · {{ p.width | divided_by: 14.0 | round: 1 }} × {{ p.height | divided_by: 14.0 | round: 1 }} in on 14 count</span><a class="dl" href="{{ '/assets/patterns/' | append: p.id | append: '.pdf' | relative_url }}" download>Download PDF</a></figcaption>
</figure>
{% endfor %}
</div>

## What you'll need

- **Cross-stitch:** a piece of 14 count Aida 4 inches bigger than the design each way, a size 24 tapestry needle, a hoop, and one skein of DMC stranded floss in each color on the key. Stitch with 2 strands.
- **Needlepoint:** 13 mesh canvas with the same 2 inch margin all round, a size 20 tapestry needle, stretcher bars, and wool or pearl cotton. The key lists stitches per color, so the [thread calculator]({{ '/tools/thread-calculator/' | relative_url }}) can tell you how many skeins.

The [size calculator]({{ '/tools/canvas-size-calculator/' | relative_url }}) works out the size on other counts. New to charts? Read [how to read a cross-stitch chart]({{ '/learn/how-to-read-a-cross-stitch-chart/' | relative_url }}).

## Try it on screen first

All of these are in [Bodkin]({{ '/' | relative_url }}), free, with plenty more. Stitch one on your iPhone or iPad to see how it goes, then use **Stitch It for Real** for a shopping list in the wool or floss you choose. With **Mode → Track My Stitching** you can mark off the squares as you stitch the real thing.

The patterns are free for personal use. Stitch them, give them as gifts, share the link. Please don't sell the charts or post the PDFs elsewhere.

{% include get-app.html %}
