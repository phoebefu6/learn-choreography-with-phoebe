"""Independent Python reference for assets/dl-live.js.
Works from intervals, not from a grid: every dancer is a list of (start, stop, what), read off afterwards.
python3 materials/dl_reference.py            prints the five rungs and the canon table
python3 materials/dl_reference.py --check    compares with node on thousands of arrangements, tests the claims made
                                             on the pages over every control, then proves a planted fault is caught"""
import itertools, json, pathlib, random, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
DANCERS = range(6)
def P(a, b, flags=""):  # flags: r reverse, m mirror, l low, c canon, x cut
    return (a, b, flags)
RUNGS = [[P(1,2),P(3,4),P(5,6),P(7,8)], [P(1,2),P(3,4),P(1,2),P(1,2)], [P(1,2,"c"),P(3,4,"c"),P(1,2,"c"),P(1,2,"c")],
         [P(1,2),P(3,4),P(1,2,"c"),P(1,2)], [P(1,2),P(3,0),P(1,2,"c"),P(1,2)]]
def measure(dance, off):
    live = [p for p in dance if "x" not in p[2]]
    tracks, clock = {d: [] for d in DANCERS}, 0
    for a, b, fl in live:
        wait = off if "c" in fl else 0
        pair = (b, a) if "r" in fl else (a, b)
        for d in DANCERS:
            side = "flip" if "m" in fl and d > 2 else "plain"
            for k, card in enumerate(pair):
                if card: tracks[d].append((clock + d*wait + 4*k, card, "r" in fl, side, "l" in fl))
        need = 8 + 5*wait
        clock += need + (-need) % 8
    def look(d, t):  # what a camera would see on count t
        past = [m for m in tracks[d] if m[0] <= t]
        if not past: return "start"
        at, *what = past[-1]
        return (tuple(what), t - at if t - at < 4 else "stopped")
    together = sum(len({look(d, t) for d in DANCERS}) == 1 for t in range(clock))
    busy = {t for d in DANCERS for m in tracks[d] for t in range(m[0], m[0] + 4)}
    longest = max((len(list(g)) for k, g in itertools.groupby(range(clock), lambda t: t in busy) if k), default=0)
    f = live[0]; back = [p for p in live[1:] if p[:2] == f[:2]] if f[0] or f[1] else []
    exact = sum(set(p[2]) == set(f[2]) for p in back)
    card_at = lambda t: next((m[1] for m in tracks[0] if m[0] <= t < m[0] + 4), 0)
    return dict(total=clock, together=together, share=int(100*together/clock + .5), learn=len({c for p in live for c in p[:2]} - {0}),
                exact=exact, changed=len(back) - exact, longest=longest, still=clock - len(busy)), [card_at(t) for t in range(clock)]
def flip(dance): return [(a, b, fl.replace("r", "") if "r" in fl else fl + "r") for a, b, fl in reversed(dance)]
def full(dance, off):
    m, now = measure(dance, off); n, then = measure(flip(dance), off)
    return [*m.values(), sum(a == b != 0 for a, b in zip(now, then)), n["total"], n["learn"]]
rnd = random.Random(17); CASES = [(r, o) for r in RUNGS for o in (0, 1, 2, 4)]
FL = ["".join(c) for n in range(5) for c in itertools.combinations("rmlc", n)]
CASES += [([P(1,2,f), P(a,b,g), P(1,2), P(1,2,"x")], o) for f in FL for g in FL for a, b in ((1,2),(3,0),(2,1)) for o in (0,1,2,4)]
while len(CASES) < 9000:
    dn = [P(rnd.randint(0,8), rnd.randint(0,8), "".join(c for c, p in zip("rmlcx", (.3,.3,.3,.4,.2)) if rnd.random() < p)) for _ in range(4)]
    if rnd.random() < .5: dn[2] = (dn[0][0], dn[0][1], dn[2][2])
    if all("x" in p[2] for p in dn): continue
    CASES.append((dn, rnd.choice((0,1,2,4))))
