"""Add the new Money / Homework nav links to the existing (hand-edited) boards in place. Idempotent.
Run from repo root: python3 app/inject_money_nav.py"""
import sys, glob, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import base
from base import sq

def group(title, items):
    out = '<div class="ng">%s</div>' % title
    for f, lab, ik, ct in items:
        out += '<a class="nv" href="%s.dc.html">%s%s%s</a>' % (f, sq(ik, 't'), lab, ct)
    return out

ADMIN = group('Money and intake', [('AFees', 'Fees', 'card', ''), ('AParents', 'Parent Connect', 'msg', ''), ('AAdmissions', 'Admissions', 'uplus', '<span class="ct q">9</span>'), ('AStaffPay', 'Staff pay', 'users', '')])
TEACH = group('Homework and fees', [('THomework', 'Homework', 'pen', '<span class="ct q">3</span>'), ('TFees', 'Fees', 'card', '')])
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n = 0
for f in sorted(glob.glob(ROOT + '/canvas/project/*.dc.html')):
    s = open(f).read()
    i = s.find('<nav class="side"')
    if i < 0: continue
    j = s.index('</nav>', i)
    nav = s[i:j]
    if 'href="AStaffPay.dc.html"' in nav: continue
    if 'href="AdminHome.dc.html"' in nav and 'href="AAdmissions.dc.html"' in nav:
        k = nav.index('</a>', nav.index('href="AAdmissions.dc.html"')) + 4
        nav = nav[:k] + group('', [('AStaffPay', 'Staff pay', 'users', '')])[len('<div class="ng"></div>'):] + nav[k:]
    elif 'href="THomework.dc.html"' in nav: continue
    elif 'href="AdminHome.dc.html"' in nav:
        k = nav.find('<div class="ng">Set up</div>')
        if k < 0: print('skip (no Set up group)', os.path.basename(f)); continue
        nav = nav[:k] + ADMIN + nav[k:]
    elif 'href="TeacherHome.dc.html"' in nav:
        k = nav.rfind('<div style="height:8px"></div>')
        if k < 0: print('skip (no spacer)', os.path.basename(f)); continue
        nav = nav[:k] + TEACH + nav[k:]
    else: continue
    open(f, 'w').write(s[:i] + nav + s[j:]); n += 1
# online test link after Exam papers
m = 0
for f in sorted(glob.glob(ROOT + '/canvas/project/*.dc.html')):
    s = open(f).read()
    a = s.find('<nav class="side"')
    if a < 0: continue
    z = s.index('</nav>', a)
    nav = s[a:z]
    if 'href="TExams.dc.html"' not in nav or 'href="TCbt.dc.html"' in nav: continue
    k = nav.index('</a>', nav.index('href="TExams.dc.html"')) + 4
    nav = nav[:k] + '<a class="nv" href="TCbt.dc.html">%s%s</a>' % (sq('pen', 't'), 'Online test') + nav[k:]
    open(f, 'w').write(s[:a] + nav + s[z:]); m += 1
# expenses after staff pay, ID cards before Import
q = 0
for f in sorted(glob.glob(ROOT + '/canvas/project/*.dc.html')):
    s = open(f).read()
    a = s.find('<nav class="side"')
    if a < 0: continue
    z = s.index('</nav>', a)
    nav = s[a:z]
    if 'href="AStaffPay.dc.html"' not in nav or 'href="AExpenses.dc.html"' in nav: continue
    k = nav.index('</a>', nav.index('href="AStaffPay.dc.html"')) + 4
    nav = nav[:k] + '<a class="nv" href="AExpenses.dc.html">%s%s</a>' % (sq('card', 't'), 'Expenses') + nav[k:]
    j = nav.find('<a class="nv" href="Import.dc.html"')
    if j > -1 and 'href="ACards.dc.html"' not in nav:
        nav = nav[:j] + '<a class="nv" href="ACards.dc.html">%s%s</a>' % (sq('users', 't'), 'ID cards') + nav[j:]
    open(f, 'w').write(s[:a] + nav + s[z:]); q += 1
# insight after statistics
r_ = 0
for f in sorted(glob.glob(ROOT + '/canvas/project/*.dc.html')):
    s = open(f).read()
    a = s.find('<nav class="side"')
    if a < 0: continue
    z = s.index('</nav>', a)
    nav = s[a:z]
    if 'href="AStats.dc.html"' not in nav or 'href="AInsight.dc.html"' in nav or 'href="AdminHome.dc.html"' not in nav: continue
    k = nav.index('</a>', nav.index('href="AStats.dc.html"')) + 4
    nav = nav[:k] + '<a class="nv" href="AInsight.dc.html">%s%s</a>' % (sq('alert', 't'), 'Insight Pro') + nav[k:]
    open(f, 'w').write(s[:a] + nav + s[z:]); r_ += 1
print('nav updated in', n, 'boards;', 'online test link in', m, '; expenses and cards in', q, '; insight in', r_)

# operations group (Transport, Stores) before "Set up" in the admin nav
o_ = 0
for f in sorted(glob.glob(ROOT + '/canvas/project/*.dc.html')):
    s = open(f).read()
    a = s.find('<nav class="side"')
    if a < 0: continue
    z = s.index('</nav>', a)
    nav = s[a:z]
    if 'href="AExpenses.dc.html"' not in nav or 'href="ABus.dc.html"' in nav: continue
    k = nav.find('<div class="ng">Set up</div>')
    if k < 0: continue
    on_bus = f.endswith('/ABus.dc.html') or f.endswith('/ABusRoute.dc.html')
    nav = nav[:k] + group('Operations', [('ABus', 'Transport', 'swap', ''), ('AStore', 'Stores', 'file', '')]) + nav[k:]
    open(f, 'w').write(s[:a] + nav + s[z:]); o_ += 1
print('operations nav added to', o_, 'boards')

# report card settings link after Setup in the admin nav
rc_ = 0
for f in sorted(glob.glob(ROOT + '/canvas/project/*.dc.html')):
    s = open(f).read()
    a = s.find('<nav class="side"')
    if a < 0: continue
    z = s.index('</nav>', a)
    nav = s[a:z]
    if 'href="AExpenses.dc.html"' not in nav or 'href="AReportSettings.dc.html"' in nav or 'href="Setup.dc.html"' not in nav: continue
    k = nav.index('</a>', nav.index('href="Setup.dc.html"')) + 4
    nav = nav[:k] + '<a class="nv" href="AReportSettings.dc.html">%s%s</a>' % (sq('card', 't'), 'Report card') + nav[k:]
    open(f, 'w').write(s[:a] + nav + s[z:]); rc_ += 1
print('report card nav added to', rc_, 'boards')
