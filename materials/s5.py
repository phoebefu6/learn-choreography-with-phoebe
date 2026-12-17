from kit import *
M=lambda a,b,c=0:(a,b,c)
RU=[("1 Eight new moves",[M(1,2),M(3,4),M(5,6),M(7,8)]),("2 Bring it back",[M(1,2),M(3,4),M(1,2),M(1,2)]),("3 Canon everywhere",[M(1,2,1),M(3,4,1),M(1,2,1),M(1,2,1)]),("4 One canon, then together",[M(1,2),M(3,4),M(1,2,1),M(1,2)]),("5 Add stillness",[M(1,2),M(3,0),M(1,2,1),M(1,2)])]
def lay(dance,off=1):
    """blocks (dancer, start count, card) and the total length"""
    B,c=[],0
    for a,b,k in dance:
        w=off*k; B+=[(d,c+d*w+4*j,m) for d in range(6) for j,m in enumerate((a,b)) if m]; c+=-(-(8+5*w)//8)*8
    return B,c
def kinds(dance):
    """for each count: together, apart or still"""
    B,n=lay(dance); out=[]
    for t in range(n):
        seen=[]
        for d in range(6):
            p=[b for b in B if b[0]==d and b[1]<=t]; seen.append((p[-1][2],min(t-p[-1][1],4)) if p else 0)
        out.append("still" if all(x==0 or x[1]==4 for x in seen) else "together" if len(set(seen))==1 else "apart")
    return out
def runs(L):
    o=[]
    for i,k in enumerate(L):
        if o and o[-1][2]==k: o[-1][1]+=1
        else: o.append([i,1,k])
    return o
CW=17.6; X0=136
B,n=lay(RU[3][1]); gx=X0+CW*22.5
f1 = fig("t5a", 378, "How to read the score of rung 4. Six rows for six dancers, forty counts from left to right. The third phrase is a canon, so the blocks make a staircase. A line marks count 22 and a half, and below it six dancers show what each is doing at that moment.", "HOW TO READ THE SCORE: ONE ROW PER DANCER, TIME RUNS TO THE RIGHT",
 [box(X0,62,CW*n,126,TINT,SOFT,2)] + [box(X0+CW*s+1,64+21*d,CW*4-2,17,(PRI if m in (1,2) else CLAY),(DEEP if m in (1,2) else CLAYI),4) for d,s,m in B] + [ln(f"M{X0+CW*8*k:.0f} 44 V60",DEEP,1.6) for k in range(1,5)] + [ln(f"M{gx:.0f} 50 V204",INK,3)] + [D(p,170+104*d,218,.68,alt=d%2==1,ground=False) for d,p in enumerate(["m2b","m2a","m2a","m1b","m1b","m1a"])],
 [T("S",40,77+21*d,f"dancer {d+1}") for d in range(6)] + [T("W",X0+CW*(s+2),76+21*d,str(m),"middle") for d,s,m in B] + [T("S",X0+CW*(8*k+4),54,f"eight {k+1}","middle") for k in range(5)] + [T("L",211+104*d,338,f"dancer {d+1}","middle") for d in range(6)] + [T("B",40,262,"The same"), T("B",40,278,"moment,"), T("B",40,294,"on stage")],
 "Rung 4: 1 Reach, 2 Open, 3 Sway, 4 Point. The staircase is the canon. Empty space is a dancer who is waiting.", "a staircase on paper is a wave on the street")
off=[(0,8),(1,13),(2,18),(4,28)]
f2 = fig("t5b", 306, "What a canon costs. Waiting 0 counts: the phrase takes 8 counts, one eight. Waiting 1: 13 counts, two eights. Waiting 2: 18 counts, three eights. Waiting 4: 28 counts, four eights.", "WHAT A CANON COSTS: 8 + WAIT x 5",
 [box(150+15.5*k,58+50*r,14,30,(PRI if k<8 else CLAY),(DEEP if k<8 else CLAYI),3) for r,(o,c) in enumerate(off) for k in range(c)] + [box(150+15.5*k,58+50*r,14,30,"#FFFFFF",SOFT,3) for r,(o,c) in enumerate(off) for k in range(c,-(-c//8)*8)] + [ln(f"M{150+15.5*8*k-.8:.0f} 50 V248",DEEP,1.4,dash=True) for k in range(1,5)],
 [T("L",40,78+50*r,f"wait {o}") for r,(o,c) in enumerate(off)] + [T("A",668,72+50*r,f"{c} counts") for r,(o,c) in enumerate(off)] + [T("S",668,88+50*r,("1 eight","2 eights, 3 counts still","3 eights, 6 counts still","4 eights, 4 counts still")[r]) for r in range(4)],
 "Six dancers, one phrase of eight. Blue: the phrase. Pink: extra time for five more dancers. White: waiting for the next eight.", "five more dancers have to start, and the last one has to finish")
st=[(100,8),(100,4),(19,4),(68,4),(68,3)]
W=7.1
f3 = fig("t5c", 352, "The five rungs as strips. Rung 1: 32 counts, all together, 8 cards. Rung 2: 32 counts, all together, 4 cards. Rung 3: 64 counts, 19 percent together. Rung 4: 40 counts, 68 percent together. Rung 5: 40 counts, 68 percent together, 3 cards and two pauses.", "FIVE VERSIONS OF ONE DANCE",
 [box(226+W*a,58+48*r,W*c,28,{"together":PRI,"apart":CLAYS,"still":"#FFFFFF"}[k],DEEP,0) for r,(_,d) in enumerate(RU) for a,c,k in runs(kinds(d))] + [box(226,302,14,12,PRI,DEEP,2), box(376,302,14,12,CLAYS,CLAY,2), box(556,302,14,12,"#FFFFFF",DEEP,2)],
 [T("L",40,77+48*r,n) for r,(n,_) in enumerate(RU)] + [T("A",(696 if r==2 else 526),70+48*r,f"{s}% together") for r,(s,_) in enumerate(st)] + [T("S",(696 if r==2 else 526),86+48*r,f"{len(kinds(RU[r][1]))} counts, {c} cards") for r,(_,c) in enumerate(st)] + [T("S",248,312,"moving together"), T("S",398,312,"not all together"), T("S",578,312,"everyone still")],
 "Still counts as together when all six hold the same shape. Numbers from the lab below.", "the long pink strip is clever and tiring; the short one is a surprise")
nm=["Reach","Open","Sway","Point","Sink","Kick","Shrug","Star"]
f4 = fig("t5d", 372, "Eight cards forwards, then the same eight backwards. In every column the card is different.", "THE SAME EIGHT CARDS, BACKWARDS",
 [box(34+102*i,46+146*r,96,138,(TINT,CLAYT)[r],(PRI,CLAY)[r]) for r in range(2) for i in range(8)] + [D(f"m{(i+1,8-i)[r]}{'ba'[r]}",41+102*i,60+146*r,.68,alt=r==1,ground=False) for r in range(2) for i in range(8)],
 [T("A" if r==0 else "B",42+102*i,63+146*r,str((i+1,8-i)[r])) for r in range(2) for i in range(8)] + [T("S",88+102*i,178+146*r,nm[(i,7-i)[r]],"middle") for r in range(2) for i in range(8)],
 "Forward cards finish in their second picture. Backward cards finish in their first one.", "compare each column: not one match, and no new card to learn")
bench='''
  <section class="section" id="bench">
    <div class="section-kicker">
      <span class="klabel">The lab</span>
      <h2>Arrange eight cards for six dancers</h2>
    </div>
    <p class="lede">Choose a rung, press Play and watch the row of dancers. The strip below them is the score: one row for each dancer, one column for each count. Then change cards and switch tools on and off for yourself. The numbers describe your dance. They do not mark it.</p>
    <div id="dl-bench" class="dl-bench"><p class="dl-note">The lab needs JavaScript to run.</p></div>
  </section>
'''
page(5, 'The <span class="accent">phrase lab</span>',
 "An interactive choreography lab: arrange eight move cards for six dancers, then repeat, reverse, mirror, lower, canon or cut them, and see how much is in unison, what comes back and how many counts a canon costs.",
 "Arrange eight moves for six dancers, add a canon, add stillness, and see what each choice costs.",
 "Arrange eight moves for six dancers and see what each choice costs.",
 "A choreographer spends more time arranging than inventing. Arranging has a little arithmetic in it, and the arithmetic is what surprises people on the night. Tonight you move cards about, watch six dancers do exactly what you said, and find out what a canon costs before six real people are standing in one.",
 "Sound on, if you can", "Score, canon, stillness", "your chorus",
 "Two weeks to go. Bea (constructed) wants a canon in the chorus, because a round is the thing a choir singer knows best. They draw it on an envelope and it fits. On the street it runs out of music, and dancer 6 is still opening their arms when the verse comes back.",
 "The sound starts at a moderate level; check your volume first. If you dance along, warm up for a few minutes and stop if anything hurts.",
 "How to read a dance score, the canon sum, the difference one repeat and one pause make, and a chorus of your own that fits its music.",
 part(1, "reading a score", "Six rows and a staircase",
  "The lab draws your dance as a score. Once you can read it, you can see problems before anybody has to dance them.", f1,
  card("What each row tells you", 3, ['Each block is one card and lasts four counts. If all six rows look the same at one moment, the group is in unison. If the blocks make a staircase, it is a canon. An empty place is a dancer waiting.', 'Look at the vertical line. At that moment dancer 1 is finishing Open while dancer 6 has only begun Reach. That is what the audience sees as a wave.'], open_=True),
  card("What the five rungs show", 4, [f3.strip(), '<strong>Rung 1</strong> uses eight different cards. It is always together, and nothing comes back. <strong>Rung 2</strong> needs only four cards and phrase 1 returns twice. <strong>Rung 3</strong> puts a canon on everything: the dance doubles to 64 counts and the six are together for 19% of it. <strong>Rung 4</strong> keeps one canon and ends in unison, 40 counts, 68% together. <strong>Rung 5</strong> adds a hold, and the longest stretch with somebody moving drops from 29 counts to 13.'])) +
 part(2, "the canon sum", "Why the round ran out of music",
  "In a canon the first dancer finishes on time. The last one does not. The sum is short enough to do on an envelope.", f2,
  card("Phrase, plus wait, times everyone else", 3, ['The phrase is 8 counts. Five more dancers start after the first one. If each waits 1 count, the last starts 5 counts late and finishes on count 13. If each waits 2, it is 18. If each waits 4, it is 28.', 'Music moves in eights, so 13 counts really costs you 16. The lab waits for the next eight by holding the last shape. That gives you three counts of stillness at the end of the canon, free of charge. It is often the best moment in the dance.'], open_=True),
  card("Three ways to pay less", 2, ['Use fewer starts: put dancers in pairs, so three pairs need 8 + 2 = 10 counts with a wait of 1. Use a shorter phrase. Or let the music be longer. What does not work is asking dancer 6 to hurry.'])) + bench +
 part(3, "stillness, and going backwards", "Two changes that add no cards",
  "Adding a hold takes a move away. Turning the dance round adds no card at all. Both change what the audience sees far more than a ninth move would.", f4,
  card("The backwards button", 3, ['Load rung 1 and press it. There are still eight cards to learn. Dancer 1 is on the same card as before on 0 of 32 counts. From the front it is a different dance, made of the same parts.', 'Nothing is completely free. Dancers have to practise going backwards, because every change of shape is new even when the shapes are not. Use it for one phrase first.'], open_=True),
  card("Where to put the pause", 2, ['In rung 4 somebody is moving for 29 counts in a row. One four-count hold in phrase 2 breaks that up. Put the hold just before the thing you want people to notice. In rung 5 that is the canon.']),
  card("What the lab cannot show you", 2, ['It counts. It knows nothing about beauty, jokes, nerves or a wet street. A dance with 100% unison can be dull or thrilling, and session 3 showed that even careful measurement found no simple rule. Four counts per card, six dancers and waiting for the next eight are choices made for this model. Your dance can break all three.'], live=False),
  real("The wave in the stadium.", "A crowd wave is a canon. One section stands, then the next, then the next. Nobody is doing anything difficult, and nobody is doing it at the same time as everybody else. It works because the wait is the same for each person.")) +
 demo("Fit your chorus into its music", "Bea's chorus is four eights long, which is 32 counts. The version Bea likes is rung 5, which needs 40. Something has to go, and the lab shows what.", "",
  [("Load rung 5 and read the length.", "It is in the sentence under the numbers.", "what the lab says", "40 counts: 5 eights, 18.8 seconds at 128"),
   ("Compare with your song map.", "How many eights does the section have?", "the problem", "chorus = 4 eights = 32 counts\n40 - 32 = 8 counts too many"),
   ("Try a cut.", "Press Cut on phrase 2, then read again.", "Bea's chorus in the lab", "32 counts: 4 eights, 15 seconds at 128\ntogether 59%   cards 2   phrase 1 comes back 2 times\nlongest stretch moving: 21 counts"),
   ("Check that something still rests.", "If nothing is ever still, put a hold back somewhere.", "rest", "still for 3 counts, at the end of the canon. Keep it!"),
   ("Place the whole minute.", "Write one line for each section of your song.", "Bea's minute (constructed)", "INTRO 1:  walk on\nVERSE 4:  Reach Open | Sway Point | Reach Open | Sink Kick\nBUILD 2:  Shrug Star | Shrug Star\nCHORUS 4: motif | motif in canon (2 eights) | motif\nBREAK 1:  nobody moves\nCHORUS 4: the same chorus, last shape held"),
   ("Now yours.", "Write down what you cut. You may want it back.", "your chorus", "SECTION LENGTH: ____ eights = ____ counts\nMY VERSION NEEDS: ____ counts\nPHRASES: ______ | ______ | ______ | ______\nCANON ON PHRASE ____  WAIT ____  COSTS ____ counts\nTHE PAUSE IS ________________  I CUT ________________")],
  tip("Leave out the one you are proud of.", "The phrase Bea cut was the one they had worked on hardest. The chorus became clearer at once. It is still in the notebook for next time.")),
 [("Do one canon sum by hand.", "Your phrase, your number of dancers, your wait. Then round up to a whole eight."), ("Find the smallest dance you like.", "In the lab, use as few different cards as you can."), ("Test a canon at home.", "Two friends, one phrase, wait 2. Who finishes first?"), ("Break a rule.", "Make a version with no unison at all. Is there a moment when you miss it?")],
 [("Six dancers, a phrase of 8 counts, each waits 2 counts. When does the last dancer finish?", ["After 8 counts", "After 18 counts", "After 12 counts", "After 48 counts"], 1, "8 + 2 x 5 = 18. Only five dancers have to wait, because the first one starts at once."),
  ("What changes from rung 4 to rung 5?", ["The canon gets longer", "Two dancers leave", "The music gets faster", "The longest stretch without stillness drops from 29 counts to 13"], 3, "A four-count hold before the canon gives the eye a rest. The length stays at 40 counts."),
  ("You play the eight cards of rung 1 backwards. What is true?", ["No new card has to be learned, and every count shows a different card from before", "There are sixteen cards to learn", "It looks the same from the front", "It takes twice as long"], 0, "Same eight cards and same 32 counts, with no match on any count. Dancers still need practice in that direction.")],
 [(0,"The lab","A constructed model with exact counting; checked by a second program on 9,000 arrangements"),(1,"The canon sum","Phrase + wait x (dancers - 1), rounded up to whole eights"),(0,"Wikipedia, Choreography","Canon, retrograde, mirroring, unison"),(1,"Vicary et al. 2017, PLOS ONE","Why a unison percentage is not a score for quality"),(0,"Bea's chorus","Constructed; the numbers are what the lab shows")],
 [("Score","One row per dancer, time to the right."),("Staircase","A canon."),("8 + wait x 5","Counts for six dancers and a phrase of eight."),("Round up","Music moves in eights, so 13 costs 16."),("Pause","Put it just before the thing that matters."),("Backwards","No new cards. New practice.")],
 "The minute is full. Session 6 is the last week: cleaning, resting, asking for feedback that helps, and putting the right names on the page.",
 scripts="".join(f'<script src="../assets/{f}.js?v={V}"></script>\n' for f in ("dance-poses","dance-rig","dance-beat","dl-live")))
