"""Fees, Parent Connect, Homework and Admissions boards (desktop). Mirrors the mobile app demo data."""
from base import *

FEE_TOT = 185000
ITEMS = [('Tuition', 150000), ('Books and materials', 20000), ('Uniform and sports', 15000)]

def naira(n): return '&#8358;' + format(int(round(n)), ',')
def mil(n): return '&#8358;' + ('%.1f' % (n / 1e6)).rstrip('0').rstrip('.') + 'm'

def seed():
    P = {}
    for i in range(len(PUPILS)):
        k = (i * 7 + 3) % 10
        d = '%02d/09/2026' % (2 + i % 9)
        a = []
        if k < 4: a.append((d, FEE_TOT, 'Paystack link', 'PSK%d' % (4100 + i * 13)))
        elif k < 7:
            a.append((d, [60000, 90000, 120000][k - 4], 'Bank transfer', 'TRF%d' % (7200 + i * 11)))
            if k == 6: a.append(('21/10/2026', 30000, 'Receipt photo', 'RCT%d' % (300 + i)))
        P[i] = a
    return P
PAYS = seed()
def paid(i): return sum(x[1] for x in PAYS[i])
def bal(i): return FEE_TOT - paid(i)
def stat(i):
    b, p = bal(i), paid(i)
    return ('Paid', 't-gs') if b <= 0 else (('Part paid', 't-ys') if p > 0 else ('Unpaid', 't-rs'))
def parent(i): return ('Mr ' if i % 3 == 1 else 'Mrs ') + PUPILS[i].split(' ')[-1]
def opted(i): return i % 4 != 3
def wa(i): return i % 2 == 0
def counts():
    n = {'Paid': 0, 'Part paid': 0, 'Unpaid': 0}
    for i in range(len(PUPILS)): n[stat(i)[0]] += 1
    return n
TOTC = sum(paid(i) for i in range(len(PUPILS)))
SCH_EXP, SCH_COL = 118400000, 78400000
PC = round(100.0 * TOTC / (FEE_TOT * len(PUPILS)))

def tab(label, n, on=False): return '<span class="tab%s" style="pointer-events:none">%s%s</span>' % (' on' if on else '', label, (' <b>%s</b>' % n) if str(n) else '')
def sw(on): return '<span class="sw%s" role="img" aria-label="%s" style="display:inline-block"></span>' % (' on' if on else '', 'On' if on else 'Off')
def tsw(k):
    """Clickable switch bound to state key k (needs tlogic)."""
    return '<button type="button" class="{{c_%s}}" onClick="{{t_%s}}" role="switch" aria-pressed="{{p_%s}}" aria-label="{{l_%s}}" style="display:inline-block;cursor:pointer"></button>' % (k, k, k, k)
def tlogic(keys, extra=''):
    """DC logic with on/off state for each (key, label, start) and a toast."""
    init = ','.join('%s:%s' % (k, 'true' if on else 'false') for k, _, on in keys)
    labs = ','.join("%s:%r" % (k, l) for k, l, _ in keys)
    return ('class Component extends DCLogic {\n'
            'constructor(p){super(p);this.state={%s,toast:\'\'};this.L={%s};}\n'
            'flash(m){ this.setState({toast:m}); clearTimeout(this._t); this._t=setTimeout(()=>this.setState({toast:\'\'}),2600); }\n'
            'flip(k){ const v=!this.state[k]; this.setState({[k]:v}); this.flash(this.L[k]+(v?\': on.\':\': off.\')); }\n'
            'renderVals(){ const s=this.state,o={toast:s.toast};'
            'Object.keys(this.L).forEach(k=>{o[\'c_\'+k]=s[k]?\'sw on\':\'sw\';o[\'p_\'+k]=!!s[k];o[\'l_\'+k]=this.L[k]+(s[k]?\', on\':\', off\');o[\'t_\'+k]=()=>this.flip(k);});'
            '%s return o; }\n}' % (init, labs, extra))
TOAST = '<div class="toast" role="status" aria-live="polite" style="position:fixed" sc-if="{{toast}}"><i></i>{{toast}}</div>'
def hdr(cols, labels): return '<div class="tr hdr" role="row" style="--cols:%s">%s</div>' % (cols, ''.join('<span%s>%s</span>' % (' class="n"' if l.startswith('>') else '', l.lstrip('>')) for l in labels))
def av(n): return '<span class="av" style="width:30px;height:30px;font-size:11px">%s</span>' % initials(n)
def seg(items, on): return '<div class="seg" style="display:flex;gap:2px;margin:0">%s</div>' % ''.join('<span class="tab%s" style="pointer-events:none;flex:1;justify-content:center">%s</span>' % (' on' if x == on else '', x) for x in items)

# ---------------- admin: fees ----------------
def pupil_rows(page, tr_extra=''):
    cols = 'minmax(0,1.6fr) 110px 110px 110px 120px'
    out = hdr(cols, ['PUPIL', '>PAID', '>BALANCE', 'STATUS', ''])
    for i, n in enumerate(PUPILS):
        st = stat(i)
        out += ('<div class="tr" role="row" style="--cols:%s"><div class="pp">%s<a class="nm" href="%s.dc.html">%s</a></div><span class="n">%s</span><span class="n"><b>%s</b></span><span><span class="tag %s">%s</span></span><span style="text-align:right"><a href="%s.dc.html">%s</a></span></div>'
                % (cols, av(n), page, n, naira(paid(i)), naira(bal(i)) if bal(i) else '&#10003;', st[1], st[0], page, 'Open' if bal(i) == 0 else 'Record'))
    return out

def fees_admin():
    c = counts()
    cls = [(CLASSES[i], PC if i == 0 else min(98, 52 + (i * 13) % 41)) for i in range(18)]
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('COLLECTED', mil(SCH_COL), '66% of ' + mil(SCH_EXP), 'bl', icon='card', style='grid-column:span 3')
      + kpi('STILL OWED', '<span style="color:#b3261e">' + mil(SCH_EXP - SCH_COL) + '</span>', 'from 640 pupils', icon='alert', style='grid-column:span 3')
      + kpi('PAID IN FULL', '%d / %d' % (c['Paid'], len(PUPILS)), 'JSS 1A pupils', icon='check', style='grid-column:span 3')
      + kpi('PART PAYMENTS', str(c['Part paid']), 'JSS 1A, balance still open', 'nv2', icon='clock', style='grid-column:span 3')
      + '<div class="card" style="grid-column:span 4;padding:16px;display:flex;flex-direction:column;gap:6px;min-height:0"><span class="lb">PAID SO FAR, BY CLASS (%)</span><div class="scr" style="flex:1">' + hbars(cls, warn=60) + '</div></div>'
      + '<div class="card" style="grid-column:span 8;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>JSS 1A pupils</b><div class="tabs" style="margin:0">' + tab('All', len(PUPILS), True) + tab('Paid', c['Paid']) + tab('Part paid', c['Part paid']) + tab('Unpaid', c['Unpaid']) + '</div></div><div class="scr" style="flex:1"><div class="tb">' + pupil_rows('AFee') + '</div></div></div>'
      '</div>')
    screen('AFees', 'admin', 'AFees', 'MONEY <i>/</i> FIRST TERM 2026/2027', 'Fees',
           '<a class="btn gh" href="AFee.dc.html">Fee schedule</a><a class="btn" href="AParents.dc.html">' + ic('msg', 16) + 'Remind all who owe</a>', body)

def statement(name, role, active, back):
    i = 3
    b, p = bal(i), paid(i)
    pc = round(100.0 * p / FEE_TOT)
    st = stat(i)
    pays = ''.join('<div class="tr" role="row" style="--cols:112px 110px minmax(0,1fr) 90px"><span class="q">%s</span><span class="n"><b>%s</b></span><span>%s</span><span class="q">%s</span></div>' % (d, naira(a), m, r) for d, a, m, r in PAYS[i]) or '<div class="tr" style="--cols:1fr"><span class="sub">No payment yet this term.</span></div>'
    items = ''.join('<div style="display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px solid #e6ebf7"><span>%s</span><b>%s</b></div>' % (a, naira(b2)) for a, b2 in ITEMS) + '<div style="display:flex;justify-content:space-between;padding:10px 0 0"><b>Total</b><b>%s</b></div>' % naira(FEE_TOT)
    form = ('<div class="card" style="padding:16px;display:flex;flex-direction:column;gap:10px"><b style="font-size:16px">Record a payment</b>' + seg(['Paystack link', 'Bank transfer', 'Cash', 'Receipt photo'], 'Receipt photo') +
            '<div style="display:flex;gap:12px;align-items:stretch"><div style="flex:none;width:150px;height:96px;border:2px dashed #c9d2e8;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;color:#5b6670;font-size:12px;text-align:center">' + ic('import', 20) + 'Photo of the<br>parent&rsquo;s receipt</div>'
            '<div style="flex:1;display:flex;flex-direction:column;gap:6px"><label class="fl" style="font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670">AMOUNT PAID (&#8358;)</label><input class="in" value="20,000" aria-label="Amount paid" style="height:40px"><span class="sub">Read it off the receipt and type it in.</span></div></div>'
            '<div style="display:flex;gap:8px"><span class="btn" style="flex:1;pointer-events:none">Save payment</span><span class="btn gh" style="pointer-events:none">Cancel</span></div></div>')
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr);align-content:start">'
      '<div class="card" style="grid-column:span 5;padding:18px;display:flex;flex-direction:column;gap:8px"><div style="display:flex;justify-content:space-between;align-items:center"><span class="lb">BALANCE</span><span class="tag %s">%s</span></div><div class="big x">%s</div><div class="bar %s"><i style="width:%d%%"></i></div><span class="sub">Paid %s of %s</span>'
      '<div style="display:flex;gap:8px;margin-top:6px"><a class="btn gh" href="%s.dc.html">%s Remind parent</a><a class="btn gh" href="ParentPage.dc.html">%s See parent page</a></div></div>' % (st[1], st[0], naira(b), '' if pc else 'r1', max(pc, 2), naira(p), naira(FEE_TOT), 'AParents' if role == 'admin' else name, ic('msg', 16), ic('globe', 16)) +
      '<div class="card" style="grid-column:span 7;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>Payments</b><span class="tag t-n">%d</span></div><div class="tb">%s</div><div style="padding:14px 16px;border-top:2px solid #d9e0f2;margin-top:auto"><span class="lb">WHAT THEY PAY FOR</span>%s</div></div>' % (len(PAYS[i]), pays, items) +
      '<div style="grid-column:span 5">' + form + '</div>'
      '<div class="card" style="grid-column:span 7;padding:16px;display:flex;flex-direction:column;gap:8px"><span class="lb">HOW PARENTS PAY</span><div style="display:flex;gap:10px;align-items:flex-start">' + sq('card', 'gd', 15) + '<span style="font-size:14px;line-height:20px">Parents pay from their <b>Parent Connect</b> page by Paystack (card, bank transfer or USSD), in one go or in parts. Cash, bank transfers and receipts are recorded here by the teacher or the bursar.</span></div><span class="sub">Demo: Paystack is not connected yet, so nothing is charged.</span></div>'
      '</div>')
    screen(name, role, active, 'FEES <i>/</i> JSS 1A', PUPILS[i], '<a class="btn gh" href="%s.dc.html">Back to the list</a><a class="btn" href="%s.dc.html">%s Record payment</a>' % (back, name, ic('card', 16)), body)

