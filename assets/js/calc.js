// Thread and canvas-size calculators. The math matches the Bodkin app's shopping list
// (Materials.swift and StitchSession.capacity in needlepoint-ios); keep them in step.
(function () {
  var MARGIN = 2;        // inches of bare canvas or Aida on every side
  var ALLOWANCE = 1.15;  // 15% extra for tails
  var MAX_HOOP = 12;

  // Tent stitches one 18-inch strand covers.
  function capacity(craft, mesh) {
    if (craft === 'cross') return mesh <= 14 ? 80 : mesh <= 16 ? 90 : 100;
    return mesh <= 10 ? 45 : mesh <= 14 ? 60 : 80;
  }

  // yardsPerSkein is one strand; strands(mesh, craft) is the usual number to stitch with.
  var THREADS = {
    tapestry: { name: 'Appleton tapestry wool', unit: 'skein', yardsPerSkein: 10.9, strands: function () { return 1; } },
    crewel: { name: 'Appleton crewel wool', unit: 'skein', yardsPerSkein: 27.3, strands: function (m) { return m <= 10 ? 4 : m <= 14 ? 3 : 2; } },
    persian: { name: 'Persian wool (Paternayan numbers)', unit: '8 yd card', yardsPerSkein: 8 * 3, strands: function (m) { return m <= 10 ? 3 : m <= 14 ? 2 : 1; } },
    pearl3: { name: 'DMC pearl cotton #3', unit: 'skein', yardsPerSkein: 16.4, strands: function (m) { return m <= 10 ? 2 : 1; } },
    pearl5: { name: 'DMC pearl cotton #5', unit: 'skein', yardsPerSkein: 27.3, strands: function () { return 1; } },
    floss: { name: 'DMC stranded floss', unit: 'skein', yardsPerSkein: 8.7 * 6, strands: function (m, craft) {
      if (craft === 'cross') return m <= 11 ? 3 : m <= 20 ? 2 : 1;
      return m <= 10 ? 12 : m <= 14 ? 8 : 6;
    } }
  };

  var STITCHES = { tent: 1, cross: 2, half: 1 };

  function recommendedThread(craft, mesh) {
    if (craft === 'cross') return 'floss';
    return mesh <= 12 ? 'tapestry' : mesh <= 18 ? 'crewel' : 'pearl5';
  }

  function thread(o) {
    var t = THREADS[o.thread];
    var strands = o.strands || t.strands(o.mesh, o.craft);
    var raw = o.stitches * STITCHES[o.stitch] * (0.5 / capacity(o.craft, o.mesh)) * ALLOWANCE;
    var yards = Math.ceil(raw * 2) / 2;
    return {
      yards: yards,
      metres: yards * 0.9144,
      strands: strands,
      skeins: o.stitches > 0 ? Math.max(1, Math.ceil(yards * strands / t.yardsPerSkein)) : 0
    };
  }

  function needleSize(craft, mesh) {
    if (craft === 'cross') return mesh <= 11 ? 22 : mesh <= 14 ? 24 : mesh <= 18 ? 26 : 28;
    return mesh <= 10 ? 18 : mesh <= 14 ? 20 : 22;
  }

  function size(o) {
    var w = o.across / o.mesh, h = o.down / o.mesh;
    var cutW = Math.ceil(w) + 2 * MARGIN, cutH = Math.ceil(h) + 2 * MARGIN;
    var hoop = Math.ceil(Math.max(w, h)) + 2;
    return {
      width: w, height: h, cutWidth: cutW, cutHeight: cutH,
      needle: needleSize(o.craft, o.mesh),
      frame: o.craft === 'cross'
        ? (hoop > MAX_HOOP ? 'An 8–10 in hoop moved as you work, a Q-Snap, or a scroll frame' : 'A ' + hoop + ' in embroidery hoop or larger')
        : 'Stretcher bars: two ' + cutW + ' in and two ' + cutH + ' in'
    };
  }

  var api = { capacity: capacity, thread: thread, size: size, needleSize: needleSize, recommendedThread: recommendedThread, THREADS: THREADS };
  if (typeof module !== 'undefined') { module.exports = api; return; }

  // Page wiring.
  function $(id) { return document.getElementById(id); }
  function num(id) { return parseFloat($(id).value) || 0; }
  function fmt(x, d) { return (Math.round(x * Math.pow(10, d)) / Math.pow(10, d)).toString(); }
  function counts(craft) { return craft === 'cross' ? [11, 14, 16, 18, 20] : [10, 12, 13, 14, 18]; }
  function fillMesh(sel, craft, keep) {
    var list = counts(craft);
    sel.innerHTML = list.map(function (m) {
      return '<option value="' + m + '">' + m + (craft === 'cross' ? ' count Aida' : ' mesh') + '</option>';
    }).join('');
    sel.value = list.indexOf(keep) >= 0 ? keep : (craft === 'cross' ? 14 : 13);
  }

  var tf = $('thread-calc');
  if (tf) {
    var lastAuto = null;
    function syncThread(craftChanged) {
      var craft = $('t-craft').value;
      if (craftChanged) {
        fillMesh($('t-mesh'), craft, +$('t-mesh').value);
        $('t-stitch').innerHTML = craft === 'cross'
          ? '<option value="cross">Full cross</option><option value="half">Half stitch</option>'
          : '<option value="tent">Tent (basketweave or continental)</option>';
        var keys = craft === 'cross' ? ['floss'] : ['tapestry', 'crewel', 'persian', 'pearl3', 'pearl5', 'floss'];
        $('t-thread').innerHTML = keys.map(function (k) { return '<option value="' + k + '">' + THREADS[k].name + '</option>'; }).join('');
        $('t-thread').value = recommendedThread(craft, +$('t-mesh').value);
      }
      var mesh = +$('t-mesh').value, key = $('t-thread').value;
      var auto = THREADS[key].strands(mesh, craft);
      // Follow the usual strands until the stitcher types their own.
      if (craftChanged || $('t-strands').value === '' || +$('t-strands').value === lastAuto) $('t-strands').value = auto;
      lastAuto = auto;
      var r = thread({ craft: craft, mesh: mesh, thread: key, stitch: $('t-stitch').value, stitches: num('t-stitches'), strands: num('t-strands') });
      var unit = THREADS[key].unit;
      $('t-out').innerHTML = '<strong>' + r.yards + ' yd</strong> (' + fmt(r.metres, 1) + ' m) of thread, ' + r.strands + (r.strands === 1 ? ' strand' : ' strands') +
        '<br><strong>' + r.skeins + '</strong> ' + unit + (r.skeins === 1 ? '' : 's') + ' of ' + THREADS[key].name;
    }
    $('t-craft').addEventListener('change', function () { syncThread(true); });
    ['t-mesh', 't-thread', 't-stitch', 't-stitches', 't-strands'].forEach(function (id) {
      $(id).addEventListener('input', function () { syncThread(false); });
    });
    syncThread(true);
  }

  var sf = $('size-calc');
  if (sf) {
    function syncSize(craftChanged) {
      var craft = $('s-craft').value;
      if (craftChanged) fillMesh($('s-mesh'), craft, +$('s-mesh').value);
      var mesh = +$('s-mesh').value, across = num('s-across'), down = num('s-down');
      var r = size({ craft: craft, mesh: mesh, across: across, down: down });
      var fabric = craft === 'cross' ? 'Aida' : 'canvas';
      var t = THREADS[recommendedThread(craft, mesh)];
      $('s-out').innerHTML =
        'Finished design: <strong>' + fmt(r.width, 1) + ' × ' + fmt(r.height, 1) + ' in</strong> (' + fmt(r.width * 2.54, 1) + ' × ' + fmt(r.height * 2.54, 1) + ' cm)' +
        '<br>Cut your ' + fabric + ': <strong>' + r.cutWidth + ' × ' + r.cutHeight + ' in</strong> (' + MARGIN + ' in margin all round)' +
        '<br>Needle: size ' + r.needle + ' tapestry needle' +
        '<br>Thread: ' + t.name + ', ' + t.strands(mesh, craft) + (t.strands(mesh, craft) === 1 ? ' strand' : ' strands') +
        '<br>' + r.frame;
      $('s-table').innerHTML = '<tr><th>' + (craft === 'cross' ? 'Aida count' : 'Mesh') + '</th><th>Design</th><th>Cut ' + fabric + '</th></tr>' +
        counts(craft).map(function (m) {
          var x = size({ craft: craft, mesh: m, across: across, down: down });
          return '<tr><td>' + m + '</td><td>' + fmt(x.width, 1) + ' × ' + fmt(x.height, 1) + ' in</td><td>' + x.cutWidth + ' × ' + x.cutHeight + ' in</td></tr>';
        }).join('');
    }
    $('s-craft').addEventListener('change', function () { syncSize(true); });
    ['s-mesh', 's-across', 's-down'].forEach(function (id) { $(id).addEventListener('input', function () { syncSize(false); }); });
    syncSize(true);
  }
})();
