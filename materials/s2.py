from kit import *
SEC=[("Intro",1,[2],"walk_a"),("Verse",4,[4,4,5,5],"m2b"),("Build",2,[6,7],"m5a"),("Chorus",4,[9,9,9,9],"m1b"),("Break",1,[1],"m7a"),("Chorus",4,[10,10,10,10],"m8b")]
X=lambda i:42+50*i
sh,tx,i=[],[],0
for k,(n,c,en,po) in enumerate(SEC):
    for e in en:
        sh.append(box(X(i),262-e*11,46,e*11,(CLAY if n=="Chorus" else PRI if n!="Break" else "#FFFFFF"),(CLAYI if n=="Chorus" else DEEP),4)); i+=1
    mid=X(i-c)+25*c-2; sh.append(D(po,mid-30,46,.62 if c>1 else .5,alt=n=="Chorus",ground=False) if c>1 else D(po,mid-(30 if n=="Intro" else 24),150 if n=="Intro" else 172,.5 if n=="Intro" else .4,ground=False))
    tx+= [T("L",mid,284,n,"middle"), T("S",mid,300,f"{c} eight"+("s" if c>1 else ""),"middle")]
f1 = fig("t2a", 338, "Bea's song map: 16 eights in 60 seconds. Intro 1, verse 4, build 2, chorus 4, break 1, chorus 4. Bars show how strong the music feels, with the break almost silent.", "A SONG MAP: SIXTEEN EIGHTS, ONE MINUTE",
 sh+[ln("M36 262 H846",INK,2)], tx, "Bea's track is constructed: 128 beats a minute. Bar height is Bea's own score for energy, 1 to 10.", "draw this once and you always know where you are")
tp=[(100,),(112,),(128,),(140,)]
f2 = fig("t2b", 268, "How many eights fit in 60 seconds. At 100 beats a minute, 12.5. At 112, 14. At 128, 16. At 140, 17.5.", "HOW MANY EIGHTS ARE IN ONE MINUTE?",
 [c for r,(b,) in enumerate(tp) for c in [box(150+36*j,50+44*r,33*min(1,b/8-j),30,(PRI,CLAY)[b==128],(DEEP,CLAYI)[b==128],4) for j in range(int(b/8+.99))]],
 [T("V",36,72+44*r,f"{b} bpm") for r,(b,) in enumerate(tp)] + [T("L",150+36*(b/8)+12,70+44*r,f"{b/8:g}") for r,(b,) in enumerate(tp)],
 "Arithmetic: in one minute there are as many beats as the tempo says. Divide by eight.", "at 128 the minute divides into sixteen whole eights")
def track(y,dots,c,long=()):
    return [ln(f"M190 {y} H690",SOFT,2)]+[f'<circle cx="{205+62*d:.0f}" cy="{y}" r="8" fill="{c}" stroke="{INK}"/>' for d in dots]+[box(197+62*a,y-8,62*(b-a),16,c,INK,8) for a,b in long]
f3 = fig("t2c", 336, "The same eight counts heard three ways. Drums: one hit on every count. Voice: one long note, then three short ones. Melody: hits on 1, between 2 and 3, on 4 and on 7.", "SAME EIGHT COUNTS, THREE DIFFERENT DANCES INSIDE IT",
 [box(34,50+82*r,812,76,(TINT,CLAYT,"#FFFFFF")[r],(PRI,CLAY,SOFT)[r]) for r in range(3)] + track(88,range(8),PRI)+track(170,(5,6,7),CLAY,((0,4.4),))+track(252,(0,1.5,3,6),DEEP)
 + [D("march",752,53,.44,ground=False), D("float_u",752,135,.44,alt=True,ground=False), D("m4b",752,217,.44,ground=False)],
 [T("L",50,84+82*r,n) for r,n in enumerate(["Drums","Voice","Melody"])] + [T("S",50,102+82*r,n) for r,n in enumerate(["steady steps","long, then busy","answers and gaps"])] + [T("A",205+62*k,70,str(k+1),"middle") for k in range(8)],
 "A constructed eight. The dots are sounds you could choose to dance to.", "you do not have to follow the drums: choose one layer per section")
f4 = fig("t2d", 276, "Eight counts of a break. On counts 1 to 4 the dancer moves. On counts 5 to 8 the same shape is held while the music is silent.", "THE BREAK: FOUR COUNTS OF MOVING, FOUR OF NOTHING",
 [box(34,44,404,194,TINT,PRI), box(444,44,402,194,CLAYT,CLAY)] + [D(n,42+100*k,72,.82,alt=k>3,ground=False) for k,n in enumerate(["m4a","m4b","m8a","m8b","m8b","m8b","m8b","m8b"])],
 [T("V",91+100*k,64,str(k+1),"middle") for k in range(8)] + [T("A",236,226,"move with the last sounds","middle"), T("B",645,226,"hold it, even if it feels far too long","middle")],
 "Four counts at 128 beats a minute last 1.9 seconds.", "a hold is a decision, so make the shape clear before you stop in it")