def fees_teacher():
    c = counts()
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('COLLECTED', mil(TOTC), '%d%% of %s' % (PC, mil(FEE_TOT * len(PUPILS))), 'bl', icon='card', style='grid-column:span 4')
      + kpi('STILL OWED', '<span style="color:#b3261e">' + mil(FEE_TOT * len(PUPILS) - TOTC) + '</span>', 'from %d pupils' % (len(PUPILS) - c['Paid']), icon='alert', style='grid-column:span 4')
      + kpi('PAID IN FULL', '%d / %d' % (c['Paid'], len(PUPILS)), 'pupils in JSS 1A', 'nv2', icon='check', style='grid-column:span 4')
      + '<div class="card" style="grid-column:span 12;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>JSS 1A pupils</b><div class="tabs" style="margin:0">' + tab('All', len(PUPILS), True) + tab('Paid', c['Paid']) + tab('Part paid', c['Part paid']) + tab('Unpaid', c['Unpaid']) + '</div></div><div class="scr" style="flex:1"><div class="tb">' + pupil_rows('TFee').replace('Record</a>', 'Add receipt</a>') + '</div></div></div></div>')
    screen('TFees', 'teacher', 'TFees', 'MY CLASS <i>/</i> FIRST TERM', 'Fees', '<a class="btn" href="TFee.dc.html">' + ic('import', 16) + 'Add a receipt photo</a>', body)

# ---------------- parent connect ----------------
def digest_bubble():
    return ('<div style="background:#efeae2;padding:12px;display:flex;flex-direction:column;gap:6px"><div style="display:flex;align-items:center;gap:10px;padding-bottom:8px;border-bottom:1px solid rgba(0,0,0,.06)"><span class="av" style="background:#0a7a4b;color:#fff">MC</span><div><b>Model College via Termy</b><div class="sub" style="font-size:12px">Business account</div></div></div>'
            '<div style="font-size:11px;color:#5b6670">To Mrs Abubakar &middot; weekly digest</div><div style="background:#fff;border-radius:4px 14px 14px 14px;padding:10px 12px;font-size:14px;line-height:20px;max-width:380px;box-shadow:0 1px 1px rgba(0,0,0,.06)">Hello Mrs Abubakar. Here is <b>Fatima&rsquo;s week</b> at Model College (9 to 13 Nov).<br><br><b>Attendance:</b> 3 of 5 days (2 absent, 1 late)<br><b>Homework due:</b> Mathematics (Fri 20/11), Basic Science (Mon 23/11)<br><b>School fees:</b> ' + naira(bal(2)) + ' left. Pay in your parent page: <u>Open pay link</u><br><br>Reply STOP to turn these messages off.<div style="text-align:right;font-size:11px;color:#5b6670">15:00 <span style="color:#34b7f1">&#10003;&#10003;</span></div></div></div>')

def parents_admin():
    opt = sum(1 for i in range(len(PUPILS)) if opted(i))
    GO = [('Weekly digest', 'Attendance, homework due and fee balance, Fridays 15:00'), ('Late and absent alerts', 'Sent after the register is saved'), ('Fee reminders', 'Only for parents with a balance')]
    goes = ''.join('<div style="display:flex;align-items:center;gap:12px;padding:8px 16px;border-top:1px solid #e6ebf7"><div style="flex:1"><b>%s</b><div class="sub">%s</div></div>%s</div>' % (t, s, tsw('g%d' % k)) for k, (t, s) in enumerate(GO))
    cols = 'minmax(0,1.3fr) minmax(0,1.3fr) 110px 100px'
    rows = hdr(cols, ['PARENT', 'CHILD', 'CHANNEL', '>ON'])
    for i, n in enumerate(PUPILS[:14]):
        o = opted(i)
        rows += '<div class="tr" role="row" style="--cols:%s"><div class="pp">%s<b>%s</b></div><span class="q">%s</span><span>%s</span><span class="n">%s</span></div>' % (cols, av(parent(i).split(' ', 1)[1]), parent(i), n, ('WhatsApp' if wa(i) else 'SMS') if o else '<span class="tag t-n">In-app only</span>', tsw('p%d' % i))
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('OPTED IN FOR MESSAGES', '478', 'of 640 parents. Only they get messages.', 'bl', icon='msg', style='grid-column:span 4')
      + kpi('LAST DIGEST', 'Fri 13/11', 'at 15:00, to 478 parents', icon='cal', style='grid-column:span 4')
      + kpi('PAY LINK OPENED', '212', 'parents this term', 'nv2', icon='card', style='grid-column:span 4')
      + '<div style="grid-column:span 5;display:flex;flex-direction:column;gap:14px;min-height:0"><div class="card" style="padding:0"><div class="ch"><b>What goes out</b></div>' + goes + '</div><div class="card" style="flex:1;min-height:0;display:flex;flex-direction:column"><div class="ch"><b>Weekly digest preview</b><span class="tag t-n">Demo</span></div><div class="scr" style="flex:1">' + digest_bubble() + '</div></div></div>'
      '<div class="card" style="grid-column:span 7;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>JSS 1A parents</b><span class="tag t-n">%d of %d opted in</span></div><div class="scr" style="flex:1"><div class="tb">%s</div></div></div>' % (opt, len(PUPILS), rows) +
      '</div>')
    screen('AParents', 'admin', 'AParents', 'MONEY AND INTAKE <i>/</i> PARENT CONNECT', 'Parents',
           '<a class="btn gh" href="ParentPage.dc.html">See what a parent sees</a><a class="btn" href="AParents.dc.html">' + ic('msg', 16) + 'Send digest now</a>', body + TOAST,
           logic=tlogic([('g%d' % k, GO[k][0], True) for k in range(3)] + [('p%d' % q, parent(q) + ', messages', opted(q)) for q in range(14)]))

def parent_page():
    i = 2; b = bal(i); st = stat(i)
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']; col = ['#0a7a4b', '#0a7a4b', '#b3261e', '#b3261e', '#efbc2c']
    att = ''.join('<div style="flex:1;text-align:center"><i style="display:block;height:34px;background:%s"></i><div class="sub" style="margin-top:4px">%s</div></div>' % (c, d) for c, d in zip(col, days))
    hw = ''.join('<div style="display:flex;align-items:center;gap:12px;padding:12px 16px;border-top:1px solid #e6ebf7">%s<div style="flex:1"><b>%s</b><div class="sub">%s</div></div><span class="tag t-n">%s</span></div>' % (sq('pen', 't', 15), s, t, d) for s, t, d in [('Mathematics', 'Exercise 5.2, questions 1 to 10', 'Fri 20/11'), ('Basic Science', 'Draw and label the parts of a plant', 'Mon 23/11')])
    inner = ('<div class="app"><div class="top"><div style="display:flex;align-items:center;gap:16px"><a href="AParents.dc.html" aria-label="Back to Parent Connect" style="display:block"><img src="' + LOGO + '" alt="Termy" style="height:30px;width:auto;display:block"></a><span style="width:2px;height:26px;background:#d9e0f2"></span><div style="display:flex;align-items:center;gap:10px">' + SCHOOL + '<span class="sch">Model College, Ikeja</span></div></div><div style="display:flex;align-items:center;gap:12px"><span class="chip gold">PARENT VIEW</span><span class="who"><b>Mrs Abubakar</b><span>Parent of Fatima, JSS 1A</span></span></div></div>'
      '<main class="main" style="padding:22px 60px;gap:16px"><div class="hd"><div><div class="eb">MRS ABUBAKAR&rsquo;S PAGE</div><h1 class="t">Fatima&rsquo;s week</h1></div><div class="acts"><a class="btn gh" href="AParents.dc.html">Back to admin</a></div></div>'
      '<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:auto auto;align-content:start;gap:14px">'
      '<div class="card" style="padding:20px;display:flex;flex-direction:column;gap:8px"><div style="display:flex;justify-content:space-between;align-items:center"><span class="lb">SCHOOL FEES, FIRST TERM</span><span class="tag ' + st[1] + '">' + st[0] + '</span></div><div class="big x">' + naira(b) + '</div><span class="sub">left to pay of ' + naira(FEE_TOT) + '. Part payments are fine.</span><span class="btn" style="margin-top:8px;pointer-events:none">' + ic('card', 16) + 'Pay with Paystack</span><span class="sub">Demo: Paystack is not connected yet, so nothing is charged.</span></div>'
      '<div class="card" style="padding:20px;display:flex;flex-direction:column;gap:10px"><span class="lb">ATTENDANCE, 9 TO 13 NOV</span><div style="display:flex;gap:8px">' + att + '</div><span class="sub">Present 2 days, absent 2, late 1.</span></div>'
      '<div class="card" style="padding:0"><div class="ch"><b>Homework to hand in</b><span class="tag t-ys">2</span></div>' + hw + '</div>'
      '<div class="card" style="padding:0"><div class="ch"><b>Messages from school</b></div><div style="display:flex;align-items:center;gap:12px;padding:12px 16px;border-top:1px solid #e6ebf7"><div style="flex:1"><b>Send me updates</b><div class="sub">{{subU}}</div></div>' + tsw('upd') + '</div><div style="display:flex;align-items:center;gap:12px;padding:12px 16px;border-top:1px solid #e6ebf7"><div style="flex:1"><b>Use WhatsApp</b><div class="sub">{{subW}}</div></div>' + tsw('wa') + '</div><div class="sub" style="padding:10px 16px;border-top:1px solid #e6ebf7">By switching on you agree that Model College may message this number about Fatima. Reply STOP any time.</div></div>'
      '</div></main>' + TOAST + '</div>')
    write('ParentPage', 'Termy Parent page', '', inner, tlogic([('upd', 'Send me updates', True), ('wa', 'Use WhatsApp', True)], "o.subU=s.upd?(s.wa?'On. Weekly digest, absence alerts and fee reminders by WhatsApp.':'On. Weekly digest, absence alerts and fee reminders by SMS.'):'Off. Termy will not message you. You can still see everything on this page.';o.subW=s.wa?'On. Messages come by WhatsApp.':'Off. Messages come by SMS.';"))