if "--check" in sys.argv:
    js = """const D=require('./assets/dl-live.js');let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{console.log(JSON.stringify(JSON.parse(s).map(([d,o])=>{
      const L=d.map(([a,b,f])=>D.phrase(a,b,{rev:f.includes('r'),mir:f.includes('m'),low:f.includes('l'),canon:f.includes('c'),cut:f.includes('x')}));
      const r=D.run(L,o),q=D.run(D.backwards(L),o);return [r.total,r.together,r.share,r.learn,r.exact,r.changed,r.longest,r.still,D.overlap(r,q),q.total,q.learn]})))})"""
    node = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(CASES), cwd=R, capture_output=True, text=True, check=True).stdout)
    mine = [full(*c) for c in CASES]
    assert node == mine, [(c, a, b) for c, a, b in zip(CASES, node, mine) if a != b][:3]
    names = json.loads(subprocess.run(["node", "-e", "const D=require('./assets/dl-live.js');console.log(JSON.stringify(D.rungs.map(r=>[r.ph.map(p=>[p.cards[0],p.cards[1],p.canon?'c':'']),r.offset])))"], cwd=R, capture_output=True, text=True, check=True).stdout)
    assert names == [[[list(p) for p in r], 1] for r in RUNGS], "rungs differ"
    spans = json.loads(subprocess.run(["node", "-e", "const D=require('./assets/dl-live.js');console.log(JSON.stringify([0,1,2,4].map(D.span)))"], cwd=R, capture_output=True, text=True, check=True).stdout)
    assert spans == [8, 13, 18, 28]
    # claims made on the pages, over the whole range
    for dn, o in CASES:
        m, f = measure(dn, o)[0], full(dn, o)
        assert f[9] == m["total"] and f[10] == m["learn"], "backwards changes length or cards"
        plain = [(a, b, "x" if "x" in fl else "") for a, b, fl in dn]
        assert measure(plain, o)[0]["learn"] == m["learn"], "a device added a card"
        assert measure(plain, o)[0]["share"] == 100, "plain unison is not 100"
        for i, p in enumerate(dn):
            if set(p[2]) & set("cx") or not o: continue
            c = measure(dn[:i] + [(p[0], p[1], p[2] + "c")] + dn[i+1:], o)[0]
            assert c["total"] - m["total"] == {1: 8, 2: 16, 4: 24}[o], "canon cost"
            if p[0] and p[1]: assert c["together"] / c["total"] <= m["together"] / m["total"] + 1e-9, "canon raised the share"
    bad = json.loads(json.dumps(node)); bad[7][1] += 1
    assert bad != mine
    broken = (R / "assets/dl-live.js").read_text().replace("Math.ceil(span(o) / PH)", "Math.round(span(o) / PH)")
    assert broken.count("Math.round(span(o)") == 1
    (R / "assets/_fault.js").write_text(broken)
    try: out = json.loads(subprocess.run(["node", "-e", js.replace("dl-live", "_fault")], input=json.dumps(CASES), cwd=R, capture_output=True, text=True, check=True).stdout)
    finally: (R / "assets/_fault.js").unlink()
    wrong = sum(a != b for a, b in zip(out, mine)); assert wrong > 500
    print(f"agree on {len(CASES)} arrangements; claims hold; planted fault (a canon is cut off instead of finished) caught on {wrong}")
else:
    for i, r in enumerate(RUNGS, 1): print(i, measure(r, 1)[0], "backwards, same card on", full(r, 1)[8])
    for o in (0, 1, 2, 4): print("canon offset", o, "needs", 8 + 5*o, "counts ->", -(-(8 + 5*o)//8), "eights; rung 4 at this offset:", measure(RUNGS[3], o)[0])
    print("Bea's 32-count chorus, rung 5 without phrase 2:", measure([P(1,2), P(3,0,"x"), P(1,2,"c"), P(1,2)], 1)[0])
