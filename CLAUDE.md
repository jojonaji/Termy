# Termy

School register app for Nigerian schools: attendance first, then grades, exams, report cards and statistics. Owner: Jojo (product and design).

## Working here

- Read `.claude/skills/` before any design or deploy work:
  - `jojo-design-process`: how Jojo works and gives feedback.
  - `termy-design-system`: the approved look (mobile soft redesign, desktop site rules).
  - `termy-build-deploy`: rebuild and redeploy everything. Live host is Cloudflare (termy.studiosbeon.workers.dev), auto-deployed on `git push` to main. Vercel is retired (Dec 2026); do not deploy there.
  - `termy-comment-workflow`: handling canvas comments.
- Ask clarifying questions, keep replies short, and end with a numbered "Your move" list.
- Be honest about what was checked in a browser versus on a real phone.
- Free tools and image generation only; don't sign up for paid services.
- Never put tokens, keys or personal emails in the repo. Any host tokens live in the cloud environment's network secrets.
- Boarding (hostel roll call, prep, remarks, meals, pocket money) is built separately in `boarding/` and is NOT part of the website build or the live demo until Jojo says so. The "NORI STUDIO" footer link goes nowhere on purpose.

## Layout

- `canvas/project/`: Design canvas boards (`*.dc.html`) and `canvas.json`. Mirror of https://claude.ai/artifact/XCk9m1jJvaRqg9Qwgu2rgW; always re-read the live canvas before overwriting.
- `app/`: Python generators for the desktop web app boards (`build.py`, `base.py`, `teacher.py`, `admin.py`, CSS layers `shad.py`, `pure.py`).
- `mobile/`: mobile marketing site generator (`build2.py` plus layers) and output `index.html`.
- `mobileapp/`: the mobile app demo (single `index.html`) and its tests.
- `deploy/`: site builder, old Vercel deploy script (retired), local server, checks, mobile board snapshots.
- `media/`, `logos/`, `icon/`, `icons3d/`, `fonts/`: assets (fonts are local copies for offline screenshots).
- `hq/`: Termy HQ, the staff console for managing schools, features and the demo lock-out (`hq/index.html`, deployed unlisted at `/hq`).
- `shared/gate.js`, `gate.json`, `locked.html`: the access gate injected into every public page; `deploy/tombstone.py` replaces the site with a "removed" page.
- `boarding/`: standalone hostel module prototype (not deployed).
- `docs/`: progress log, audits, saved hand edits.