# ---------------- homework ----------------
HW = [('Mathematics', 'Exercise 5.2, questions 1 to 10', 'Fri 20/11', 17), ('English', 'Write 10 sentences using the new words', 'Thu 19/11', 22), ('Basic Science', 'Draw and label the parts of a plant', 'Mon 23/11', 6)]
def homework():
    cards = ''.join('<div class="card" style="padding:16px;display:flex;flex-direction:column;gap:6px"><div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:16px">%s</b><span class="tag t-n">Due %s</span></div><span class="sub">%s</span><div class="bar %s" style="margin-top:4px"><i style="width:%d%%"></i></div><span class="sub">%d of 26 handed in</span></div>' % (s, d, t, 'g1' if n >= 21 else ('' if n >= 10 else 'r1'), round(100.0 * n / 26), n) for s, t, d, n in HW)
    names = ''.join('<div class="tr" role="row" style="--cols:minmax(0,1fr) 80px"><div class="pp">%s<span>%s</span></div><span class="n">%s</span></div>' % (av(n), n, sw(i % 3 != 1)) for i, n in enumerate(PUPILS[:9]))
    form = ('<div class="card" style="padding:16px;display:flex;flex-direction:column;gap:10px"><b style="font-size:16px">Set homework</b>' + seg(['Mathematics', 'English', 'Basic Science', 'Civic Education'], 'Mathematics') +
            '<label class="fl" style="font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670">WHAT TO DO</label><input class="in" value="Read chapter 4" aria-label="What to do" style="height:40px"><label class="fl" style="font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670">HAND IN BY</label>' + seg(['Wed 18/11', 'Thu 19/11', 'Fri 20/11', 'Mon 23/11'], 'Mon 23/11') +
            '<span class="btn" style="pointer-events:none;margin-top:4px">Set homework</span><span class="sub">Parents see it in their page and in the Friday digest.</span></div>')
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:minmax(0,1fr)">'
      '<div style="grid-column:span 5;display:flex;flex-direction:column;gap:12px;min-height:0;overflow:auto">' + cards + '</div>'
      '<div style="grid-column:span 7;display:flex;flex-direction:column;gap:14px;min-height:0"><div class="card" style="display:flex;flex-direction:column;min-height:0;flex:1"><div class="ch"><b>Mathematics: who handed in</b><span class="tag t-gs">17 of 26</span></div><div class="scr" style="flex:1"><div class="tb">' + names + '</div></div></div>' + form + '</div></div>')
    screen('THomework', 'teacher', 'THomework', 'JSS 1A <i>/</i> HOMEWORK', 'Homework', '<a class="btn" href="THomework.dc.html">' + ic('uplus', 16) + 'Set homework</a>', body)

# ---------------- admissions ----------------
ADM = [('Tobiloba Adeyinka', 'JSS 1', '0803 555 0141', 0, '16/11'), ('Zainab Garba', 'JSS 1', '0805 555 0188', 0, '16/11'), ('Obinna Eze', 'JSS 2', '0802 555 0120', 1, '12/11'), ('Amara Nwosu', 'SS 1', '0807 555 0177', 1, '11/11'),
       ('Daniel Ojo', 'JSS 1', '0803 555 0102', 2, '09/11'), ('Halima Sani', 'SS 1', '0809 555 0165', 2, '06/11'), ('Ifeanyi Okoro', 'JSS 1', '0803 555 0194', 3, '04/11'), ('Grace Bassey', 'JSS 2', '0806 555 0133', 3, '02/11'), ('Kunle Balogun', 'SS 1', '0805 555 0111', -1, '30/10')]
def admissions():
    stages = [('Applied', 't-n'), ('Test booked', 't-ys'), ('Offered', 't-b'), ('Accepted', 't-gs')]
    nxt = ['Book entrance test', 'Make an offer', 'Mark as accepted', 'Enrol in a class']
    cols = ''
    for k, (lab, tc) in enumerate(stages):
        items = [a for a in ADM if a[3] == k]
        cards = ''.join('<div class="card" style="padding:12px 14px;display:flex;flex-direction:column;gap:4px"><div class="pp">%s<b>%s</b></div><span class="sub">Applying for %s &middot; %s</span><span class="sub">%s</span><a href="AAdmissions.dc.html" style="color:#2746fb;font-weight:600;font-size:13px;text-decoration:none;margin-top:2px">%s &rarr;</a></div>' % (av(n), n, c, d, ph, nxt[k]) for n, c, ph, s, d in items)
        cols += '<div style="grid-column:span 3;display:flex;flex-direction:column;gap:10px;min-height:0"><div style="display:flex;justify-content:space-between;align-items:center;padding:0 2px"><span class="tag %s">%s</span><b>%d</b></div>%s</div>' % (tc, lab, len(items), cards)
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('APPLICATIONS', '9', '2027 intake', 'bl', icon='users', style='grid-column:span 4')
      + kpi('ACCEPTED', '<span style="color:#0a7a4b">2</span>', 'ready to enrol', icon='check', style='grid-column:span 4')
      + kpi('DECLINED', '1', 'not taken this intake', 'nv2', icon='alert', style='grid-column:span 4')
      + '<div class="scr" style="grid-column:span 12;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:14px;align-content:start">' + cols + '</div></div>')
    screen('AAdmissions', 'admin', 'AAdmissions', 'MONEY AND INTAKE <i>/</i> 2027 INTAKE', 'Admissions',
           '<a class="btn gh" href="AAdmissions.dc.html">' + ic('globe', 16) + 'Copy application link</a><a class="btn" href="AAdmissions.dc.html">' + ic('uplus', 16) + 'Add applicant</a>', body)


# ---------------- staff pay (records only) ----------------
XT = [('Mrs Folake Bamgbose', 'Bursar'), ('Mr Sunday Eze', 'Security'), ('Mr Musa Danladi', 'Driver'), ('Mrs Agnes Obi', 'Cleaner'), ('Mr Peter Okoro', 'Lab assistant'), ('Miss Joy Amadi', 'Librarian')]
STAFF = [(t[0], 'Teacher, ' + t[2], 150000 + (i * 9000) % 60000) for i, t in enumerate(TEACHERS[:18])] + [(n, r, 70000 + i * 6000) for i, (n, r) in enumerate(XT)]
def sp_recorded(i): return i % 8 != 5   # October: three staff not yet recorded

def staff_pay():
    rec = sum(STAFF[i][2] for i in range(len(STAFF)) if sp_recorded(i)); n = sum(1 for i in range(len(STAFF)) if sp_recorded(i)); left = len(STAFF) - n
    cols = 'minmax(0,1.4fr) minmax(0,1.1fr) 110px 200px 120px'
    rows = hdr(cols, ['STAFF', 'ROLE', '>PAID', 'DATE AND METHOD', 'STATUS'])
    for i, (nm_, role, sal) in enumerate(STAFF):
        ok = sp_recorded(i)
        rows += ('<div class="tr" role="row" style="--cols:%s"><div class="pp">%s<a class="nm" href="AStaffPay.dc.html">%s</a></div><span class="q">%s</span><span class="n"><b>%s</b></span><span class="q">%s</span><span><span class="tag %s">%s</span></span></div>'
                 % (cols, av(nm_), nm_, role, naira(sal), '27/10/2026 &middot; Bank transfer' if ok else '&mdash;', 't-gs' if ok else 't-rs', 'Recorded' if ok else 'Not recorded'))
    how = ''.join('<div style="display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-top:1px solid #e6ebf7">%s<div><b>%s</b><div class="sub">%s</div></div></div>' % (sq(ik, 't', 15), t, d) for ik, t, d in
        [('pen', 'By hand', 'Open a staff member, tap Record payment, enter the amount, date and method.'), ('sheet', 'Excel or CSV', 'Save your sheet as CSV. Termy finds each staff name and amount and shows you the match before saving.'), ('import', 'Bank statement', 'Export the statement as CSV from your bank. Transfers to staff are matched by name; other rows are skipped.'), ('globe', 'Live bank link', 'Needs a bank partner and a licence route. Not yet.')])
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('RECORDED, OCTOBER', mil(rec), '%d of %d staff' % (n, len(STAFF)), 'bl', icon='check', style='grid-column:span 4')
      + kpi('NOT RECORDED', '<span style="color:#b3261e">%d</span>' % left, 'staff, still to add', icon='alert', style='grid-column:span 4')
      + kpi('RECORDS, NOT PAYROLL', 'No money moves', 'Termy keeps the record only', 'nv2', icon='card', style='grid-column:span 4')
      + '<div class="card" style="grid-column:span 8;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>Staff</b><div class="tabs" style="margin:0">' + tab('September', '', False) + tab('October', '', True) + tab('November', '', False) + '</div></div><div class="scr" style="flex:1"><div class="tb">' + rows + '</div></div></div>'
      + '<div class="card" style="grid-column:span 4;padding:16px;overflow:auto"><b style="font-size:16px">Add payments</b><div class="sub" style="margin:4px 0 8px">Four ways, all optional.</div>' + how + '</div></div>')
    screen('AStaffPay', 'admin', 'AStaffPay', 'MONEY AND INTAKE <i>/</i> STAFF PAY', 'Staff pay', '<a class="btn gh" href="AStaffPay.dc.html">Record by hand</a><a class="btn" href="AStaffImport.dc.html">' + ic('import', 16) + 'Import payments</a>', body)

