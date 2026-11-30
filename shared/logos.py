# Placeholder school logos (made-up names) for the "schools using Termy" strip.
MARKS = {
 'shield': '<path d="M12 2l8 3v6c0 5-3.5 8.5-8 11-4.5-2.5-8-6-8-11V5z"/>',
 'book': '<path d="M3 5c3-1.5 6-1.5 9 0 3-1.5 6-1.5 9 0v14c-3-1.5-6-1.5-9 0-3-1.5-6-1.5-9 0z"/><path d="M12 5v14" fill="none" stroke="#fff" stroke-width="1.4"/>',
 'sun': '<circle cx="12" cy="12" r="5"/><path d="M12 1v4M12 19v4M1 12h4M19 12h4M4.2 4.2l2.8 2.8M17 17l2.8 2.8M4.2 19.8L7 17M17 7l2.8-2.8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 'tree': '<path d="M12 2l7 9h-4l5 7H4l5-7H5z"/><rect x="11" y="18" width="2" height="4"/>',
 'star': '<path d="M12 2l3 6.5 7 1-5 5 1.2 7L12 18l-6.2 3.5L7 14.5l-5-5 7-1z"/>',
 'arch': '<path d="M3 22V11a9 9 0 0 1 18 0v11h-5v-8a4 4 0 0 0-8 0v8z"/>',
 'wave': '<path d="M2 9c3-3 6 3 10 0s7 3 10 0v4c-3 3-6-3-10 0s-7-3-10 0z"/><path d="M2 16c3-3 6 3 10 0s7 3 10 0v4c-3 3-6-3-10 0s-7-3-10 0z"/>',
 'crown': '<path d="M3 18l-1-11 6 4 4-7 4 7 6-4-1 11z"/><rect x="3" y="19" width="18" height="2.5"/>',
}
SCHOOLS = [
 ('shield', 'GREENFIELD', 'ACADEMY', "font:800 19px/1 'DM Sans',sans-serif;letter-spacing:.06em"),
 ('book', "St. Bridget's", 'College', "font:400 21px/1 Georgia,'Times New Roman',serif;letter-spacing:-.01em"),
 ('sun', 'brightstars', 'int’l school', "font:700 20px/1 'Space Grotesk',sans-serif;letter-spacing:-.04em"),
 ('tree', 'Oakridge', 'High School', "font:600 20px/1 'Instrument Sans',sans-serif"),
 ('crown', 'KINGS HEIGHTS', '', "font:900 17px/1 'DM Sans',sans-serif;letter-spacing:.12em"),
 ('wave', 'Lagoon', 'Grammar', "font:italic 400 22px/1 Georgia,serif"),
 ('arch', 'Royal Palm', 'COLLEGE', "font:700 19px/1 'Instrument Sans',sans-serif;letter-spacing:-.02em"),
 ('star', 'HILLCREST', 'SECONDARY', "font:600 18px/1 'Space Grotesk',sans-serif;letter-spacing:.08em"),
]
def logo(m, a, b, st):
    sub = ('<small>' + b + '</small>') if b else ''
    return ('<span class="slg"><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">' + MARKS[m] + '</svg>'
            '<span class="slt"><b style="' + st + '">' + a + '</b>' + sub + '</span></span>')
def strip(heading='Schools already taking their register on Termy', sub='Placeholder logos for now'):
    row = ''.join(logo(*s) for s in SCHOOLS)
    return ('<section class="slogos" aria-label="Schools using Termy"><p class="slh">' + heading + '</p>'
            '<div class="slv"><div class="slr">' + row + '<span class="slgap" aria-hidden="true"></span>' + row.replace('class="slg"', 'class="slg" aria-hidden="true"') + '<span class="slgap" aria-hidden="true"></span></div></div></section>')
CSS = r"""
.slogos{padding:44px 0 36px;text-align:center}
.slh{margin:0 auto 22px;font-size:15px;font-weight:500;color:#0d1330;letter-spacing:-.005em}
.slv{position:relative;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 18%,#000 82%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 18%,#000 82%,transparent 100%)}
.slr{display:flex;align-items:center;gap:56px;width:max-content;animation:slmove 36s linear infinite}
.slv:hover .slr{animation-play-state:paused}
.slg{display:inline-flex;align-items:center;gap:10px;color:#3f4659;opacity:.78;white-space:nowrap;transition:opacity .4s,color .4s}
.slg:hover{opacity:1;color:#0d1330}
.slt{display:flex;flex-direction:column;align-items:flex-start;text-align:left;gap:3px}
.slt small{font:600 9px/1 'Instrument Sans',sans-serif;letter-spacing:.18em;text-transform:uppercase;opacity:.75}
.slgap{width:0;flex:none}
@keyframes slmove{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.slr{animation:none}}
"""
