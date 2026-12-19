"""Make every button-looking span on a board a real link (idempotent).
Run on a directory of .dc.html boards: python3 linkbtn.py <dir>"""
import re, sys, glob, os
MAP = {
 'AExpenses': {'Add a receipt photo': 'AExpenses', 'Save expense': 'AExpenses'},
 'AFee': {'Save payment': 'AFees', 'Cancel': 'AFees'},
 'TFee': {'Save payment': 'TFees', 'Cancel': 'TFees'},
 'AInsightPupil': {'Message the parent': 'AParents', 'Add to watchlist': 'AInsight', 'Mark as followed up': 'AInsight'},
 'NCampus': {'Message': 'NHome'},
 'ParentPage': {'Pay with Paystack': 'ParentPaid'},
 'PupilTest': {'Leave preview': 'TCbt', 'Hand in test': 'PupilTestDone', 'Back': 'TCbt', 'Next': 'PupilTestDone'},
 'TCbt': {'Open the test': 'TCbtMark'},
 'TCbtMark': {'Save marks': 'TCbt'},
 'THomework': {'Set homework': 'ParentPage'},
}
RX = re.compile(r'<span class="(btn[^"]*)" style="([^"]*?)pointer-events:none;?([^"]*)">(.*?)</span>', re.S)
def fix(board, html):
    m = MAP.get(board)
    if not m: return html, 0
    n = [0]
    def r(x):
        label = re.sub(r'<[^>]+>', '', x.group(4)).strip()
        if label not in m: return x.group(0)
        n[0] += 1
        st = (x.group(2) + x.group(3)).strip()
        return '<a class="%s" href="%s.dc.html"%s>%s</a>' % (x.group(1), m[label], (' style="%s"' % st) if st else '', x.group(4))
    return RX.sub(r, html), n[0]
def apply(d):
    tot = 0
    for b in MAP:
        f = os.path.join(d, b + '.dc.html')
        if not os.path.exists(f): continue
        h = open(f).read(); h2, n = fix(b, h)
        if n: open(f, 'w').write(h2); tot += n
    return tot
if __name__ == '__main__':
    print('linked', apply(sys.argv[1]))