def staff_import():
    R = [('27/10/2026,TRF TO Ibrahim Lawal SALARY OCT,"159,000"', 1, 159000, 'Replaces'), ('27/10/2026,TRF TO Segun Adeyemi SALARY OCT,"186,000"', 3, 186000, 'Ready'), ('27/10/2026,TRF TO Agnes Obi SALARY OCT,"88,000"', 21, 88000, 'Ready'),
         ('27/10/2026,TRF TO Peter Okoro SALARY OCT,"94,000"', 22, 94000, 'Ready'), ('28/10/2026,POS PURCHASE CHICKEN REPUBLIC,"7,500"', -1, 7500, 'Skipped'), ('28/10/2026,TRF TO Folake Bamgbose SALARY OCT,"70,000"', 18, 70000, 'Ready')]
    cols = 'minmax(0,1.6fr) minmax(0,1.3fr) 120px 110px'
    rows = hdr(cols, ['ROW IN THE FILE', 'MATCHED TO', '>AMOUNT', 'RESULT'])
    for line, i, amt, res in R:
        who = STAFF[i][0] if i >= 0 else 'No match'
        rows += '<div class="tr" role="row" style="--cols:%s"><span class="q">%s</span><b>%s</b><span class="n">%s</span><span><span class="tag %s">%s</span></span></div>' % (cols, line, who, naira(amt) if i >= 0 else '&mdash;', {'Ready': 't-gs', 'Replaces': 't-ys', 'Skipped': 't-n'}[res], res)
    steps = '<div class="steps" style="margin-bottom:0"><div class="step done"><i>&#10003;</i>Choose</div><div class="step on"><i>2</i>Check</div><div class="step"><i>3</i>Done</div></div>'
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto auto minmax(0,1fr)">'
      '<div style="grid-column:span 12">' + steps + '</div>'
      + kpi('MATCHED', '5', 'of 6 rows', 'bl', icon='check', style='grid-column:span 4')
      + kpi('SKIPPED', '<span style="color:#b3261e">1</span>', 'no staff name found', icon='alert', style='grid-column:span 4')
      + kpi('RECORDING INTO', 'October', 'sample bank statement', 'nv2', icon='cal', style='grid-column:span 4')
      + '<div class="card" style="grid-column:span 12;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>Check the match</b><span class="tag t-ys">1 already recorded, it will be replaced</span></div><div class="scr" style="flex:1"><div class="tb">' + rows + '</div></div></div></div>')
    screen('AStaffImport', 'admin', 'AStaffPay', 'STAFF PAY <i>/</i> IMPORT', 'Import payments', '<a class="btn gh" href="AStaffPay.dc.html">Back</a><a class="btn" href="AStaffPay.dc.html">Record 5 payments</a>', body)

# ---------------- online test (CBT) ----------------
CBT_Q = [('o', 'Choose the word that is opposite in meaning to \'ancient\'.', 2), ('o', 'Which of these is a proper noun?', 2), ('f', 'She ____ to school every day.', 2), ('t', 'Write a letter to your friend telling him about your first term at school.', 15), ('t', 'Explain the difference between a simile and a metaphor, with one example each.', 10)]
def cbt_state(i):
    """(tag text, tag class, score text) for pupil i: 14 handed in, 9 fully marked, 5 to mark."""
    if i >= 14: return ('Not started', 't-ys', '-')
    if i >= 9: return ('3 to mark', 't-k', '4 + ?')
    return ('Marked', 't-gs', '%d / 31' % (14 + (i * 7) % 11))
def cbt_teacher():
    rows = ''.join('<div class="tr" role="row" style="--cols:minmax(0,1fr) 110px 110px"><div class="pp">%s<span>%s</span></div><span class="n">%s</span><span class="n"><span class="tag %s">%s</span></span></div>' % (av(n), n, cbt_state(i)[2], cbt_state(i)[1], cbt_state(i)[0]) for i, n in enumerate(PUPILS))
    settings = ('<div class="card" style="padding:16px;display:flex;flex-direction:column;gap:10px"><div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:16px">Test settings</b><span class="tag t-ys">Closed</span></div>'
        '<label class="fl" style="font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670">TIME LIMIT</label>' + seg(['15 min', '30 min', '45 min', '60 min'], '30 min') +
        ''.join('<div style="display:flex;align-items:center;gap:12px;padding:8px 0;border-top:1px solid #e6ebf7"><div style="flex:1"><b>%s</b><div class="sub">%s</div></div>%s</div>' % (a, b, sw(True)) for a, b in [('Shuffle the questions', 'Each pupil sees a different order'), ('One try only', 'A pupil cannot start it twice'), ('Show the score at the end', 'Objective marks only. Theory waits for you.')]) +
        '<span class="btn" style="pointer-events:none;margin-top:4px">Open the test</span><a class="btn gh" href="PupilTest.dc.html">Preview as a pupil</a><span class="sub">Class code JSS1A-ENG. Objective questions mark themselves.</span></div>')
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('HANDED IN', '14 / 26', 'pupils in JSS 1A', 'bl', icon='check', style='grid-column:span 4')
      + kpi('TO MARK', '5', 'pupils need theory marks', icon='file', style='grid-column:span 4')
      + kpi('CLASS AVERAGE', '19.1 / 31', '9 fully marked', 'nv2', icon='chart', style='grid-column:span 4')
      + '<div class="card" style="grid-column:span 7;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>English first term exam: results</b><div class="tabs" style="margin:0">' + tab('All', 26, True) + tab('To mark', 5) + tab('Not started', 12) + '</div></div><div class="scr" style="flex:1"><div class="tb">' + rows + '</div></div></div>'
      '<div style="grid-column:span 5;display:flex;flex-direction:column;gap:14px;min-height:0;overflow:auto">' + settings + '</div></div>')
    screen('TCbt', 'teacher', 'TCbt', 'MY CLASS <i>/</i> ONLINE TEST', 'Online test', '<a class="btn gh" href="TExams.dc.html">Edit questions</a><a class="btn" href="TCbtMark.dc.html">' + ic('pen', 16) + 'Mark answers</a>', body)
def cbt_mark():
    ans = ['A. modern', 'B. Lagos', 'to school', 'Dear Tunde, school has been fun this term and I miss you. We learnt a lot of new words and I made friends.', 'A simile uses like or as. A metaphor says one thing is another.']
    cards = ''
    for k, (t, x, m) in enumerate(CBT_Q):
        tg = {'o': ('OBJECTIVE', 't-b'), 'f': ('FILL IN THE GAP', 't-ys'), 't': ('THEORY', 't-k')}[t]
        if t == 'o': tail = '<span class="tag t-gs">Right. %d of %d</span>' % (m, m)
        else: tail = '<label class="sub" style="font-weight:600">Your mark out of %d <input class="in" value="" aria-label="Mark for question %d" style="width:64px;height:40px;text-align:center;padding:0;font-weight:700;margin-left:6px"></label>' % (m, k + 1)
        cards += '<div class="card" style="padding:14px;display:flex;flex-direction:column;gap:6px;flex-shrink:0"><div style="display:flex;align-items:center;gap:10px"><b style="font-size:18px">Q%d</b><span class="tag %s">%s</span><span class="sub" style="margin-left:auto">%d marks</span></div><div>%s</div><div class="card" style="padding:10px;background:#f4f6fc;box-shadow:none">%s</div>%s</div>' % (k + 1, tg[1], tg[0], m, x, ans[k], tail)
    side = ('<div style="grid-column:span 4;display:flex;flex-direction:column;gap:14px">' + kpi('SCORE SO FAR', '4 / 31', '3 still to mark', 'bl', icon='grade') + kpi('TIME USED', '21:10', 'of 30 min', icon='clock') +
        '<div class="card" style="padding:16px;display:flex;flex-direction:column;gap:8px"><b>Next to mark</b>' + ''.join('<div style="display:flex;align-items:center;gap:10px;padding:6px 0;border-top:1px solid #e6ebf7">%s<span>%s</span></div>' % (av(PUPILS[i]), PUPILS[i]) for i in range(9, 14)) + '<span class="btn" style="pointer-events:none;margin-top:4px">Save marks</span></div></div>')
    body = '<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:minmax(0,1fr)"><div style="grid-column:span 8;display:flex;flex-direction:column;gap:12px;min-height:0;overflow:auto">' + cards + '</div>' + side + '</div>'
    screen('TCbtMark', 'teacher', 'TCbt', 'ONLINE TEST <i>/</i> MARKING', PUPILS[10], '<a class="btn gh" href="TCbt.dc.html">Back to results</a>', body)
PT_CSS = (".opt{display:flex;align-items:center;gap:12px;width:100%;padding:14px 16px;font:600 16px 'Instrument Sans',system-ui,sans-serif;text-align:left;color:#0d1330;"
          "border-radius:12px;border:2px solid #d9e0f2;background:#fff;cursor:pointer;transition:border-color .2s,background .2s}"
          ".opt b{width:22px;flex:none}.opt:hover{border-color:#9fb0ff}.opt.on{border-color:#1f3dff;background:#eef1ff}"
          ".qnav{display:flex;gap:8px}.qc{width:38px;height:38px;border:2px solid #d9e0f2;background:#fff;color:#0d1330;font:700 15px 'DM Sans',sans-serif;cursor:pointer;border-radius:10px;padding:0}"
          ".qc.dn{background:#eef1ff;border-color:#9fb0ff}.qc.on{background:#0d1330;border-color:#0d1330;color:#fff}")