f5 = fig("t2e", 252, "Music in eights on top, a six-count phrase below. They start together, drift apart and meet again only after 24 counts.", "SIX AGAINST EIGHT: WHY PHRASE LENGTH MATTERS",
 [box(96+30*8*k,60,236,40,(PRI,MID)[k%2],DEEP,6) for k in range(3)] + [box(96+30*6*k,126,176,40,(CLAYT,CLAYS)[k%2],CLAY,6) for k in range(4)] + [ln(f"M{96+720*k-2} 50 V178",CLAY,3) for k in (0,1)] + [ln(f"M{96+180*k-2} 108 V120",CLAY,2) for k in (1,2,3)],
 [T("A",36,84,"Music"), T("B",36,150,"Dance")] + [T("W",214+240*k,84,f"eight {k+1}","middle") for k in range(3)] + [T("L",184+180*k,150,"six counts","middle") for k in range(4)] + [T("S",96,202,"together"), T("S",812,202,"together again: 24 counts","end")],
 "4 x 6 = 3 x 8 = 24. A drift like this can be a lovely effect, if you meant it.", "for a first dance, make phrases of eight and let them land with the music")
page(2, 'A song as <span class="accent">a map</span>',
 "How to turn a song into a map for a dance: counting eights in a minute, intro, verse, build, chorus and break, an energy curve, choosing a layer to follow, phrase length and using silence.",
 "Count the eights, mark the sections, choose a layer, and find the best silence: a song map for dancers.",
 "Count the eights, mark the sections and find the silence.",
 "A song tells you a great deal before you invent one step. It says how many sentences you have, when people will lean forward and when they will breathe. Choreographers draw it. Tonight you draw one minute of a song on one line of paper.",
 "Headphones help", "Eights, layers, silence", "a song map",
 "It is five weeks to the party. Bea (constructed) has a track the whole street knows and keeps starting it again from the top. They have twelve moves for the first ten seconds and nothing for the other fifty. A map would have shown that on the first evening.",
 "Everything here can be done sitting down with a pencil. Use any song you like. No recordings or lyrics are used on this page.",
 "The number of eights in your minute, a map with sections and energy, one layer to follow in each section, and the exact place for your best silence.",
 part(1, "eights, sections and energy", "One line of paper",
  "Dancers count in eights, as you can read in <a href=\"" + HIP + "02-the-beat-and-the-groove.html\">The beat and the groove</a>. A map is those eights in a row, with a name and a height for each.", f1,
  card("Names for the parts", 3, ['<strong>Intro:</strong> the opening, often without words. <strong>Verse:</strong> same tune each time, new words. <strong>Build</strong>, also called pre-chorus: it climbs towards something. <strong>Chorus:</strong> the main idea, stronger than the verse, and it returns almost the same. <strong>Break:</strong> most of the sound drops away. Some songs also have a <strong>bridge</strong>, a section that sounds like nothing else in the song.', 'Songs do not all follow this order. Write what you hear, not what you expect. If you are unsure where a section starts, listen for the moment when an instrument joins or leaves.'], open_=True),
  card("How long is a minute?", 3, [f2.strip(), 'Bea\'s song runs at 128 beats a minute, so one minute holds sixteen eights. Phrases for sixteen eights sounds like a mountain. It is not, because the chorus comes back and so can the dance. Bea needs far less than sixteen eights of material, and session 4 shows why.'])) +
 part(2, "choosing what to follow", "Drums, voice or melody?",
  "Beginners follow the drums because the drums are easy to find. Then every section looks the same. Choose a different layer and the same music gives you a different dance.", f3,
  card("One layer per section", 3, ['Try this: follow the drums in the verse with plain steps, the voice in the build with long slow arms, and the melody in the chorus with sharp shapes. The audience will feel the sections change even if they could not say why.', 'You may also ignore the music. Cunningham and the composer John Cage often made the dance and the music separately, and let them meet on stage. That is a choice too. It works when it is clearly on purpose.']),
  card("Music changes how people see a phrase", 2, ['In a small study, 22 people watched the same 92-second dance twenty times and pressed a key wherever they felt a new part begin. When music was added, the trained dancers marked fewer parts and the others marked more. The author reads that as music joining moves together for dancers and confusing people who are not used to watching. The music always came last in the test, so it is a hint and not proof. The useful part for you: what you play changes where your audience thinks one sentence ends.'], live=False)) +
 part(3, "phrase length and silence", "Where to stop",
  "Two decisions make a beginner's dance look planned: phrases that finish when the music does, and one real stop.", f5,
  card("Land with the music", 2, ['A six-count phrase over music in eights is together at the start, then apart, then together again after 24 counts. Experienced choreographers use that drift. In a first dance it usually looks like a mistake, so count your phrase. If it has six counts, add a two-count hold at the end. That is often better than adding a move.']),
  card("Use the silence", 3, [f4.strip(), 'When the sound drops out, people look harder. If the whole group stops in one clear shape, the stop becomes the thing they remember. New groups rush it, because stillness feels longer from inside than it looks from outside. Count it aloud in rehearsal, every time.']),
  real("The second everyone copies.", "Watch people leave a musical. They do not hum the whole score or dance the whole number. They do one shape, the one everybody stopped in. The stop did the work that thirty moves could not.")) +
 demo("Draw your song map", "You need your song, a clock and one line of paper. Bea's took half an hour and three listens. Do not invent any moves yet.", "",
  [("Find the tempo.", "Use a tap-tempo app, or count the beats in 15 seconds and multiply by four.", "Bea's tempo", "32 beats in 15 seconds\n32 x 4 = 128 beats a minute"),
   ("Count the eights in your minute.", "Tempo divided by eight. Round down.", "how many", "128 / 8 = 16 eights in 60 seconds"),
   ("Draw that many boxes.", "Listen again and put a name under each change.", "sections", "INTRO 1 | VERSE 4 | BUILD 2 | CHORUS 4 | BREAK 1 | CHORUS 4\n1 + 4 + 2 + 4 + 1 + 4 = 16"),
   ("Give each box a height.", "1 is almost nothing, 10 is everything. Trust your stomach.", "energy", "2 | 4 4 5 5 | 6 7 | 9 9 9 9 | 1 | 10 10 10 10"),
   ("Choose one layer per section.", "Drums, voice, melody, or silence.", "what to follow", "VERSE: drums    BUILD: voice, long arms\nCHORUS: melody  BREAK: nothing. Everyone stops."),
   ("Now draw yours.", "One line. Keep it where everybody can see it.", "your song map", "SONG: ____________  TEMPO: ____  EIGHTS IN 60 s: ____\nSECTIONS: __________________________________________\nENERGY:   __________________________________________\nFOLLOW:   __________________________________________\nTHE STOP IS ON EIGHT NUMBER ____")],
  tip("Cut the song before you make the dance.", "If your minute ends in the middle of a chorus, choose a different minute. It is much easier to move the scissors than to rewrite an ending.")),
 [("Map a second song.", "Choose one you dislike. You will listen better."), ("Tap three layers.", "Same chorus, three times: tap the drums, then the voice, then the melody."), ("Hold for eight.", "Stand in one shape for a full eight with the music on. Notice when you want to move."), ("Share the map.", "Show it to one dancer and ask them to point at the part they are looking forward to.")],
 [("A song has 112 beats a minute. How many eights are in 60 seconds?", ["8", "112", "14", "20"], 2, "112 divided by 8 is 14."),
  ("What is a break useful for?", ["A clear stop that people remember", "Fitting in the most difficult step", "Checking your phone", "Starting the song again"], 0, "When sound drops away people look harder. A clean group stop uses that attention."),
  ("Bea's phrase has six counts and the music is in eights. What is the simplest repair?", ["Play the song faster", "Add a two-count hold at the end", "Remove the music", "Make it seven counts"], 1, "Six plus two is eight, so the phrase lands with the music. A hold often looks better than an extra move.")],
 [(0,"Wikipedia, Song structure","Names and jobs of the sections"),(1,"Blasing 2015, Frontiers in Psychology","22 people, a 92-second phrase, with and without music; its limits"),(0,"Wikipedia, Merce Cunningham","Dance and music made separately"),(1,"The arithmetic","Tempo divided by eight; six against eight"),(0,"Bea's song map","Constructed, with a constructed energy score")],
 [("Tempo / 8","Eights in one minute."),("Song map","Sections in a row, with a height for each."),("Layer","Drums, voice or melody. Choose one."),("Phrase of eight","Lands when the music lands."),("Six-count phrase","Add a two-count hold."),("The stop","One clear shape, all together, in the break.")],
 "You have sixteen boxes with names on them. Session 3 gives you four dials to fill them: body, energy, space and time.")
