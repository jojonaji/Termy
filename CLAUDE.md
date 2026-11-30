# Termy

School register app for Nigerian schools: attendance first, then grades, exams, report cards and statistics. Owner: Jojo (product and design).

## Working here

- Read `.claude/skills/` before any design or deploy work:
  - `jojo-design-process`: how Jojo works and gives feedback.
  - `termy-design-system`: the approved look (mobile soft redesign, desktop site rules).
  - `termy-build-deploy`: rebuild and redeploy everything to termy-demo.vercel.app.
  - `termy-comment-workflow`: handling canvas comments.
- Ask clarifying questions, keep replies short, and end with a numbered "Your move" list.
- Be honest about what was checked in a browser versus on a real phone.
- Free tools and image generation only; don't sign up for paid services.
- Never put tokens, keys or personal emails in the repo. The Vercel token lives in the cloud environment's network secrets.
- Boarding schools are out of scope for now. The "NORI STUDIO" footer link goes nowhere on purpose.

## Layout

- `canvas/project/`: Design canvas boards (`*.dc.html`) and `canvas.json`. Mirror of https://claude.ai/artifact/XCk9m1jJvaRqg9Qwgu2rgW; always re-read the live canvas before overwriting.
- `app/`: Python generators for the desktop web app boards (`build.py`, `base.py`, `teacher.py`, `admin.py`, CSS layers `shad.py`, `pure.py`).
- `mobile/`: mobile marketing site generator (`build2.py` plus layers) and output `index.html`.
- `mobileapp/`: the mobile app demo (single `index.html`) and its tests.
- `deploy/`: site builder, Vercel deploy, local server, checks, mobile board snapshots.
- `media/`, `logos/`, `icon/`, `icons3d/`, `fonts/`: assets (fonts are local copies for offline screenshots).
- `docs/`: progress log, audits, saved hand edits.