PT_LOGIC = """const QS=[
{t:'Which word in this sentence is a verb? "The boys kicked the ball."',o:['boys','kicked','ball','The'],m:2},
{t:'Which of these is a proper noun?',o:['city','Lagos','river','school'],m:2},
{t:'Choose the correct word: "She ___ to school every day."',o:['go','goes','going','gone'],m:2},
{t:'Which word means the opposite of "brave"?',o:['cowardly','strong','kind','bold'],m:2},
{t:'Which sentence is written correctly?',o:['we likes football.','We like football.','we like Football','We likes football'],m:2}];
class Component extends DCLogic {
constructor(p){super(p);this.state={q:0,ans:[-1,-1,-1,-1,-1]};}
renderVals(){const s=this.state,q=QS[s.q],ans=s.ans,n=QS.length;
return {eb:'ENGLISH \\u00b7 JSS 1A \\u00b7 QUESTION '+(s.q+1)+' OF '+n,qt:q.t,marks:q.m+' marks',barw:'width:'+Math.round((s.q+1)/n*100)+'%',
prog:ans.filter(a=>a>=0).length+' of '+n+' answered',
opts:q.o.map((t,j)=>({l:'ABCD'[j],t:t,cls:ans[s.q]===j?'opt on':'opt',pr:ans[s.q]===j,pick:()=>{const a=this.state.ans.slice();a[this.state.q]=j;this.setState({ans:a});}})),
nav:QS.map((x,i)=>({n:String(i+1),cls:i===s.q?'qc on':(ans[i]>=0?'qc dn':'qc'),lab:'Question '+(i+1)+(ans[i]>=0?', answered':', not answered'),go:()=>this.setState({q:i})})),
hasPrev:s.q>0,notLast:s.q<n-1,last:s.q===n-1,
prev:()=>this.setState({q:Math.max(0,this.state.q-1)}),next:()=>this.setState({q:Math.min(n-1,this.state.q+1)})};}
}"""
def pupil_test():
    inner = ('<div class="app"><div class="top"><div style="display:flex;align-items:center;gap:16px"><a href="TCbt.dc.html" aria-label="Back to teacher view" style="display:block"><img src="' + LOGO + '" alt="Termy" style="height:30px;width:auto;display:block"></a><span style="width:2px;height:26px;background:#d9e0f2"></span><div style="display:flex;align-items:center;gap:10px">' + SCHOOL + '<span class="sch">Model College, Ikeja</span></div></div><div style="display:flex;align-items:center;gap:12px"><span class="chip gold">PUPIL VIEW</span><span class="who"><b>Fatima Abubakar</b><span>JSS 1A</span></span></div></div>'
      '<main class="main" style="padding:22px 120px;gap:16px"><div class="hd"><div><div class="eb">{{eb}}</div><h1 class="t">English first term exam</h1></div><div class="acts"><span class="tag t-ys" style="font-size:16px;padding:8px 14px">23:41 left</span></div></div>'
      '<div class="bar g1" style="margin:0"><i style="{{barw}}"></i></div><div style="display:flex;align-items:center;justify-content:space-between;gap:12px"><div class="qnav" role="group" aria-label="Questions"><sc-for list="{{nav}}" as="c"><button type="button" class="{{c.cls}}" onClick="{{c.go}}" aria-label="{{c.lab}}">{{c.n}}</button></sc-for></div><span class="sub">{{prog}}</span></div>'
      '<div class="card" style="padding:26px;display:flex;flex-direction:column;gap:14px"><div style="display:flex;gap:10px;align-items:center"><span class="tag t-b">OBJECTIVE</span><span class="sub">{{marks}}</span></div><div style="font-size:22px;font-weight:700">{{qt}}</div><div style="display:grid;gap:10px" role="group" aria-label="Choose one answer"><sc-for list="{{opts}}" as="o"><button type="button" class="{{o.cls}}" onClick="{{o.pick}}" aria-pressed="{{o.pr}}"><b>{{o.l}}</b>{{o.t}}</button></sc-for></div></div>'
      '<div style="display:flex;gap:12px;justify-content:space-between"><a class="btn gh" href="TCbt.dc.html">Leave preview</a><div style="display:flex;gap:10px"><sc-if value="{{hasPrev}}"><button type="button" class="btn gh" onClick="{{prev}}">Back</button></sc-if><sc-if value="{{notLast}}"><button type="button" class="btn" onClick="{{next}}">Next question</button></sc-if><sc-if value="{{last}}"><a class="btn" href="PupilTestDone.dc.html">Hand in test</a></sc-if></div></div></main></div>')
    write('PupilTest', 'Termy Pupil test', PT_CSS, inner, PT_LOGIC)

def pup_shell(chip, who, sub, back, label, main):
    return ('<div class="app"><div class="top"><div style="display:flex;align-items:center;gap:16px"><a href="' + back + '" aria-label="' + label + '" style="display:block"><img src="' + LOGO + '" alt="Termy" style="height:30px;width:auto;display:block"></a><span style="width:2px;height:26px;background:#d9e0f2"></span><div style="display:flex;align-items:center;gap:10px">' + SCHOOL + '<span class="sch">Model College, Ikeja</span></div></div><div style="display:flex;align-items:center;gap:12px"><span class="chip gold">' + chip + '</span><span class="who"><b>' + who + '</b><span>' + sub + '</span></span></div></div>' + main + '</div>')

def parent_paid():
    i = 2; b = bal(i)
    paid_now = 20000
    rows = ''.join('<div style="display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid #e6ebf7"><span>%s</span><b>%s</b></div>' % (a, v) for a, v in [('Pupil', 'Fatima Abubakar, JSS 1A'), ('Paid by', 'Mrs Abubakar'), ('Method', 'Paystack (card)'), ('Reference', 'PSK4126'), ('Date', 'Tue 17/11/2026, 09:12')])
    main = ('<main class="main" style="padding:30px 60px;gap:18px;overflow-y:auto"><div class="hd"><div><div class="eb">PAYMENT RECEIVED</div><h1 class="t">Thank you, Mrs Abubakar</h1></div><div class="acts"><a class="btn gh" href="ParentPage.dc.html">Back to Fatima&rsquo;s page</a></div></div>'
      '<div class="g" style="flex:none;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-content:start">'
      '<div class="card" style="padding:26px;display:flex;flex-direction:column;gap:10px"><div style="display:flex;justify-content:space-between;align-items:center"><span class="lb">AMOUNT PAID</span><span class="tag t-gs">PAID</span></div><div class="big x">' + naira(paid_now) + '</div><span class="sub">Left to pay: ' + naira(b - paid_now) + ' of ' + naira(FEE_TOT) + '. You can pay the rest any time.</span>' + rows + '<div style="display:flex;gap:10px;margin-top:10px"><a class="btn" href="ParentPage.dc.html">Done</a><a class="btn gh" href="ParentPage.dc.html">Print receipt</a></div></div>'
      '<div class="card" style="padding:26px;display:flex;flex-direction:column;gap:10px"><b style="font-size:17px">What happens next</b><div style="display:flex;gap:12px;align-items:flex-start">' + sq('tick', 'gr', 15) + '<span style="line-height:22px">The school sees this payment straight away. The fee balance on Fatima&rsquo;s page is updated.</span></div><div style="display:flex;gap:12px;align-items:flex-start">' + sq('msg', 't', 15) + '<span style="line-height:22px">A receipt is sent to you by WhatsApp, because you switched on messages.</span></div><span class="sub" style="margin-top:8px">Demo: Paystack is not connected yet, so nothing was charged.</span></div></div></main>')
    write('ParentPaid', 'Termy Payment received', '', pup_shell('PARENT VIEW', 'Mrs Abubakar', 'Parent of Fatima, JSS 1A', 'ParentPage.dc.html', 'Back to parent page', main), '')

def pupil_test_done():
    main = ('<main class="main" style="padding:30px 120px;gap:18px;overflow-y:auto"><div class="hd"><div><div class="eb">ENGLISH &middot; JSS 1A</div><h1 class="t">Test handed in</h1></div><div class="acts"><a class="btn gh" href="TCbtMark.dc.html">See teacher marking</a></div></div>'
      '<div class="card" style="flex:none;padding:30px;display:flex;flex-direction:column;gap:12px"><div style="display:flex;gap:10px;align-items:center"><span class="tag t-gs">HANDED IN</span><span class="sub">Tue 17/11/2026, 10:42</span></div><div class="big x" style="font-size:44px">Well done, Fatima</div><span style="font-size:16px;line-height:26px">Your answers are saved. The objective questions are marked already. Your teacher marks the written ones and you will see your score on your page.</span>'
      '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:8px"><div class="card" style="padding:16px"><span class="lb">OBJECTIVE SO FAR</span><div class="big x">6 / 8</div></div><div class="card" style="padding:16px"><span class="lb">WAITING FOR TEACHER</span><div class="big x">2 questions</div></div><div class="card" style="padding:16px"><span class="lb">TIME USED</span><div class="big x">36 min</div></div></div>'
      '<div style="display:flex;gap:10px;margin-top:10px"><a class="btn" href="ParentPage.dc.html">Back to my page</a><a class="btn gh" href="PupilTest.dc.html">Review my answers</a></div></div></main>')
    write('PupilTestDone', 'Termy Test handed in', '', pup_shell('PUPIL VIEW', 'Fatima Abubakar', 'JSS 1A', 'PupilTest.dc.html', 'Back to the test', main), '')

# ---------------- operations: transport and stores ----------------
BUSES = [('Route 1', 'Ikeja and Allen', 'Mr Kunle Alabi', 'LSD 214 XA', 30, 28, ['Allen Avenue', 'Opebi', 'Ikeja Under Bridge']), ('Route 2', 'Maryland and Ojota', 'Mr Sule Garba', 'KJA 908 BZ', 26, 24, ['Maryland', 'Anthony', 'Ojota']), ('Route 3', 'Agidingbi and Ogba', 'Mr Peter Etim', 'EKY 553 CD', 22, 19, ['Agidingbi', 'Ogba', 'Ojodu Berger'])]
def tlink(label, href, on=False): return '<a class="tab%s" href="%s.dc.html">%s</a>' % (' on' if on else '', href, label)
def bus_card(i):
    n, area, drv, pl, seats, tot, stops = BUSES[i]
    return ('<a class="c" href="ABusRoute.dc.html" style="display:flex;flex-direction:column;gap:10px;padding:22px;text-decoration:none;color:inherit"><div style="display:flex;justify-content:space-between;align-items:center"><span class="lb">' + n.upper() + '</span><span class="tag t-gs">On time</span></div>'
            '<div style="font:800 24px/28px \'DM Sans\',sans-serif;letter-spacing:-.03em">' + area + '</div><span class="sub">' + drv + ' &middot; ' + pl + '</span><div class="bar"><i style="width:%d%%"></i></div><div style="display:flex;justify-content:space-between" class="sub"><span>%d riders</span><span>%d seats</span></div><span class="sub">Stops: %s</span></a>' % (round(100.0 * tot / seats), tot, seats, ', '.join(stops)))
