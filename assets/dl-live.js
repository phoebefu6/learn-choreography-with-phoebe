/* dl-live.js - the Phrase Lab for learn-choreography-with-phoebe (session 5)
 *
 * WHAT IS EXACT: counting. Six dancers, four phrases of eight counts, two move cards in each phrase, four counts a
 * card. A canon makes each dancer start `offset` counts after the one before, so a phrase of 8 needs
 * 8 + offset x 5 counts, and the dance waits for the next whole eight before it goes on.
 * WHAT IS A CHOICE MADE FOR THE LAB: eight cards, four counts a card, six dancers, waiting for the next eight, and
 * calling a count "together" only when all six show the same thing: same move, same moment, same side, same height.
 * It never says whether a dance is good.
 *
 * phrase = { cards: [1..8 or 0 = hold, same], rev, mir, low, canon, cut }
 */
(function (root) {
  "use strict";
  var N = 6, MOVE = 4, PH = 8;
  var CARDS = ["Hold", "Reach", "Open", "Sway", "Point", "Sink", "Kick", "Shrug", "Star"];
  function ph(a, b, o) { var p = { cards: [a, b], rev: false, mir: false, low: false, canon: false, cut: false }; Object.keys(o || {}).forEach(function (k) { p[k] = o[k]; }); return p; }
  function canon(p) { p.canon = true; return p; }
  var RUNGS = [
    { name: "1 Eight new moves", offset: 1, ph: [ph(1, 2), ph(3, 4), ph(5, 6), ph(7, 8)], note: "Every card once and nothing twice. It is generous, and it gives the audience nothing to recognise." },
    { name: "2 Bring it back", offset: 1, ph: [ph(1, 2), ph(3, 4), ph(1, 2), ph(1, 2)], note: "Phrase 1 is now the motif. It opens the dance, and it comes back twice." },
    { name: "3 Canon everywhere", offset: 1, ph: [canon(ph(1, 2)), canon(ph(3, 4)), canon(ph(1, 2)), canon(ph(1, 2))], note: "The same moves, but every dancer starts one count after the one before, in every phrase. The dance doubles in length." },
    { name: "4 One canon, then together", offset: 1, ph: [ph(1, 2), ph(3, 4), canon(ph(1, 2)), ph(1, 2)], note: "One canon, in phrase 3 only. Then all six land phrase 4 together." },
    { name: "5 Add stillness", offset: 1, ph: [ph(1, 2), ph(3, 0), canon(ph(1, 2)), ph(1, 2)], note: "The second card in phrase 2 becomes a hold. Four counts of nothing, just before the canon." }
  ];
  function copy(list) { return list.map(function (p) { return ph(p.cards[0], p.cards[1], p); }).map(function (p, i) { p.cards = list[i].cards.slice(); return p; }); }
  function span(offset) { return PH + offset * (N - 1); }
  /* grid[dancer][count] = { mv, card, f, rev, mir, low, end } ; a still cell keeps the shape it stopped in */
  function build(list, offset) {
    var grid = [], d, phrases = [], at = 0;
    for (d = 0; d < N; d++) grid.push([]);
    var last = []; for (d = 0; d < N; d++) last.push({ mv: false, card: 0, end: "b", mir: false, low: false });
    list.forEach(function (p, pi) {
      if (p.cut) return;
      var o = p.canon ? offset : 0, len = Math.ceil(span(o) / PH) * PH, cards = p.rev ? p.cards.slice().reverse() : p.cards;
      for (var t = 0; t < len; t++) for (d = 0; d < N; d++) {
        var lt = t - d * o, card = lt >= 0 && lt < PH ? cards[Math.floor(lt / MOVE)] : 0;
        if (card) {
          var m = p.mir && d >= N / 2;
          grid[d].push({ mv: true, card: card, f: lt % MOVE, rev: p.rev, mir: m, low: p.low, from: lt % MOVE ? grid[d][grid[d].length - 1].from : last[d] });
          if (lt % MOVE === MOVE - 1) last[d] = { mv: false, card: card, end: p.rev ? "a" : "b", mir: m, low: p.low };
        } else grid[d].push(last[d]);
      }
      phrases.push({ i: pi, at: at, len: len, used: span(o) }); at += len;
    });
    return { grid: grid, total: at, phrases: phrases };
  }
  function key(c) { return (c.mv ? "m" + c.f + (c.rev ? "r" : "") : "s" + (c.card ? c.end : "")) + c.card + (c.mir ? "/" : "") + (c.low ? "_" : ""); }
  function same(p, q) { return p.cards[0] === q.cards[0] && p.cards[1] === q.cards[1]; }
  function flags(p) { return [p.rev, p.mir, p.low, p.canon].join(); }
  function run(list, offset) {
    var b = build(list, offset), T = b.total, tog = [], moving = [], t, best = 0, cur = 0, seen = {}, live = list.filter(function (p) { return !p.cut; });
    for (t = 0; t < T; t++) {
      var k = b.grid.map(function (g) { return key(g[t]); });
      tog.push(k.every(function (x) { return x === k[0]; }));
      moving.push(b.grid.some(function (g) { return g[t].mv; }));
      cur = moving[t] ? cur + 1 : 0; best = Math.max(best, cur);
    }
    live.forEach(function (p) { p.cards.forEach(function (c) { if (c) seen[c] = 1; }); });
    var first = live[0], exact = 0, changed = 0;
    if (first.cards[0] || first.cards[1]) live.slice(1).forEach(function (p) { if (same(p, first)) { if (flags(p) === flags(first)) exact++; else changed++; } });
    var together = tog.filter(Boolean).length;
    return { grid: b.grid, phrases: b.phrases, total: T, together: together, share: Math.floor(100 * together / T + .5), tog: tog, moving: moving, learn: Object.keys(seen).length, exact: exact, changed: changed, longest: best, still: moving.filter(function (m) { return !m; }).length };
  }
  /* the whole dance backwards: last phrase first, each phrase reversed */
  function backwards(list) { return copy(list).reverse().map(function (p) { p.rev = !p.rev; return p; }); }
  /* on how many counts is dancer 1 on the same card as before? Holds are left out. */
  function overlap(a, b) { var n = 0; a.grid[0].forEach(function (c, t) { if (c.mv && b.grid[0][t].mv && b.grid[0][t].card === c.card) n++; }); return n; }
  function secs(counts, bpm) { return Math.round(counts * 600 / bpm) / 10; }
  var DL = { N: N, cards: CARDS, rungs: RUNGS, phrase: ph, copy: copy, span: span, build: build, run: run, backwards: backwards, overlap: overlap, secs: secs, key: key };
  root.DL = DL;
  if (typeof module !== "undefined") module.exports = DL;

  /* ---------- widget ---------- */
  if (typeof document === "undefined") return;
  var Rig = root.DanceRig;
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }
  function btn(c, x, f) { var b = el("button", c, x); b.type = "button"; b.addEventListener("click", f); return b; }
  var SINK = 15;
  function shape(card, end, low) {
    var p = Rig.poses[card ? "m" + card + end : "stand"];
    if (!low) return p;
    var q = {}, dy = Math.min(SINK, 122 - p.hip[1]); Object.keys(p).forEach(function (k) { q[k] = p[k]; });
    q.hip = [p.hip[0], p.hip[1] + dy]; q.hands = p.hands.map(function (h) { return [h[0], h[1] + dy]; });
    return q;
  }
  function ease(u) { return u * u * (3 - 2 * u); }
  function poseAt(c, frac) {
    if (!c.mv) return shape(c.card, c.end, c.low);
    var u = c.f + frac, a = shape(c.card, c.rev ? "b" : "a", c.low), b = shape(c.card, c.rev ? "a" : "b", c.low), s = c.from;
    if (u < 1) return Rig.mix(shape(s.card, s.end, s.low), a, ease(u));
    if (u < 2) return a;
    return u < 3 ? Rig.mix(a, b, ease(u - 2)) : b;
  }
  function man(c, frac) { return '<g' + (c.mir ? ' transform="translate(120 0) scale(-1 1)"' : "") + ">" + Rig.svg(poseAt(c, frac)) + "</g>"; }

  function mount(host) {
    var st = { rung: 0, ph: copy(RUNGS[0].ph), offset: 1, bpm: 128, sound: true, back: false }, res, h = null;
    host.innerHTML = "";
    var bar = el("div", "dl-bar"); host.appendChild(bar);
    RUNGS.forEach(function (r, i) { bar.appendChild(btn("dl-rung", r.name, function () { DL.setRung(i); })); });
    var note = el("p", "dl-note"); host.appendChild(note);
    var stage = el("div", "dl-stage dl-six"); host.appendChild(stage);
    var s = '<svg viewBox="0 0 644 190" role="img" aria-label="Six dancers in a row performing the phrase"><path class="dl-floor" d="M8 164 H636"/>', i;
    for (i = 0; i < N; i++) s += '<g class="dl-man' + (i % 2 ? " dr-alt" : "") + '" transform="translate(' + (2 + 104 * i) + ' 12)"></g><text class="dl-num" x="' + (62 + 104 * i) + '" y="183" text-anchor="middle">' + (i + 1) + "</text>";
    stage.innerHTML = s + "</svg>";
    var men = stage.querySelectorAll(".dl-man");
    var ctl = el("div", "dl-ctl"), play = btn("dl-play", "▶ Play", function () { if (h) h.stop(); else go(); }), count = el("div", "dl-count");
    for (i = 1; i <= 8; i++) count.appendChild(el("span", null, i));
    ctl.appendChild(play); ctl.appendChild(count); stage.appendChild(ctl);

    var wrap = el("div", "dl-score"), score = el("div", "dl-scorein"); wrap.appendChild(score); host.appendChild(wrap);
    wrap.tabIndex = 0; wrap.setAttribute("role", "group"); wrap.setAttribute("aria-label", "Score: one row for each dancer, one column for each count");
    var lg = el("p", "dl-legend"); lg.innerHTML = '<span><i class="dl-k1"></i>a card from phrase 1</span> <span><i class="dl-k2"></i>any other card</span> <span><i class="dl-k3"></i>still</span> <span><i class="dl-k4"></i>all six together</span>'; host.appendChild(lg);

    var read = el("div", "dl-read"); host.appendChild(read);
    var say = el("p", "dl-say"); say.setAttribute("aria-live", "polite"); host.appendChild(say);

    var grid = el("div", "dl-phs"), ui = []; host.appendChild(grid);
    [0, 1, 2, 3].forEach(function (pi) {
      var box = el("div", "dl-ph"); box.appendChild(el("b", "dl-pht", "Phrase " + (pi + 1)));
      var pair = el("div", "dl-pair"), sel = [], pic = [];
      [0, 1].forEach(function (k) {
        var w = el("label", "dl-slot"), v = el("span", "dl-thumb"), q = el("select");
        q.setAttribute("aria-label", "Phrase " + (pi + 1) + ", card " + (k + 1));
        CARDS.forEach(function (n, c) { var o = el("option", null, c ? c + " " + n : n); o.value = c; q.appendChild(o); });
        q.addEventListener("change", function () { st.ph[pi].cards[k] = +q.value; own(); });
        w.appendChild(v); w.appendChild(q); pair.appendChild(w); sel.push(q); pic.push(v);
      });
      box.appendChild(pair);
      var tools = el("div", "dl-choice dl-tools"), tb = {};
      [["rev", "Reverse"], ["mir", "Mirror"], ["low", "Low"], ["canon", "Canon"], ["cut", "Cut"]].forEach(function (x) {
        tb[x[0]] = btn(null, x[1], function () {
          if (x[0] === "cut" && !st.ph[pi].cut && st.ph.filter(function (p) { return !p.cut; }).length === 1) { own(); say.textContent = "One phrase has to stay. Put another one back first."; return; }
          st.ph[pi][x[0]] = !st.ph[pi][x[0]]; own();
        }); tools.appendChild(tb[x[0]]);
      });
      if (pi) tools.appendChild(btn("dl-rep", "Repeat phrase 1", function () { st.ph[pi].cards = st.ph[0].cards.slice(); own(); }));
      box.appendChild(tools); grid.appendChild(box); ui.push({ box: box, sel: sel, pic: pic, tb: tb });
    });
    function field(label, node) { var w = el("div", "dl-field"); w.appendChild(el("span", "dl-lab", label)); w.appendChild(node); host.appendChild(w); }
    function choice(k, opts, f) { var g = el("div", "dl-choice"); g.setAttribute("role", "group"); opts.forEach(function (o) { var b = btn(null, o[1], function () { st[k] = o[0]; f(); }); b.dataset.v = o[0]; g.appendChild(b); }); g.dataset.key = k; return g; }
    var oc = choice("offset", [[0, "0 counts"], [1, "1"], [2, "2"], [4, "4"]], own), sc = choice("sound", [[true, "On"], [false, "Off"]], marks);
    field("Canon: wait", oc);
    var tempo = el("input"), tv = el("b", "dl-tv"), tw = el("div", "dl-tempo"); tempo.type = "range"; tempo.min = 90; tempo.max = 150; tempo.step = 2; tempo.setAttribute("aria-label", "Tempo in beats per minute");
    tw.appendChild(tempo); tw.appendChild(tv); field("Tempo", tw);
    tempo.addEventListener("input", function () { st.bpm = +tempo.value; draw(); });
    field("Sound", sc);
    var rb = btn("dl-ramp", "", flip); host.appendChild(rb);
    var rout = el("p", "dl-say"); rout.setAttribute("aria-live", "polite"); host.appendChild(rout);
    host.appendChild(el("p", "dl-rail", "Counts, canon lengths and shares are exact arithmetic on your arrangement. Eight cards of four counts, six dancers and the wait for the next eight are choices made for this model. Nothing here measures whether a dance is good. Beats are generated in your browser; no recording is used."));

    function own() { st.rung = -1; st.back = false; rout.textContent = ""; draw(); }
    function flip() {
      var was = res, wasBack = st.back; st.ph = backwards(st.ph); st.back = !wasBack; st.rung = -1; draw();
      rout.textContent = wasBack ? "Back to the order you had." : "Still " + res.learn + (res.learn === 1 ? " card" : " cards") + " to learn. Dancer 1 is on the same card as before on " + overlap(was, res) + " of " + res.total + " counts. No new shapes were made, though the dancers still have to practise going backwards.";
    }
    function marks() {
      [oc, sc].forEach(function (g) { Array.prototype.forEach.call(g.children, function (b) { var on = b.dataset.v === String(st[g.dataset.key]); b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }); });
    }
    function still(t) { for (var d = 0; d < N; d++) men[d].innerHTML = man(res.grid[d][t], .999); }
    function paint() {
      var T = res.total, W = 640, cw = W / T, rh = 17, top = 16, o = '<svg viewBox="0 0 ' + W + " " + (top + rh * N + 16) + '" aria-hidden="true">', motif = st.ph.filter(function (p) { return !p.cut; })[0].cards, d, t, e;
      for (e = 0; e < T / 8; e++) o += '<text class="dl-num" x="' + (e * 8 * cw + 4 * cw) + '" y="11" text-anchor="middle">' + (e + 1) + "</text>";
      for (d = 0; d < N; d++) for (t = 0; t < T; t++) {
        var c = res.grid[d][t], x = t * cw, y = top + d * rh;
        if (!c.mv) o += '<rect class="dl-c0" x="' + x.toFixed(2) + '" y="' + y + '" width="' + cw.toFixed(2) + '" height="' + (rh - 2) + '"/>';
        else if (c.f === 0) { var m = motif.indexOf(c.card) >= 0; o += '<rect class="' + (m ? "dl-c1" : "dl-c2") + '" x="' + (x + .8).toFixed(2) + '" y="' + y + '" width="' + (4 * cw - 1.6).toFixed(2) + '" height="' + (rh - 2) + '" rx="3"/><text class="' + (m ? "dl-t1" : "dl-t2") + '" x="' + (x + 2 * cw).toFixed(2) + '" y="' + (y + 11.6) + '" text-anchor="middle">' + c.card + (cw > 8 ? (c.rev ? " back" : "") + (c.mir ? " flip" : "") + (c.low ? " low" : "") : "") + "</text>"; }
      }
      for (t = 0; t < T; t++) if (res.tog[t]) o += '<rect class="dl-c4" x="' + (t * cw).toFixed(2) + '" y="' + (top + rh * N + 4) + '" width="' + (cw + .2).toFixed(2) + '" height="8"/>';
      for (e = 1; e < T / 8; e++) o += '<path class="dl-bar8" d="M' + (e * 8 * cw).toFixed(2) + " 2 V" + (top + rh * N) + '"/>';
      score.innerHTML = o + '<path class="dl-now" d="M0 ' + (top - 2) + " V" + (top + rh * N) + '" visibility="hidden"/></svg>';
    }
    function draw() {
      if (h) h.stop();
      res = run(st.ph, st.offset);
      Array.prototype.forEach.call(bar.children, function (b, i) { b.classList.toggle("on", i === st.rung); b.setAttribute("aria-pressed", i === st.rung); });
      note.textContent = st.rung >= 0 ? RUNGS[st.rung].note : st.back ? "The same dance, backwards." : "Your own arrangement.";
      ui.forEach(function (u, i) {
        var p = st.ph[i]; u.box.classList.toggle("cut", p.cut);
        u.sel.forEach(function (q, k) { q.value = p.cards[k]; var c = p.cards[k]; u.pic[k].innerHTML = '<svg viewBox="0 0 120 160" aria-hidden="true"><g' + (c && (p.mir) ? ' transform="translate(120 0) scale(-1 1)"' : "") + ' class="' + (k ? "dr-alt" : "") + '">' + Rig.svg(shape(c, p.rev ? "a" : "b", c && p.low)) + "</g></svg>"; });
        Object.keys(u.tb).forEach(function (k) { u.tb[k].classList.toggle("on", p[k]); u.tb[k].setAttribute("aria-pressed", p[k]); });
      });
      tempo.value = st.bpm; tv.textContent = st.bpm + " bpm"; marks();
      read.innerHTML = "";
      [[res.share + "%", "of counts with all six together"], [res.learn, "different cards for the audience to meet"], [(res.exact + res.changed) + (res.exact + res.changed === 1 ? " time" : " times"), "phrase 1 comes back" + (res.changed ? ", " + res.changed + " changed" : "")], [res.longest + " counts", "longest stretch with somebody moving"]].forEach(function (x) {
        var k = el("div", "dl-stat"); k.appendChild(el("span", "dl-v", x[0])); k.appendChild(el("span", "dl-k", x[1])); read.appendChild(k);
      });
      var c = res.phrases.filter(function (p) { return p.used > 8; });
      say.textContent = "This version lasts " + res.total + " counts: " + res.total / 8 + (res.total === 8 ? " eight, " : " eights, ") + secs(res.total, st.bpm) + " seconds at " + st.bpm + ". "
        + (c.length ? "A canon here needs 8 + " + st.offset + " x 5 = " + span(st.offset) + " counts, so it takes " + c[0].len / 8 + " eights. " : "")
        + (res.exact + res.changed ? "Phrase 1 comes back, so there is something to recognise. " : res.phrases.length > 1 ? "Phrase 1 never comes back. " : "")
        + (res.still ? "The whole group is still for " + res.still + " counts." : "The group is never still.");
      rb.textContent = st.back ? "Put it back the right way round" : "Same cards, whole dance backwards";
      paint(); still(0);
    }
    function go() {
      play.textContent = "■ Stop";
      var now = score.querySelector(".dl-now"), cw = 640 / res.total; now.setAttribute("visibility", "visible");
      h = root.DanceBeat.start({ bpm: st.bpm, beats: res.total, pattern: "pop", sound: function () { return st.sound; },
        onFrame: function (x) {
          var t = Math.min(Math.floor(x), res.total - 1); for (var d = 0; d < N; d++) men[d].innerHTML = man(res.grid[d][t], x - t);
          Array.prototype.forEach.call(count.children, function (e, k) { e.classList.toggle("on", k === t % 8); });
          now.setAttribute("transform", "translate(" + (x * cw).toFixed(2) + " 0)");
        },
        onStop: function () { h = null; play.textContent = "▶ Play"; now.setAttribute("visibility", "hidden"); Array.prototype.forEach.call(count.children, function (e) { e.classList.remove("on"); }); still(0); } });
    }
    DL.setRung = function (i) { var r = RUNGS[i]; st.rung = i; st.ph = copy(r.ph); st.offset = r.offset; st.back = false; rout.textContent = ""; draw(); };
    draw();
  }
  function boot() { var b = document.getElementById("dl-bench"); if (b) mount(b); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})(typeof window !== "undefined" ? window : globalThis);
