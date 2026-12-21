import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import json, sys
SC = ROOT + ''
LIVE = SC + 'canvas/project/canvas.json'
OUT = SC + 'canvas/project/canvas.json'
c = json.load(open(LIVE))
B = c['boards']
c['pages'] = [{'id': 'design', 'name': 'Look and website'}, {'id': 'web-app', 'name': 'Web app screens'}, {'id': 'mobile-app', 'name': 'Mobile app screens'}]

W, H, GX, GY, TITLE = 1366, 768, 80, 200, 300
sections = [
 ('Sign in', ['Login', 'SchoolCode', 'Signup', 'Forgot']),
 ('Teacher web app', ['TeacherHome', 'Attendance', 'TGrades', 'TExams', 'TExamEditor', 'TExamPrint', 'TTimetable', 'TStats',
                      'TPupils', 'TPupil', 'PupilProfile', 'TReports', 'TReportCard', 'TNotes', 'TProfile', 'THelp', 'TImport', 'THomework', 'TFees', 'TFee', 'TCbt', 'TCbtMark']),
 ('Admin web app', ['AdminHome', 'Absent', 'Classes', 'ClassList', 'AClass', 'ATeachers', 'ATeacher', 'AStats',
                    'ATakeover', 'History', 'Import', 'Setup', 'Export', 'ANotes', 'AProfile', 'Help', 'States', 'AFees', 'AFee', 'AParents', 'AAdmissions', 'AStaffPay', 'AStaffImport', 'AExpenses', 'ACards', 'AInsight', 'AInsightPupil', 'AGoals', 'AReportSettings', 'ABus', 'ABusRoute', 'AStore', 'AStoreItem']),
 ('Parent web page', ['ParentPage', 'ParentPaid']),
 ('Pupil web page', ['PupilTest', 'PupilTestDone']),
 ('Network (owner) web app', ['NHome', 'NCampus', 'NCompare']),
]
COLS = 4
y = 0
for k, (name, items) in enumerate(sections):
    nid = 'wa%d' % k
    c['notes'][nid] = {'kind': 'title1', 'text': name, 'x': 0, 'y': y, 'w': 240, 'maxW': COLS * W + (COLS - 1) * GX, 'page': 'web-app'}
    y += TITLE
    for i, n in enumerate(items):
        f = n + '.dc.html'
        assert f in B, f
        B[f]['page'] = 'web-app'; B[f]['x'] = (i % COLS) * (W + GX); B[f]['y'] = y + (i // COLS) * (H + GY)
    y += ((len(items) - 1) // COLS + 1) * (H + GY) + 200

# old app section titles lived on the first page: retire them there
for t in ('t7', 't8', 't9'):
    if t in c['notes']:
        del c['notes'][t]
        if t in c.get('noteOrder', []): c['noteOrder'].remove(t)

M = json.load(open(SC + 'deploy/mboards.json'))
MW, MGX, MCOLS = 390, 80, 9
groups = [('Mobile app: sign in and shared', [m for m in M if not m['r'].startswith(('/t/', '/a/', '/n/'))]),
          ('Mobile app: teacher', [m for m in M if m['r'].startswith('/t/')]),
          ('Mobile app: admin', [m for m in M if m['r'].startswith('/a/')]),
          ('Mobile app: network owner', [m for m in M if m['r'].startswith('/n/')])]
y = 0
for k, (name, items) in enumerate(groups):
    nid = 'ma%d' % k
    c['notes'][nid] = {'kind': 'title1', 'text': name, 'x': 0, 'y': y, 'w': 240, 'maxW': MCOLS * MW + (MCOLS - 1) * MGX, 'page': 'mobile-app'}
    y += TITLE
    for r0 in range(0, len(items), MCOLS):
        row = items[r0:r0 + MCOLS]
        for i, m in enumerate(row):
            B[m['file']] = {'x': i * (MW + MGX), 'y': y, 'w': MW, 'h': m['h'], 'title': m['title'], 'page': 'mobile-app'}
            if m['file'] not in c['order']: c['order'].append(m['file'])
        y += max(m['h'] for m in row) + GY
    y += 200
for nid in [n for n in c['notes'] if n.startswith(('wa', 'ma'))]:
    if nid not in c.setdefault('noteOrder', []): c['noteOrder'].append(nid)
json.dump(c, open(OUT, 'w'), indent=2)
print('pages', [p['id'] for p in c['pages']], 'boards', len(B), 'web-app', sum(1 for b in B.values() if b.get('page') == 'web-app'), 'mobile', sum(1 for b in B.values() if b.get('page') == 'mobile-app'))