def buses():
    body = ('<div class="g rise" style="flex:none;grid-template-columns:repeat(12,minmax(0,1fr));gap:18px">'
      + kpi('RIDERS', '71', 'on 3 routes', 'bl', icon='swap', style='grid-column:span 4') + kpi('BUSES', '3', '78 seats in all', icon='check', style='grid-column:span 4') + kpi('RUNNING LATE', 'None', 'all buses on time', 'nv2', icon='clock', style='grid-column:span 4') + '</div>'
      '<div class="g" style="flex:none;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px">' + ''.join(bus_card(i) for i in range(3)) + '</div>'
      '<div class="g" style="flex:none;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-bottom:28px"><div class="c" style="padding:22px;display:flex;flex-direction:column;gap:10px"><b style="font-size:17px">Running late?</b><span style="line-height:24px">Open a route, tell parents how late the bus is, and parents who opted in get a message. Everyone else sees it in their parent page.</span><div><a class="btn" href="ABusRoute.dc.html">Open Route 1</a></div></div>'
      '<a class="c" href="AExpenses.dc.html" style="padding:22px;display:flex;flex-direction:column;gap:10px;text-decoration:none;color:inherit"><b style="font-size:17px">Bus costs</b><span style="line-height:24px">Fuel and repairs are recorded under Expenses. Fuel in November: &#8358;38,000.</span><span class="tl">Open expenses &rarr;</span></a></div>')
    screen('ABus', 'admin', 'ABus', 'OPERATIONS <i>/</i> TUE 17/11/2026', 'Transport', '<a class="btn gh" href="AExpenses.dc.html">Bus costs</a><a class="btn" href="ABusRoute.dc.html">' + ic('swap', 16) + 'Open Route 1</a>', body, css=OPS_CSS)
OPS_CSS = '.main{overflow-y:auto!important;gap:18px!important;padding:24px 36px 8px!important}.main>*{flex:none}'
def bus_route():
    n, area, drv, pl, seats, tot, stops = BUSES[0]
    riders = [i for i in range(26) if i % 5 != 4 and i % 3 == 0]
    st = ''
    for k, sname in enumerate(stops):
        ps = [i for i in riders if (i // 3) % 3 == k]
        rows = ''.join('<div class="tr" role="row" style="--cols:minmax(0,1fr) 110px"><div class="pp">%s<b>%s</b></div><span>%s</span></div>' % (av(PUPILS[i]), PUPILS[i], '<span class="tag t-ys">Not yet</span>' if i % 7 == 2 else '<span class="tag t-gs">On bus</span>') for i in ps) or '<div class="tr" style="--cols:1fr"><span class="sub">No JSS 1A riders at this stop.</span></div>'
        st += '<div class="card" style="padding:0"><div class="ch"><b>Stop %d &middot; %s</b><span class="tag t-n">%d</span></div><div class="tb">%s</div></div>' % (k + 1, sname, len(ps), rows)
    body = ('<div class="g" style="flex:none;grid-template-columns:repeat(12,minmax(0,1fr));gap:18px">'
      '<div class="c" style="grid-column:span 5;padding:22px;display:flex;flex-direction:column;gap:12px"><span class="lb">DRIVER</span><b style="font-size:20px">' + drv + '</b><span class="sub">' + pl + ' &middot; ' + str(seats) + ' seats &middot; 0803 555 0141</span><div style="display:flex;gap:8px"><a class="btn" href="tel:08035550141">' + ic('phone', 16) + 'Call driver</a></div></div>'
      '<div class="c" style="grid-column:span 7;padding:22px;display:flex;flex-direction:column;gap:12px"><span class="lb">RUNNING LATE?</span><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn gh" href="AParents.dc.html">10 min</a><a class="btn gh" href="AParents.dc.html">20 min</a><a class="btn gh" href="AParents.dc.html">30 min</a><a class="btn" href="ABus.dc.html">On time</a></div><span class="sub">Picking a time tells parents who opted in. Everyone else sees it in their parent page.</span></div></div>'
      '<div style="display:flex;gap:12px;align-items:center;flex:none"><div class="tabs">' + tlink('Morning', 'ABusRoute', True) + tlink('Afternoon', 'ABusRoute') + '</div><span class="sub">8 of 9 JSS 1A riders on the bus</span></div>'
      '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-bottom:28px;align-items:start">' + st + '</div>')
    screen('ABusRoute', 'admin', 'ABus', crumb(('Transport', 'ABus'), n), area, '<a class="btn gh" href="ABus.dc.html">All routes</a><a class="btn" href="AParents.dc.html">' + ic('msg', 16) + 'Tell parents</a>', body, css=OPS_CSS)
STORE = [('Chalk', 'boxes', 'Teaching', 12, 6), ('Exercise books', 'packs', 'Teaching', 9, 10), ('Markers', 'pieces', 'Teaching', 24, 12), ('Class registers', 'books', 'Teaching', 4, 3), ('Printer paper', 'reams', 'Office', 3, 5), ('Toner cartridges', 'pieces', 'Office', 1, 2), ('Mop and bucket sets', 'sets', 'Cleaning', 5, 2), ('Footballs', 'pieces', 'Sports', 3, 2), ('JSS shirts', 'pieces', 'Uniform', 18, 10), ('First aid kits', 'kits', 'Health', 2, 2)]
def stores():
    low = [x for x in STORE if x[3] < x[4]]
    cols = 'minmax(0,1.4fr) 110px 100px 100px 90px'
    rows = hdr(cols, ['ITEM', 'GROUP', '>IN STORE', '>MINIMUM', '']) + ''.join('<div class="tr" role="row" style="--cols:%s"><a class="nm" href="AStoreItem.dc.html"><b>%s</b></a><span>%s</span><span class="n"><b>%d</b> %s</span><span class="n">%d</span><span>%s</span></div>' % (cols, x[0], x[2], x[3], x[1], x[4], '<span class="tag t-rs">Low</span>' if x[3] < x[4] else '') for x in STORE)
    reo = ''.join('<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-top:1px solid #e6ebf7"><div><b>%s</b><div class="sub">Have %d, keep at least %d</div></div><span class="tag t-ys">Buy %d</span></div>' % (x[0], x[3], x[4], x[4] * 2 - x[3]) for x in low)
    body = ('<div class="g" style="flex:none;grid-template-columns:repeat(12,minmax(0,1fr));gap:18px">'
      + kpi('ITEMS', '10', 'in the store', 'bl', icon='file', style='grid-column:span 4') + kpi('RUNNING LOW', '3', 'below the minimum', 'nv2', icon='alert', style='grid-column:span 4') + kpi('GIVEN OUT IN NOVEMBER', '41', 'across 9 items', icon='check', style='grid-column:span 4') + '</div>'
      '<div class="g" style="flex:none;grid-template-columns:repeat(12,minmax(0,1fr));gap:18px;margin-bottom:28px;align-items:start"><div class="card" style="grid-column:span 8;padding:0"><div class="ch"><b>Everything in the store</b><div class="tabs" style="margin:0">' + tlink('All items', 'AStore', True) + tlink('Running low', 'AStore') + '</div></div><div class="tb">' + rows + '</div></div>'
      '<div class="card" style="grid-column:span 4;padding:20px;display:flex;flex-direction:column;gap:6px"><b style="font-size:17px">Reorder list</b><span class="sub">Suggested amounts bring each item back to twice its minimum.</span>' + reo + '<div style="display:flex;flex-direction:column;gap:8px;margin-top:12px"><a class="btn" href="AExpenses.dc.html">Record the purchase</a><a class="btn gh" href="AStore.dc.html">Send to the bursar</a></div></div></div>')
    screen('AStore', 'admin', 'AStore', 'OPERATIONS <i>/</i> STORE ROOM', 'Stores', '<a class="btn gh" href="AExpenses.dc.html">Buying is under Expenses</a><a class="btn" href="AStoreItem.dc.html">' + ic('uplus', 16) + 'Add an item</a>', body, css=OPS_CSS)
def store_item():
    x = STORE[1]
    log = [('17/11', 'Given out', '-3', 'Science lab'), ('10/11', 'Given out', '-4', 'Mrs Okonkwo (JSS 1A)'), ('03/11', 'Restocked', '+13', 'Bursar')]
    rows = ''.join('<div class="tr" role="row" style="--cols:90px minmax(0,1fr) minmax(0,1fr) 70px"><span class="q">%s</span><b>%s</b><span>%s</span><b class="n" style="color:%s">%s</b></div>' % (d, a, w, '#b3261e' if q.startswith('-') else '#0a7a4b', q) for d, a, q, w in log)
    chips = ''.join(tlink(w, 'AStoreItem', w == 'Science lab') for w in ['Admin office', 'Mrs Okonkwo (JSS 1A)', 'Science lab', 'Sports field', 'Kitchen'])
    body = ('<div class="g" style="flex:none;grid-template-columns:repeat(12,minmax(0,1fr));gap:18px;align-items:start">'
      '<div class="c" style="grid-column:span 5;padding:24px;display:flex;flex-direction:column;gap:12px"><span class="lb">IN THE STORE</span><div class="big x">%d <span style="font-size:20px">%s</span></div><div class="bar r1"><i style="width:45%%"></i></div><span class="sub">Below the minimum of %d. Time to buy.</span><a class="btn" href="AStore.dc.html" style="align-self:flex-start">See the reorder list</a></div>' % (x[3], x[1], x[4]) +
      '<div class="card" style="grid-column:span 7;padding:22px;display:flex;flex-direction:column;gap:14px"><b style="font-size:17px">Give out or add stock</b><div class="lb">GIVE OUT TO</div><div class="tabs" style="margin:0;flex-wrap:wrap">' + chips + '</div><div style="display:flex;gap:10px"><a class="btn" href="AStore.dc.html">Give out 3</a><a class="btn gh" href="AStore.dc.html">Add 3 to stock</a></div></div></div>'
      '<div class="card" style="padding:0;margin-bottom:28px"><div class="ch"><b>Recent movements</b></div><div class="tb">' + rows + '</div></div>')
    screen('AStoreItem', 'admin', 'AStore', crumb(('Stores', 'AStore'), x[0]), x[0], '<a class="btn gh" href="AStore.dc.html">All items</a>', body, css=OPS_CSS)

# ---------------- expenses and ID cards ----------------
EXP = [('Electricity bill, October', 'Utilities', '12/11', 185000, 1), ('Fix 3 broken windows, block B', 'Repairs', '10/11', 64000, 1), ('Chalk, markers and registers', 'Supplies', '05/11', 42500, 1), ('Fuel for the school bus', 'Transport', '03/11', 38000, 0), ('Inter-house sports refreshments', 'Events', '14/11', 95000, 1)]
def expenses():
    tot = sum(e[3] for e in EXP)
    cats = {}
    for e in EXP: cats[e[1]] = cats.get(e[1], 0) + e[3]
    top = max(cats.values())
    bars = ''.join('<div style="display:flex;align-items:center;gap:10px;padding:7px 0"><span style="width:90px;font-weight:600">%s</span><div class="bar" style="flex:1;margin:0"><i style="width:%d%%"></i></div><b style="width:90px;text-align:right">%s</b></div>' % (c, round(100.0 * v / top), naira(v)) for c, v in sorted(cats.items(), key=lambda x: -x[1]))
    rows = ''.join('<div class="tr" role="row" style="--cols:minmax(0,1fr) 110px 70px 120px 90px"><span>%s</span><span class="n"><span class="tag t-n">%s</span></span><span class="n">%s</span><b class="n">%s</b><span class="n">%s</span></div>' % (n, c, d, naira(a), '<span class="tag t-gs">Kept</span>' if r else '<span class="tag t-ys">Missing</span>') for n, c, d, a, r in EXP)
    form = ('<div class="card" style="padding:16px;display:flex;flex-direction:column;gap:10px"><b style="font-size:16px">Add an expense</b>' + seg(['Utilities', 'Repairs', 'Supplies', 'Transport'], 'Transport') +
            '<label class="fl" style="font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670">AMOUNT</label><input class="in" value="25000" aria-label="Amount" style="height:40px"><label class="fl" style="font-size:11px;font-weight:700;letter-spacing:.1em;color:#5b6670">WHAT WAS IT FOR</label><input class="in" value="Bus tyre" aria-label="What was it for" style="height:40px">'
            '<span class="btn gh" style="pointer-events:none">' + ic('import', 16) + 'Add a receipt photo</span><span class="btn" style="pointer-events:none">Save expense</span><span class="sub">Records only. No money moves from this app.</span></div>')
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('SPENT IN NOVEMBER', naira(tot), 'down 2% on October', 'bl', icon='card', style='grid-column:span 4')
      + kpi('NO RECEIPT', '1', 'add a photo to each', icon='alert', style='grid-column:span 4')
      + kpi('BIGGEST COST', 'Utilities', naira(185000), 'nv2', icon='chart', style='grid-column:span 4')
      + '<div style="grid-column:span 7;display:flex;flex-direction:column;gap:14px;min-height:0"><div class="card" style="padding:14px 18px"><b>Where it went</b>' + bars + '</div><div class="card" style="display:flex;flex-direction:column;min-height:0;flex:1"><div class="ch"><b>November expenses</b><div class="tabs" style="margin:0">' + tab('September', '') + tab('October', '') + tab('November', '', True) + '</div></div><div class="scr" style="flex:1"><div class="tb">' + rows + '</div></div></div></div>'
      '<div style="grid-column:span 5;display:flex;flex-direction:column;gap:14px;min-height:0;overflow:auto">' + form + '</div></div>')
    screen('AExpenses', 'admin', 'AExpenses', 'MONEY <i>/</i> NOVEMBER', 'Expenses', '<a class="btn" href="AExpenses.dc.html">' + ic('uplus', 16) + 'Add an expense</a>', body)

def id_card(name, sub, ident, ini_):
    bars = ''.join('<i style="display:inline-block;height:100%%;width:%dpx;background:%s"></i>' % (1 + (k * 7 + len(ident)) % 3, '#000' if k % 2 == 0 else 'transparent') for k in range(60))
    return ('<div style="background:#fff;border-radius:16px;padding:14px;box-shadow:0 0 0 1.5px #d9e0f2;display:flex;flex-direction:column;gap:10px"><div style="display:flex;justify-content:space-between;border-bottom:2px solid #1f3dff;padding-bottom:8px;font-size:12px"><b>Model College, Ikeja</b><span style="font-weight:700;letter-spacing:.1em;color:#1f3dff">PUPIL ID</span></div>'
            '<div style="display:flex;gap:12px;align-items:center"><span style="width:70px;height:84px;border-radius:10px;background:#eef1ff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px">%s</span><div><div style="font-weight:800;font-size:17px;line-height:1.15">%s</div><div class="sub">%s</div><div class="sub">Valid to July 2027</div></div></div>'
            '<div style="height:36px;display:flex;overflow:hidden">%s</div><div style="text-align:center;font-weight:700;letter-spacing:.14em;font-size:13px">%s</div></div>') % (ini_, name, sub, bars, ident)
def cards_admin():
    cs = ''.join(id_card(n, 'JSS 1A', 'MCI-26-%03d' % (i + 1), initials(n)) for i, n in enumerate(PUPILS[:6]))
    rows = ''.join('<div class="tr" role="row" style="--cols:minmax(0,1fr) 120px 110px"><div class="pp">%s<span>%s</span></div><span class="n">MCI-26-%03d</span><span class="n"><span class="tag %s">%s</span></span></div>' % (av(n), n, i + 1, 't-gs' if i < 10 else 't-ys', 'Printed' if i < 10 else 'Needs photo') for i, n in enumerate(PUPILS))
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('PRINTED', '10 / 26', '16 still to print', 'bl', icon='card', style='grid-column:span 4')
      + kpi('PHOTOS TAKEN', '0', 'JSS 1A', icon='import', style='grid-column:span 4')
      + kpi('REISSUED', '0', 'no lost cards', 'nv2', icon='check', style='grid-column:span 4')
      + '<div class="card" style="grid-column:span 5;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>JSS 1A pupils</b><div class="tabs" style="margin:0">' + tab('Pupils', 26, True) + tab('Staff', 24) + '</div></div><div class="scr" style="flex:1"><div class="tb">' + rows + '</div></div></div>'
      '<div style="grid-column:span 7;display:grid;grid-template-columns:1fr 1fr;gap:12px;align-content:start;overflow:auto;min-height:0">' + cs + '</div></div>')
    screen('ACards', 'admin', 'ACards', 'SET UP <i>/</i> PUPILS AND STAFF', 'ID cards', '<a class="btn gh" href="ACards.dc.html">Take photos</a><a class="btn" href="ACards.dc.html">Print 16 new cards</a>', body)

