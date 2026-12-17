"""Build index.html from the donor's head/style block + this course's body. Mindmap data via json.dumps."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
donor = (R.parent / "learn-yoga-with-phoebe" / "index.html").read_text()
style = donor[donor.index("<style>"):donor.index("</style>") + 8]
U = "https://phoebefu6.github.io/learn-choreography-with-phoebe/"
head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Six illustrated sessions on how to make a dance, for people who have never made one: what choreography is, a song as a map, four dials, eight moves and eleven devices, a phrase lab for six dancers, and the last week. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn Choreography with Phoebe">
<meta property="og:description" content="What to repeat, what to change, what to leave out. How dances are made, for people who have never made one.">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}assets/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn Choreography with Phoebe">
<meta name="twitter:description" content="What to repeat, what to change, what to leave out.">
<meta name="twitter:image" content="{U}assets/og-cover.png">
<!-- social:end -->
<title>Learn Choreography with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{style}
</head>
'''
from pagelib import D, T, INK, SOFT, TINT, CLAY, DEEP
NOTE = f'<rect x="65" y="54" width="30" height="21" rx="2" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>'
S = [
 ("01-what-choreography-is.html", "✍️", "Session 1 · foundations", "What choreography is", "A word that began as dance-writing in 1700, six people who changed the job, and three ways to find the next move.", "#34D399", '<span class="pill amber">▶ Start here</span>', ["Writing a dance", "Six people", "Decide, ask, chance"]),
 ("02-a-song-as-a-map.html", "🗺️", "Session 2 · foundations", "A song as a map", "Count the eights in a minute, name the sections, draw the energy, choose a layer to follow and find the best silence.", "#34D399", '<span class="pill">one line of paper</span>', ["Eights in a minute", "Which layer?", "The stop"]),
 ("03-body-space-time-energy.html", "🎚️", "Session 3 · foundations", "Body, space, time, energy", "Four dials, three levels, four floor paths and eight words for energy. One move becomes five.", "#34D399", '<span class="pill">change one dial</span>', ["Four dials", "Levels and paths", "Eight efforts"]),
 ("04-phrases-and-devices.html", "🔁", "Session 4 · core", "Phrases and devices", "Eight easy moves drawn as pairs, a motif of two, and eleven devices: repeat, reverse, mirror, canon, accumulation and more.", "#FBBF24", '<span class="pill">drawn step by step</span>', ["Eight moves", "Mirror and canon", "Growing a motif"]),
 ("05-the-phrase-lab.html", "🧪", "Session 5 · lab night", "The phrase lab", "Arrange eight cards for six dancers, press Play, and see what a canon costs, what comes back and when anybody rests.", "#F87171", '<span class="pill amber">★ the lab</span>', ["Reading a score", "The canon sum", "Stillness"]),
 ("06-cleaning-showing-and-credit.html", "🎬", "Session 6 · deeper", "Cleaning, showing and credit", "The last week: details, marking, rest, feedback that helps, filming, copyright basics and everybody's name.", "#FB923C", '<span class="pill amber">📋 your show plan</span>', ["Cleaning and rest", "Useful feedback", "Names and law"]),
]
_n = [("write",0),("m1b",1),("m2b",0),("m3b",1),("m4b",0),("m6b",1),("m8b",0)]
strip = '<svg viewBox="0 0 980 216" role="img" aria-label="Seven dancers in a row: one with a notebook, then six moves from the running phrase: Reach, Open, Sway, Point, Kick and Star" style="width:100%;display:block">' + "".join(f'<g fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round">{D(n,14+138*i,8,1.1,alt=bool(a))}{NOTE if i==0 else ""}</g><text x="{80+138*i}" y="202" text-anchor="middle" font-family="Inter,Helvetica,Arial,sans-serif" font-size="13.5" font-weight="700" fill="{DEEP}">{l}</text>' for i,((n,a),l) in enumerate(zip(_n,["The notebook","Reach","Open","Sway","Point","Kick","Star"]))) + "</svg>"
cards = "\n".join(f'''      <a class="course-card" href="courses/{f}" style="--diff:{c}">
        <span class="cicon">{i}</span>
        <span class="cnum">{n}</span>
        <h3>{t}</h3>
        <p>{d}</p>
        <span class="meta">{m}</span>
      </a>''' for f, i, n, t, d, c, m, _ in S)
def step(k): return f'<a class="pstep" href="courses/{S[k-1][0]}">{k}</a>'
arr = '<span class="parr">→</span>'
body = f'''<body>
<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Dance</div>
    <h1>Learn <span class="accent">Choreography</span> with Phoebe</h1>
    <p class="sub">Somebody has asked you to make a dance for a party, a school show or a wedding, and you have never made one. Six illustrated sessions on how dances are put together: where the job came from, how to read a song as a map, how one move becomes many, and how to arrange six people without losing anybody. Choreography is choosing: what to repeat, what to change, what to leave out.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="8">8</b><span>moves, drawn twice each</span></div>
      <div class="stat"><b data-count="11">11</b><span>devices by name</span></div>
      <div class="stat"><b data-count="60">60</b><span>seconds to fill</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>
<main class="wrap">
  <section class="section">
    <div style="margin-top:28px;border:1px solid var(--hairline);border-radius:var(--radius);background:var(--indigo-50);padding:18px 18px 10px">{strip}</div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions ✍️ <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· from an empty page to a named dance</span></h2>
      <p class="plede">The running case is <strong>Bea, a constructed choir singer</strong> who has six weeks to make a 60-second group dance for six friends at a street party. Bea, the friends and everything Bea writes down are invented for teaching, and every page says so. The history, the people and the studies are real.</p>
      <p class="plede"><strong>Level 2, but no dance experience needed.</strong> It helps to know what a count of eight is. If you do not, read <a style="color:var(--indigo-deep);font-weight:600" href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/courses/02-the-beat-and-the-groove.html">one session of Hip-hop Dance ↗</a> first. This is theory with things to try. A web page cannot see your group, so for technique ask a teacher.</p>
    </div>
    <div class="course-grid">
{cards}
    </div>
    <div class="diff-legend">
      <span><i style="background:#34D399"></i>foundations</span>
      <span><i style="background:#FBBF24"></i>core</span>
      <span><i style="background:#FB923C"></i>deeper</span>
      <span><i style="background:#F87171"></i>lab night</span>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps means you can write a brief, map a song, change a move on purpose, build a motif, work out a canon and credit everyone who helped. Stamps live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>
  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three ways in, depending on your deadline.</p>
      <div class="path"><b>⏰ I have to make a dance soon</b>
        {step(2)}{arr}
        {step(4)}{arr}
        {step(5)}
        <span style="font-size:.82rem;color:var(--muted)">map the song, grow a motif, fit it to the music</span>
      </div>
      <div class="path"><b>👀 I watch dance and want to see more</b>
        {step(1)}{arr}
        {step(3)}{arr}
        {step(4)}
        <span style="font-size:.82rem;color:var(--muted)">who chose, what they changed, which device it was</span>
      </div>
      <div class="path"><b>✍️ From brief to bow</b>
        {step(1)}{arr}{step(2)}{arr}{step(3)}{arr}{step(4)}{arr}{step(5)}{arr}{step(6)}
        <span style="font-size:.82rem;color:var(--muted)">from an empty page to a show plan with names on it</span>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is certain and what is argued 🧾</h2>
      <p class="plede">Advice about making dances is often repeated without its source. Here is how solid some of it is.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>"Choreography means making up steps"</td><td><strong>Only half.</strong> The word first meant writing dances down, in 1700. The choosing came later. Session 1</td></tr>
      <tr><td>"Cunningham tossed coins to make his dances"</td><td><strong>Partly.</strong> Chance chose, from charts that took months to draw. The coins are reported by some sources and not by the trust. Session 1</td></tr>
      <tr><td>"Audiences love it when everyone moves together"</td><td><strong>Not that simple.</strong> In a 2017 study it went with enjoyment in one performance and against it in another. Session 3</td></tr>
      <tr><td>"Trained dancers see bigger chunks"</td><td><strong>Supported, small study.</strong> A 2025 paper compared 5 ballet experts with 40 beginners. Session 4</td></tr>
      <tr><td>"A canon of 8 counts takes 8 counts"</td><td><strong>Wrong.</strong> With six dancers and a wait of 1 it takes 13, so two eights. Session 5</td></tr>
      <tr><td>"Marking is lazy"</td><td><strong>Not what a study found.</strong> Short routines were judged better after marking. Trained students, simple steps. Session 6</td></tr>
      <tr><td>"Single Ladies was the first dance with a registered copyright"</td><td><strong>No.</strong> A Broadway dance was registered in 1952. Narrower claims of a first are argued. Session 6</td></tr>
    </table>
  </section>
  <section class="section">
    <div class="not-this">
      <h3>If you wanted something else 🧭</h3>
      <table class="clean">
        <tr><th>If your question is</th><th>Go here instead</th></tr>
        <tr><td>I want steps from a living street style</td><td><a href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/">Hip-hop Dance ↗</a></td></tr>
        <tr><td>I want to move seven people without a crash</td><td><a href="https://phoebefu6.github.io/learn-kpop-dance-with-phoebe/">K-pop Dance ↗</a>, for the formation lab</td></tr>
        <tr><td>I want to make something for a phone screen</td><td><a href="https://phoebefu6.github.io/learn-tiktok-dance-with-phoebe/">TikTok Dance ↗</a></td></tr>
        <tr><td>I want someone to correct my technique</td><td>a local teacher or studio</td></tr>
        <tr><td><strong>I have to make a dance and do not know where to start.</strong></td><td><strong>you are in the right place</strong></td></tr>
      </table>
    </div>
  </section>
  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">The whole path at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>
  <footer class="pagefoot">
    <span>learn-choreography-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/">Hip-hop Dance ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-kpop-dance-with-phoebe/">K-pop Dance ↗</a></span>
  </footer>
</main>
'''
labels = ["What it\nis", "A song as\na map", "Body, space,\ntime, energy", "Phrases and\ndevices", "The phrase\nlab", "Cleaning\nand credit"]
mm = {"title": "Choreography", "centerColor": "#00477F", "sessions": [
    {"label": labels[k], "href": "courses/" + s[0], "color": s[5],
     "concepts": [{"label": c, "href": "courses/" + s[0]} for c in s[7]]} for k, s in enumerate(S)]}
tail = f'''<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=1, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
(R / "index.html").write_text(head + body + tail)
print("ok")
