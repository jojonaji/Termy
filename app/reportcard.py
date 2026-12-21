"""Report card redesign (draft). A4 portrait, made for paper.
Beyond principles: one loud thing (the term result), surfaces mark roles, fixed type steps,
space inside a group is smaller than between groups, state shown in shape as well as colour
so it still reads on a black and white printer.
Run: python3 reportcard.py   (writes out/report-card-draft.html and out/ReportCardDraft.dc.html)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HOUSES = {'Emerald': '#0a7a4b', 'Sapphire': '#2746fb', 'Ruby': '#b3261e', 'Gold': '#d9a000'}

ROWS = [  # subject, CA1/20, CA2/20, exam/60, class average, position, teacher comment
    ('English Language', 16, 15, 44, 63, '3rd', 'Reads fluently. Write longer essays to lift the score.'),
    ('Mathematics', 12, 11, 34, 58, '9th', 'Needs more practice with fractions. Do the weekend exercises.'),
    ('Basic Science', 15, 16, 40, 67, '5th', 'Asks good questions. Lab notes are neat.'),
    ('Basic Technology', 14, 13, 38, 61, '4th', 'Careful with tools and drawings.'),
    ('Social Studies', 13, 14, 42, 64, '6th', 'Good recall. Join in class talk more.'),
    ('Civic Education', 17, 16, 47, 74, '2nd', 'Thoughtful and fair. A good example to others.'),
    ('Computer Studies', 18, 17, 49, 71, '1st', 'Top of the class. Try the coding club.'),
    ('Business Studies', 12, 13, 35, 59, '7th', 'Steady work. Revise the key terms.'),
    ('Agricultural Science', 11, 12, 31, 57, '10th', 'Hand in project work on time.'),
    ('Physical &amp; Health Edu.', 17, 18, 45, 70, '2nd', 'Energetic and a good team player.'),
]
TRAITS = [('Punctuality', 4), ('Neatness', 5), ('Respect', 5), ('Teamwork', 4), ('Homework', 3), ('Sports', 4)]
SCALE = [('A', '70 to 100', 'Excellent'), ('B', '60 to 69', 'Very good'), ('C', '50 to 59', 'Good'), ('D', '45 to 49', 'Fair'), ('E', '40 to 44', 'Pass'), ('F', '0 to 39', 'Fail')]


HONOURS = [('1', 'g', 'Best in Computer Studies', 'First term 2026/2027', 'School'),
           ('2', 's', 'Inter-house Spelling Bee, second place', 'October 2026', 'House'),
           ('&#9733;', 'b', 'Class Helper of the Month', 'November 2026', 'Class'),
           ('3', 'z', 'Full attendance in October', 'October 2026', 'Class')]
ACTS = [('JETS Club', 'Member', 'Wed', '11 of 12', 5, 'Built a quiz game and helps others debug.'),
        ('Literary and Debating Society', 'Speaker', 'Fri', '7 of 10', 3, 'Improving. Practise structuring arguments.'),
        ('Drama and Cultural Society', 'Lead in the term play', 'Mon, Thu', '9 of 10', 4, 'Strong voice. Learns lines early.')]
SPORTS = [('Inter-house sports', '100 metres, girls junior', '2nd', 's'), ('Inter-house sports', 'Long jump, girls junior', '1st', 'g'), ('Inter-school netball cup', 'Wing attack, school team', 'Quarter-final', '')]
HOUSEPTS = [('Emerald', 412, '#0a7a4b'), ('Sapphire', 388, '#1b4fd8'), ('Ruby', 361, '#b3261e'), ('Gold', 340, '#c99a00')]
GROUPS = [('Girls&rsquo; Brigade', 'Corporal', 'Since JSS 1', 12, 4, 'Reliable. Leads her squad on parade days.'),
          ('Red Cross Society', 'Member', 'Since JSS 1', 6, 3, 'Joined the first-aid drill and the clean-up drive.'),
          ('Class Council', 'Assistant class captain', 'This term', 4, 5, 'Keeps the class calm when the teacher is out.')]

def grade(t):
    return 'A' if t >= 70 else 'B' if t >= 60 else 'C' if t >= 50 else 'D' if t >= 45 else 'E' if t >= 40 else 'F'

CSS = r'''
@page{size:A4;margin:0}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.rcpage{background:#dfe3ee;padding:0;margin:0}
.rc{--ink:#0d1330;--mute:#4a5068;--line:#c4cadb;--blue:#2746fb;--tint:#eef1fb;--house:__HOUSE__;width:210mm;height:297mm;padding:10mm 11mm 9mm;background:#fff;color:var(--ink);font:8.6pt/1.35 'Instrument Sans',system-ui,sans-serif;display:flex;flex-direction:column;gap:4mm;position:relative;overflow:hidden;margin:0 auto}
.rc b{font-weight:700}
.rc .lb{font:700 6.4pt/1 'Instrument Sans',sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.rc h1,.rc h2,.rc .dm{font-family:'DM Sans',sans-serif;letter-spacing:-.03em;margin:0}
/* header */
.rc .hd{display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:3mm;border-bottom:.5mm solid var(--ink);position:relative}
.rc .hd:after{content:'';position:absolute;left:0;bottom:-.5mm;width:34mm;height:1.6mm;background:var(--house)}
.rc .brand{display:flex;gap:3.5mm;align-items:center}
.rc .sch{font:800 17pt/1 'Space Grotesk',sans-serif;letter-spacing:-.02em}
.rc .addr{font-size:7.4pt;color:var(--mute);margin-top:1.2mm}
.rc .ttl{text-align:right}
.rc .ttl .t{font:800 15pt/1 'DM Sans',sans-serif;letter-spacing:-.03em}
.rc .ttl .s{font-size:8pt;color:var(--mute);margin-top:1.2mm}
/* pupil + result */
.rc .top{display:grid;grid-template-columns:23mm minmax(0,1fr) 53mm;gap:5mm;align-items:stretch}
.rc .photo{border:.3mm solid var(--line);height:29mm;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--mute);font-size:6.6pt;line-height:1.3;background:repeating-linear-gradient(135deg,#f6f7fb 0 1.4mm,#fff 1.4mm 2.8mm)}
.rc .who{display:flex;flex-direction:column;gap:2.2mm;justify-content:space-between}
.rc .nm{font:800 17pt/1.05 'Space Grotesk',sans-serif;letter-spacing:-.02em}
.rc .fields{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2mm 4mm}
.rc .fields>div{border-top:.3mm solid var(--line);padding-top:1.1mm}
.rc .fields b{display:block;font-size:8.8pt;margin-top:.8mm}
.rc b.house{display:flex!important;align-items:center;gap:1.4mm}
.rc .house i{display:inline-block;width:3.4mm;height:3.4mm;background:var(--house);border:.3mm solid var(--ink)}
.rc .res{border-top:1.4mm solid var(--blue);background:var(--tint);padding:2.6mm 3.4mm 2.8mm;display:flex;flex-direction:column;justify-content:space-between}
.rc .res .big{font:800 29pt/.95 'DM Sans',sans-serif;letter-spacing:-.05em;color:var(--blue)}
.rc .res .big small{font-size:12pt;letter-spacing:-.02em;color:var(--ink);margin-left:1mm}
.rc .res .row2{display:flex;gap:3mm;align-items:center;font-size:8pt}
.rc .res .row2 span{display:block;font-size:6.4pt;color:var(--mute);text-transform:uppercase;letter-spacing:.1em;font-weight:700}
.rc .res .row2 b{font-size:11pt;font-family:'DM Sans',sans-serif;white-space:nowrap}
/* scores table */
.rc .tbl{border-top:.5mm solid var(--ink);border-bottom:.5mm solid var(--ink)}
.rc .tr{display:grid;grid-template-columns:38mm 10mm 10mm 10.5mm 11.5mm 10.5mm 11.5mm 13.5mm minmax(0,1fr);align-items:center;border-bottom:.2mm solid var(--line);min-height:9.1mm}
.rc .tr:last-child{border-bottom:0}
.rc .th{min-height:8mm;background:var(--tint);border-bottom:.3mm solid var(--ink)}
.rc .th>*{font:700 6.2pt/1.15 'Instrument Sans',sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--ink);padding:0 1mm}
.rc .th small{display:block;font-weight:500;letter-spacing:0;color:var(--mute);text-transform:none;font-size:6pt}
.rc .tr>*{padding:0 1.2mm}
.rc .tr .sub{font-weight:700;font-size:8.6pt}
.rc .tr .n{text-align:center;font-variant-numeric:tabular-nums}
.rc .tr .tot{font:800 10pt 'DM Sans',sans-serif;text-align:center}
.rc .tr .cm{font-size:7.2pt;line-height:1.25;color:#2a3047;padding-left:2mm;border-left:.2mm solid var(--line);align-self:stretch;display:flex;align-items:center}
.rc .gd{width:6mm;height:6mm;display:inline-flex;align-items:center;justify-content:center;font:800 9pt 'DM Sans',sans-serif;margin:0 auto;border:.35mm solid var(--ink)}
.rc .gA{background:#1f8a4c;border-color:#146b38;color:#fff}
.rc .gB{background:#c8e8d2;border-color:#1f8a4c;color:#0f4f2a}
.rc .gC{background:#fbe9a6;border-color:#a87f00;color:#5c4400}
.rc .gD{background:#fbd3a8;border-color:#b25a00;color:#6b3300;border-style:dashed}
.rc .gE{background:#f6b79c;border-color:#b23c00;color:#6b2200;border-style:dashed}
.rc .gF{background:repeating-linear-gradient(135deg,#fff 0 .8mm,#ee9a94 .8mm 1.6mm);border:.5mm solid #b3261e;color:#8f1d17}
/* middle row */
.rc .mid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) 44mm;gap:5mm;align-items:stretch}
.rc .box{border:.3mm solid var(--line);padding:2.6mm 3mm;display:flex;flex-direction:column;gap:1.8mm}
.rc .att{display:grid;grid-template-columns:repeat(4,1fr);gap:1.5mm;text-align:center}
.rc .att div{border-top:.3mm solid var(--line);padding-top:1mm}
.rc .att b{display:block;font:800 13pt/1.1 'DM Sans',sans-serif;letter-spacing:-.03em}
.rc .att span{font-size:6.4pt;color:var(--mute)}
.rc .bar{height:2.4mm;border:.3mm solid var(--ink);position:relative}
.rc .bar i{position:absolute;left:0;top:0;bottom:0;background:var(--ink)}
.rc .tr2{display:flex;justify-content:space-between;align-items:center;min-height:4.6mm;border-bottom:.2mm solid var(--line)}
.rc .tr2:last-child{border-bottom:0}
.rc .dots{display:inline-flex;gap:.9mm}
.rc .dots i{width:2.5mm;height:2.5mm;border-radius:50%;border:.3mm solid var(--ink);display:block}
.rc .dots i.on{background:var(--ink)}
.rc .sc{display:grid;grid-template-columns:7mm 1fr;gap:.6mm 2mm;align-items:center}
.rc .sc .gd{width:5mm;height:5mm;font-size:8pt}
.rc .sc span{font-size:7.2pt}
/* comments */
.rc .cm2{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:5mm;flex:1;min-height:0}
.rc .cbox{border:.3mm solid var(--line);padding:2.6mm 3mm 2.4mm;display:flex;flex-direction:column;gap:1mm;min-height:0}
.rc .typed{font:italic 8.6pt/1.4 'Instrument Sans',sans-serif;color:var(--ink)}
.rc .lines{flex:1;min-height:0;background-image:repeating-linear-gradient(to bottom,transparent 0 6.4mm,var(--line) 6.4mm 6.7mm);background-position:0 0}
.rc .sign{display:flex;gap:4mm;align-items:flex-end;margin-top:1mm}
.rc .sign div{flex:1;border-top:.3mm solid var(--ink);padding-top:1mm;font-size:6.6pt;color:var(--mute)}
.rc .stamp{width:17mm;height:17mm;border:.3mm dashed var(--mute);border-radius:50%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:5.6pt;color:var(--mute);line-height:1.2;flex:none}
/* footer */
.rc .ft{display:flex;justify-content:space-between;align-items:center;border-top:.5mm solid var(--ink);padding-top:2.2mm;font-size:7.6pt}
.rc .ft b{font-family:'DM Sans',sans-serif}
.rc .ft .id{font-family:'Space Grotesk',monospace;color:var(--mute);font-size:7pt;letter-spacing:.08em}
/* watermark: school logo, faint, behind everything */
.rc .wm{position:absolute;left:50%;top:46%;width:132mm;height:132mm;transform:translate(-50%,-50%);opacity:.055;z-index:0;pointer-events:none}
.rc>*:not(.wm){position:relative;z-index:1}
@media print{.rcpage{background:#fff}.rc{margin:0}}

/* colour the rating dots from red (1) to green (5) */
.rc .dots.r1 i.on{background:#b3261e;border-color:#b3261e}.rc .dots.r2 i.on{background:#d9691b;border-color:#d9691b}.rc .dots.r3 i.on{background:#c99a00;border-color:#c99a00}.rc .dots.r4 i.on{background:#5aa63a;border-color:#5aa63a}.rc .dots.r5 i.on{background:#1f8a4c;border-color:#1f8a4c}
.rc .dots.r1 i,.rc .dots.r2 i,.rc .dots.r3 i,.rc .dots.r4 i,.rc .dots.r5 i{border-color:#9aa1b8}
/* page 2 */
.rc2 .hd2{display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:3mm;border-bottom:.5mm solid var(--ink);position:relative}
.rc2 .hd2:after{content:'';position:absolute;left:0;bottom:-.5mm;width:34mm;height:1.6mm;background:var(--house)}
.rc2 .hd2 .sch{font:800 16pt/1 'DM Sans',sans-serif;letter-spacing:-.03em}
.rc2 .hd2 .s{font-size:8pt;color:var(--mute);margin-top:1.2mm}
.rc2 .hd2 .t{font:800 15pt/1 'DM Sans',sans-serif;letter-spacing:-.03em;text-align:right}
.rc2 .who2{display:flex;justify-content:space-between;align-items:center;gap:6mm}
.rc2 .who2 .nm{font:800 17pt/1.1 'DM Sans',sans-serif;letter-spacing:-.03em}
.rc2 .who2 .meta{font-size:8pt;color:var(--mute)}
.rc2 .stats{display:grid;grid-template-columns:repeat(5,1fr);gap:0;border:.3mm solid var(--line)}
.rc2 .stats div{padding:2.2mm 3mm;border-right:.3mm solid var(--line)}.rc2 .stats div:last-child{border-right:0}
.rc2 .stats b{display:block;font:800 17pt/1.05 'DM Sans',sans-serif;letter-spacing:-.03em}
.rc2 .stats div.hot{background:var(--tint)}.rc2 .stats div.hot b{color:var(--blue)}
.rc2 .sec{display:flex;flex-direction:column;gap:1.6mm}
.rc2 .sec>.lb{padding-bottom:1.4mm;border-bottom:.5mm solid var(--ink)}
.rc2 .two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:5mm}
.rc2 .hon{display:grid;grid-template-columns:7mm 1fr auto;gap:0 2.4mm;align-items:center;min-height:8.4mm;border-bottom:.2mm solid var(--line)}
.rc2 .hon b{display:block;font-size:8.6pt;line-height:1.2}.rc2 .hon small{font-size:6.8pt;color:var(--mute)}
.rc2 .hon .lv{font:700 6.2pt 'Instrument Sans',sans-serif;letter-spacing:.1em;text-transform:uppercase;border:.3mm solid var(--ink);padding:.6mm 1.6mm}
.rc2 .md{width:6.4mm;height:6.4mm;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font:800 8.4pt 'DM Sans',sans-serif;border:.35mm solid var(--ink)}
.rc2 .md.g{background:#efbc2c}.rc2 .md.s{background:#d5d9e3}.rc2 .md.z{background:#e0a26a}.rc2 .md.b{background:#fff;border-style:dashed}
.rc2 .at{display:grid;grid-template-columns:1.25fr .9fr .6fr .6fr 1.05fr 1.7fr;gap:0 2mm;align-items:center;min-height:9mm;border-bottom:.2mm solid var(--line);font-size:8pt}
.rc2 .at.th{min-height:6mm;font:700 6.2pt 'Instrument Sans',sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);background:var(--tint);border-bottom:.3mm solid var(--ink)}
.rc2 .at b{font-size:8.6pt;line-height:1.2}
.rc2 .at .cm{font-size:7.2pt;color:#2a3047;line-height:1.25}
.rc2 .ev{display:grid;grid-template-columns:1fr auto;gap:0 3mm;align-items:center;min-height:8mm;border-bottom:.2mm solid var(--line)}
.rc2 .ev b{display:block;font-size:8.4pt}.rc2 .ev small{font-size:6.8pt;color:var(--mute)}
.rc2 .pl{font:800 8.4pt 'DM Sans',sans-serif;border:.35mm solid var(--ink);padding:.6mm 2.2mm;min-width:12mm;text-align:center}
.rc2 .pl.g{background:#efbc2c}.rc2 .pl.s{background:#d5d9e3}
.rc2 .hp{display:grid;grid-template-columns:15mm 1fr 8mm;gap:2mm;align-items:center;font-size:7.6pt;min-height:4.6mm}
.rc2 .hp .tk{height:3mm;border:.3mm solid var(--ink);position:relative}.rc2 .hp .tk i{position:absolute;left:0;top:0;bottom:0}
.rc2 .hp b{text-align:right;font-variant-numeric:tabular-nums}
.rc2 .gp{display:grid;grid-template-columns:1.3fr 1.2fr .8fr .5fr .9fr 1.9fr;gap:0 2mm;align-items:center;min-height:9mm;border-bottom:.2mm solid var(--line);font-size:8pt}
.rc2 .gp.th{min-height:6mm;font:700 6.2pt 'Instrument Sans',sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);background:var(--tint);border-bottom:.3mm solid var(--ink)}
.rc2 .gp b{font-size:8.6pt}.rc2 .gp .cm{font-size:7.2pt;color:#2a3047;line-height:1.25}
.rc2 .rate{font-size:6.6pt;color:var(--mute);margin-top:.6mm}
.rc2 .note{flex:1;min-height:0}
.rc2 .ft{margin-top:auto}
.rc+.rc{margin-top:8mm}
@media print{.rc{break-after:page}.rc+.rc{margin-top:0}}
'''

def dots(n):
    return '<span class="dots r%d">' % n + ''.join('<i class="%s"></i>' % ('on' if k < n else '') for k in range(5)) + '</span>'

def crest():
    return '<svg width="42" height="42" viewBox="0 0 48 48" aria-label="Model College logo" style="display:block;flex:none"><path d="M4 44V24A20 20 0 0 1 24 4H44V44Z" fill="#0a7a4b"/><circle cx="33" cy="33" r="9" fill="#efbc2c"/></svg>'

def watermark():
    return '<svg class="wm" viewBox="0 0 48 48" aria-hidden="true"><path d="M4 44V24A20 20 0 0 1 24 4H44V44Z" fill="#0a7a4b"/><circle cx="33" cy="33" r="9" fill="#efbc2c"/></svg>'

def card_html(house='Emerald'):
    tots = [r[1] + r[2] + r[3] for r in ROWS]
    avg = sum(tots) / float(len(tots))
    g = grade(avg)
    head = ('<div class="tr th"><div>Subject</div><div class="n">CA 1<small>out of 20</small></div><div class="n">CA 2<small>out of 20</small></div><div class="n">Exam<small>out of 60</small></div><div class="n">Total<small>out of 100</small></div><div class="n">Grade</div><div class="n">Class avg</div><div class="n">Position</div><div style="padding-left:2mm">Teacher&rsquo;s comment</div></div>')
    rows = ''
    for r, t in zip(ROWS, tots):
        gg = grade(t)
        rows += ('<div class="tr"><div class="sub">%s</div><div class="n">%d</div><div class="n">%d</div><div class="n">%d</div><div class="tot">%d</div><div class="n"><span class="gd g%s" aria-label="Grade %s">%s</span></div><div class="n">%d</div><div class="n">%s</div><div class="cm">%s</div></div>'
                 % (r[0], r[1], r[2], r[3], t, gg, gg, gg, r[4], r[5], r[6]))
    traits = ''.join('<div class="tr2"><span>%s</span>%s</div>' % (n, dots(v)) for n, v in TRAITS)
    scale = ''.join('<span class="gd g%s">%s</span><span><b>%s</b> &nbsp;%s</span>' % (a, a, b, c) for a, b, c in SCALE)
    html = ('<div class="rc">' + watermark() +
      '<div class="hd"><div class="brand">' + crest() + '<div><div class="sch">Model College, Ikeja</div><div class="addr">Ikeja, Lagos State &middot; Learning for life</div></div></div>'
      '<div class="ttl"><div class="t">Termly report card</div><div class="s">First term &middot; 2026/2027 &middot; JSS 1A</div></div></div>'
      '<div class="top"><div class="photo">Pupil<br>photo</div>'
      '<div class="who"><div><div class="lb">Pupil</div><div class="nm">Fatima Abubakar</div></div><div class="fields">'
      '<div><span class="lb">Admission no.</span><b>MCI-26-003</b></div><div><span class="lb">Class</span><b>JSS 1A &middot; 26 pupils</b></div><div><span class="lb">House</span><b class="house"><i></i>' + house + '</b></div>'
      '<div><span class="lb">Class teacher</span><b>Mrs Okonkwo</b></div><div><span class="lb">Term ran</span><b>21/09 to 18/12/2026</b></div><div><span class="lb">Next term begins</span><b>11/01/2027</b></div></div></div>'
      '<div class="res"><div class="lb">Term result</div><div class="big">%.1f<small>%%</small></div><div class="row2"><div><span>Grade</span><b>%s</b></div><div><span>Position</span><b>5th of 26</b></div><div><span>Subjects</span><b>%d</b></div></div></div></div>' % (avg, g, len(ROWS)) +
      '<div class="tbl">' + head + rows + '</div>'
      '<div class="mid">'
      '<div class="box"><div class="lb">Attendance and focus</div><div class="att"><div><b>65</b><span>days open</span></div><div><b>61</b><span>present</span></div><div><b>4</b><span>absent</span></div><div><b>2</b><span>late</span></div></div><div class="bar"><i style="width:93.8%"></i></div><div style="display:flex;justify-content:space-between;font-size:7pt"><span>Present 93.8% of days</span><span class="lb">goal 93%</span></div><div class="tr2"><span>Strongest</span><b>Computer Studies &middot; 84</b></div><div class="tr2"><span>Focus next term</span><b>Agricultural Science &middot; 54</b></div></div>'
      '<div class="box"><div class="lb">Conduct and skills &middot; 1 to 5</div>' + traits + '</div>'
      '<div class="box"><div class="lb">Grading scale</div><div class="sc">' + scale + '</div></div></div>'
      '<div class="cm2"><div class="cbox"><div class="lb">Class teacher&rsquo;s comment</div><div class="typed">Fatima is a bright, eager pupil who leads group work well. Her Mathematics needs steady practice at home. Keep reading every day.</div><div class="lines"></div><div class="sign"><div>Mrs Okonkwo &middot; signature</div><div>Date</div></div></div>'
      '<div class="cbox"><div class="lb">Principal&rsquo;s remarks</div><div class="lines"></div><div class="sign"><div>Principal &middot; signature</div><div class="stamp">School<br>stamp</div></div></div></div>'
      '<div class="ft"><span><b>Parent or guardian:</b> sign and return this slip by 15/01/2027. &nbsp; ______________________</span><span class="id">MC-RC-26-1-003</span></div>'
      '</div>')
    return html


def page2(house='Emerald'):
    hon = ''.join('<div class="hon"><span class="md %s">%s</span><div><b>%s</b><small>%s</small></div><span class="lv">%s</span></div>' % (k, m, t, d, lv) for m, k, t, d, lv in HONOURS)
    acts = '<div class="at th"><div>Activity</div><div>Role</div><div>Day</div><div>Sessions</div><div>Performance</div><div>Supervisor&rsquo;s note</div></div>' + ''.join(
        '<div class="at"><b>%s</b><div>%s</div><div>%s</div><div>%s</div><div>%s<div class="rate">%s</div></div><div class="cm">%s</div></div>' % (n, r, d, ses, dots(v), ['', 'Needs help', 'Fair', 'Good', 'Very good', 'Excellent'][v], c) for n, r, d, ses, v, c in ACTS)
    sp = ''.join('<div class="ev"><div><b>%s</b><small>%s</small></div><span class="pl %s">%s</span></div>' % (e, d, k, pl) for e, d, pl, k in SPORTS)
    mx = max(x[1] for x in HOUSEPTS)
    hp = ''.join('<div class="hp"><span>%s</span><div class="tk"><i style="width:%d%%;background:%s"></i></div><b>%d</b></div>' % (n, round(v * 100.0 / mx), c, v) for n, v, c in HOUSEPTS)
    grp = '<div class="gp th"><div>Group or organisation</div><div>Office held</div><div>Joined</div><div>Hours</div><div>Contribution</div><div>Patron&rsquo;s note</div></div>' + ''.join(
        '<div class="gp"><b>%s</b><div>%s</div><div>%s</div><div>%d</div><div>%s<div class="rate">%s</div></div><div class="cm">%s</div></div>' % (n, r, j, h, dots(v), ['', 'Needs help', 'Fair', 'Good', 'Very good', 'Excellent'][v], c) for n, r, j, h, v, c in GROUPS)
    return ('<div class="rc rc2">' + watermark() +
      '<div class="hd2"><div class="brand">' + crest() + '<div><div class="sch">Model College, Ikeja</div><div class="s">Beyond the classroom</div></div></div><div><div class="t">Activities and honours</div><div class="s" style="text-align:right">First term &middot; 2026/2027 &middot; page 2 of 2</div></div></div>'
      '<div class="who2"><div><div class="lb">Pupil</div><div class="nm">Fatima Abubakar</div></div><div class="meta">MCI-26-003 &middot; JSS 1A &middot; House ' + house + '</div></div>'
      '<div class="stats"><div class="hot"><span class="lb">House points</span><b>38</b></div><div><span class="lb">Honours</span><b>4</b></div><div><span class="lb">Activities</span><b>3</b></div><div><span class="lb">Sports events</span><b>3</b></div><div><span class="lb">Groups</span><b>3</b></div></div>'
      '<div class="sec"><div class="lb">Honours and awards</div>' + hon + '</div>'
      '<div class="sec"><div class="lb">Extracurricular activities</div><div>' + acts + '</div></div>'
      '<div class="two"><div class="sec"><div class="lb">Sporting achievements</div>' + sp + '<div class="lb" style="margin-top:2mm">House standing &middot; this term</div>' + hp + '</div>'
      '<div class="sec"><div class="lb">Games master&rsquo;s remark</div><div class="typed">Fatima ran well on sports day and encourages her house. She should train for the 200 metres next term.</div><div class="lines note"></div><div class="sign"><div>Games master &middot; signature</div><div>Date</div></div></div></div>'
      '<div class="sec"><div class="lb">Groups and organisations</div><div>' + grp + '</div></div>'
      '<div class="ft"><span>Ratings: 1 needs help &middot; 2 fair &middot; 3 good &middot; 4 very good &middot; 5 excellent</span><span class="id">MC-RC-26-1-003 &middot; p2</span></div>'
      '</div>')

def standalone(house='Emerald'):
    css = CSS.replace('__HOUSE__', HOUSES[house])
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Termy report card draft</title><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=DM+Sans:wght@500;700;800&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">'
            '<style>body{margin:0}' + css + '</style></head><body class="rcpage">' + card_html(house) + page2(house) + '</body></html>')

if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
    os.makedirs(out, exist_ok=True)
    for h in HOUSES:
        open(os.path.join(out, 'report-card-draft-%s.html' % h.lower()), 'w').write(standalone(h))
    open(os.path.join(out, 'report-card-draft.html'), 'w').write(standalone('Emerald'))
    import base
    base.write('ReportCardDraft', 'Termy report card draft', CSS.replace('__HOUSE__', HOUSES['Emerald']), card_html('Emerald') + page2('Emerald'), '')
    # The board sits inside the shared app CSS, whose class names (.top, .hd, .nm...) clash with the card.
    # So the real card lives in an isolated iframe (srcdoc) and prints/renders exactly as the standalone file.
    import html as _h
    css_h = CSS.replace('__HOUSE__', HOUSES['Emerald'])
    doc = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Termy printable report card</title>'
           '<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=DM+Sans:wght@500;700;800&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">'
           '<style>body{margin:0}.rcboard{display:flex;gap:24px;padding:24px;background:#dfe3ee;width:1736px;box-sizing:border-box}.rcboard .rc{margin:0;flex:none}.rcboard .rc+.rc{margin-top:0}' + css_h + '.rcboard .rc+.rc{margin-top:0}</style></head><body class="rcpage"><div class="rcboard">' + card_html('Emerald') + page2('Emerald') + '</div></body></html>')
    frame = '<iframe title="Printable report card, page 1 and page 2" style="display:block;width:1736px;height:1171px;border:0;background:#dfe3ee" srcdoc="' + _h.escape(doc, quote=True) + '"></iframe>'
    base.write('TReportCard', 'Termy printable report card', 'body{margin:0;background:#dfe3ee}', frame, '')
    print('ok')