# ---------------- network console ----------------
CAMPS = [('Lakeview Ikeja', 'Ikeja, Lagos', 'Primary', 520, 96, 74, 92, ['1 class not marked'], 't-ys'), ('Lakeview Ibadan Main', 'Bodija, Ibadan', 'Secondary', 680, 91, 58, 78, ['4 classes not marked', 'Fees behind', 'Attendance low'], 't-r'), ('Lakeview Iwo Road', 'Iwo Road, Ibadan', 'Primary', 340, 94, 81, 88, ['2 classes not marked'], 't-ys')]
def net_home():
    rows = ''.join('<div class="tr" role="row" style="--cols:minmax(0,1fr) 100px 80px 110px 80px 250px"><div><b>%s</b><div class="sub">%s</div></div><span>%s</span><span class="n">%d</span><span class="n"><span style="color:%s;font-weight:700">%d%%</span></span><span class="n"><span style="color:%s;font-weight:700">%d%%</span></span><span>%s</span></div>' % (n, c, t, p, '#b3261e' if a < 92 else '#16181f', a, '#b3261e' if f < 60 else '#16181f', f, '<span class="tag t-ys">%s</span>' % fl[0] + ('<span class="sub" style="margin-left:6px">+%d more</span>' % (len(fl) - 1) if len(fl) > 1 else '')) for n, c, t, p, a, f, mk, fl, tc in CAMPS)
    hdrs = hdr('minmax(0,1fr) 100px 80px 110px 80px 250px', ['Campus', 'Type', '>Pupils', '>Attendance', '>Fees', 'Flags'])
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('PUPILS', '1,540', '3 campuses, 88 teachers', 'bl', icon='users', style='grid-column:span 3')
      + kpi('IN SCHOOL TODAY', '93.4%', 'weighted across campuses', icon='check', style='grid-column:span 3')
      + kpi('FEES COLLECTED', '&#8358;195.1m', '68% of &#8358;284.9m', 'nv2', icon='card', style='grid-column:span 3')
      + kpi('NEEDS YOU', '3', 'campuses with a flag', icon='alert', style='grid-column:span 3')
      + '<div class="card" style="grid-column:span 12;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>Campuses</b><span class="sub">Demo numbers. A real network pulls them from each campus register every evening.</span></div><div class="scr" style="flex:1"><div class="tb">' + hdrs + rows + '</div></div></div></div>')
    screen('NHome', 'net', 'NHome', 'LAKEVIEW GROUP OF SCHOOLS', 'Network', '<a class="btn gh" href="NCompare.dc.html">Compare</a><a class="btn" href="NHome.dc.html">' + ic('plus', 16) + 'Add a campus</a>', body)
def net_campus():
    D = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']; att = [93, 92, 91, 90, 91]
    bars = ''.join('<div style="flex:0 0 72px;text-align:center"><div style="height:%dpx;background:%s;border-radius:8px 8px 0 0"></div><div class="sub" style="margin-top:4px">%s <b>%d%%</b></div></div>' % ((a - 80) * 6 + 10, '#b3261e' if a < 92 else '#1f3dff', d, a) for d, a in zip(D, att))
    rows = ''.join('<div style="display:flex;align-items:center;gap:12px;padding:12px 16px;border-top:1px solid #e6ebf7"><div style="flex:1"><b>%s</b><div class="sub">%s</div></div>%s</div>' % (a, b, c) for a, b, c in [('Registers not marked', '4 of 24 classes. 78% marked on time this term', '<span class="tag t-ys">4 open</span>'), ('New applications', 'Waiting for the campus admin', '<b>11</b>'), ('Spent in November', 'Expenses, not counting staff pay', '<b>&#8358;3.4m</b>'), ('Campus admin', 'Mr Tunde Ajayi', '<span class="btn gh" style="pointer-events:none;height:34px">Message</span>')])
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('PUPILS', '680', '24 classes', 'bl', icon='users', style='grid-column:span 3') + kpi('TEACHERS', '41', '3 away today', icon='user', style='grid-column:span 3')
      + kpi('FEES COLLECTED', '58%', '&#8358;73m of &#8358;125.8m', 'nv2', icon='card', style='grid-column:span 3') + kpi('STILL OWED', '<span style="color:#b3261e">&#8358;52.8m</span>', 'by 286 pupils', icon='alert', style='grid-column:span 3')
      + '<div style="grid-column:span 12;min-height:0;display:flex;gap:16px;align-items:flex-start;border:0;box-shadow:none;border-radius:0;background:none">'
      '<div class="card" style="flex:none;max-width:60%;max-height:100%;overflow:auto;padding:16px 20px 28px;display:flex;flex-direction:column;gap:12px"><b>Attendance this week</b><div style="display:flex;gap:10px;align-items:flex-end;height:150px">' + bars + '</div></div>'
      '<div class="card" style="flex:1;min-width:0;max-height:100%;padding:0;overflow:auto"><div class="ch"><b>Today at the campus</b></div>' + rows + '</div></div></div>')
    screen('NCampus', 'net', 'NCampus', 'NETWORK <i>/</i> SECONDARY, BODIJA', 'Lakeview Ibadan Main', '<a class="btn gh" href="NHome.dc.html">Back</a><a class="btn" href="NCampus.dc.html">Open as admin</a>', body)
def net_compare():
    def block(title, vals, fmt, low):
        mx = max(v for _, v in vals)
        return '<div class="card" style="grid-column:span 6;padding:16px;display:flex;flex-direction:column;gap:6px"><b>%s</b>%s</div>' % (title, ''.join('<div style="display:flex;align-items:center;gap:10px;padding:5px 0"><span style="width:100px;font-weight:600">%s</span><div class="bar %s" style="flex:1;margin:0"><i style="width:%d%%"></i></div><b style="width:60px;text-align:right">%s</b></div>' % (n, 'r1' if v < low else '', round(100.0 * v / mx), fmt % v) for n, v in vals))
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));align-content:start">'
      + block('Attendance today', [('Ikeja', 96), ('Iwo Road', 94), ('Ibadan Main', 91)], '%d%%', 92) + block('Fees collected', [('Iwo Road', 81), ('Ikeja', 74), ('Ibadan Main', 58)], '%d%%', 60)
      + block('Marked on time', [('Ikeja', 92), ('Iwo Road', 88), ('Ibadan Main', 78)], '%d%%', 80) + block('Spend per pupil (thousand naira)', [('Iwo Road', 3.2), ('Ikeja', 3.7), ('Ibadan Main', 5.0)], '%.1fk', 0)
      + '</div>')
    screen('NCompare', 'net', 'NCompare', 'NETWORK <i>/</i> SIDE BY SIDE', 'Compare campuses', '<a class="btn gh" href="NHome.dc.html">Back</a>', body)

# ---------------- insight pro ----------------
def in_d(i):
    ov = {12: -18, 25: -16, 6: -14, 3: -4, 18: -6}
    att = min(99, max(68, 102 - ((i * 7) % 11) - (12 if i % 6 == 0 else 0) - (10 if i % 11 == 3 else 0)))
    pa = min(99, att + ((i * 5) % 7) - 2 + (9 if i % 9 == 0 else 0) + (6 if i % 13 == 0 else 0))
    sc = max(24, min(94, int(round(49 + (att - 70) * .85 + ((i * 13) % 17) - 8 + ov.get(i, 0)))))
    ps = max(24, min(94, sc + ((i * 3) % 9) - 3 + (14 if i % 8 == 0 else 0)))
    owed = bal(i) > FEE_TOT / 2
    why = []; risk = 0
    if att < 85: risk += 2; why.append('Attendance is %d%%, below the 85%% line.' % att)
    if pa - att >= 8: risk += 1; why.append('Attendance fell %d points since last term.' % (pa - att))
    if sc < 50: risk += 2; why.append('Average score is %d, below 50.' % sc)
    if ps - sc >= 10: risk += 2; why.append('Average score dropped %d points since last term.' % (ps - sc))
    if owed: risk += 1; why.append('More than half of the term fees are still owed.')
    return dict(att=att, pa=pa, sc=sc, ps=ps, risk=risk, lvl='High' if risk >= 4 else ('Watch' if risk >= 2 else 'OK'), why=why)
def insight():
    D = [in_d(i) for i in range(len(PUPILS))]
    hi = sum(1 for d in D if d['lvl'] == 'High'); wa = sum(1 for d in D if d['lvl'] == 'Watch')
    bands = []
    for n, lo, hi_ in [('95% and above', 95, 101), ('90 to 94%', 90, 95), ('85 to 89%', 85, 90), ('Below 85%', 0, 85)]:
        L = [d for d in D if lo <= d['att'] < hi_]
        bands.append((n, len(L), int(round(sum(d['sc'] for d in L) / float(len(L)))) if L else 0))
    mx = max(b[2] for b in bands)
    bars = ''.join('<div style="display:flex;align-items:center;gap:10px;padding:5px 0"><span style="width:150px;font-weight:600">%s (%d)</span><div class="bar %s" style="flex:1;margin:0"><i style="width:%d%%"></i></div><b style="width:40px;text-align:right">%d</b></div>' % (n, c, 'r1' if a < 55 else '', round(100.0 * a / mx), a) for n, c, a in bands)
    order = sorted([i for i in range(len(PUPILS)) if D[i]['lvl'] != 'OK'], key=lambda i: -D[i]['risk'])
    rows = ''.join('<div class="tr" role="row" style="--cols:minmax(0,1fr) 60px 70px 90px"><div class="pp">%s<span>%s<span class="sub" style="display:block">%s</span></span></div><span class="n">%d%%</span><span class="n">%d</span><span class="n"><span class="tag %s">%s</span></span></div>' % (av(PUPILS[i]), PUPILS[i], D[i]['why'][0], D[i]['att'], D[i]['sc'], 't-r' if D[i]['lvl'] == 'High' else 't-ys', D[i]['lvl']) for i in order)
    subj = ''.join('<div style="display:flex;align-items:center;gap:10px;padding:5px 0"><span style="width:150px;font-weight:600">%s</span><div class="bar %s" style="flex:1;margin:0"><i style="width:%d%%"></i></div><b style="width:70px;text-align:right">%d <span style="color:%s;font-size:12px">%+d</span></b></div>' % (n, 'r1' if d < 0 else '', v, v, '#b3261e' if d < 0 else '#0a7a4b', d) for n, v, d in [('English', 66, 3), ('Mathematics', 58, -4), ('Basic Science', 64, 1), ('Civic Education', 71, 5)])
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('NEED A LOOK', str(hi + wa), '%d high, %d to watch' % (hi, wa), 'bl', icon='alert', style='grid-column:span 3')
      + kpi('ATTENDANCE', '93.1%', 'down 1.2 on last term', icon='check', style='grid-column:span 3')
      + kpi('AVERAGE SCORE', '66', 'down 2 on last term', 'nv2', icon='grade', style='grid-column:span 3')
      + kpi('WATCHLIST', '1', 'pupils you follow', icon='users', style='grid-column:span 3')
      + '<div class="card" style="grid-column:span 7;display:flex;flex-direction:column;min-height:0"><div class="ch"><b>Pupils to check first</b><div class="tabs" style="margin:0">' + tab('All', hi + wa, True) + tab('High', hi) + tab('Watch', wa) + '</div></div><div class="scr" style="flex:1"><div class="tb">' + rows + '</div></div></div>'
      '<div style="grid-column:span 5;display:flex;flex-direction:column;gap:14px;min-height:0;overflow:auto"><div class="card" style="padding:14px 18px"><b>Does attendance matter here?</b><div class="sub">Average score by attendance band</div>' + bars + '</div><div class="card" style="padding:14px 18px"><b>Subjects, this term against last</b>' + subj + '</div></div></div>')
    screen('AInsight', 'admin', 'AInsight', 'INSIGHT PRO <i>/</i> JSS 1A', 'Early warnings', '<a class="btn" href="AInsightPupil.dc.html">Open first pupil</a>', body)
    i = order[0]; d = D[i]
    why = ''.join('<div style="display:flex;align-items:center;gap:12px;padding:12px 16px;border-top:1px solid #e6ebf7"><span class="tag %s">!</span><span>%s</span></div>' % ('t-r' if d['lvl'] == 'High' else 't-ys', w) for w in d['why'])
    cmp_ = ''.join('<div style="display:flex;align-items:center;gap:10px;padding:5px 0"><span style="width:90px;font-weight:600">%s</span><div class="bar %s" style="flex:1;margin:0"><i style="width:%d%%"></i></div><b style="width:50px;text-align:right">%d</b></div>' % (l, 'r1' if r else '', v, v) for l, v, r in [('Last term', d['pa'], 0), ('This term', d['att'], d['att'] < d['pa'])])
    acts = '<div class="card" style="padding:16px;display:flex;flex-direction:column;gap:10px"><b style="font-size:16px">What you can do</b><span class="btn" style="pointer-events:none">' + ic('msg', 16) + 'Message the parent</span><span class="btn gh" style="pointer-events:none">Add to watchlist</span><span class="btn gh" style="pointer-events:none">Mark as followed up</span><span class="sub">Messages only go to parents who opted in (Parent Connect).</span></div>'
    body = ('<div class="g rise" style="flex:1;min-height:0;grid-template-columns:repeat(12,minmax(0,1fr));grid-template-rows:auto minmax(0,1fr)">'
      + kpi('ATTENDANCE', '%d%%' % d['att'], 'last term %d%%' % d['pa'], 'bl', icon='check', style='grid-column:span 4')
      + kpi('AVERAGE SCORE', str(d['sc']), 'last term %d' % d['ps'], icon='grade', style='grid-column:span 4')
      + kpi('RISK', d['lvl'], '%d warning signs' % len(d['why']), 'nv2', icon='alert', style='grid-column:span 4')
      + '<div class="card" style="grid-column:span 7;padding:0;min-height:0;overflow:auto"><div class="ch"><b>Why this pupil</b></div>' + why + '</div>'
      '<div style="grid-column:span 5;display:flex;flex-direction:column;gap:14px"><div class="card" style="padding:14px 18px"><b>Attendance, last term against this term</b>' + cmp_ + '</div>' + acts + '</div></div>')
    screen('AInsightPupil', 'admin', 'AInsight', 'INSIGHT PRO <i>/</i> ' + d['lvl'].upper(), PUPILS[i], '<a class="btn gh" href="AInsight.dc.html">Back</a>', body)

def build_money():
    fees_admin()
    statement('AFee', 'admin', 'AFees', 'AFees')
    statement('TFee', 'teacher', 'TFees', 'TFees')
    staff_pay(); staff_import(); fees_teacher(); parents_admin(); parent_page(); homework(); admissions(); cbt_teacher(); cbt_mark(); pupil_test(); pupil_test_done(); parent_paid(); expenses(); buses(); bus_route(); stores(); store_item(); cards_admin(); net_home(); net_campus(); net_compare(); insight()
