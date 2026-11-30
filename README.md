# Termy

The school register, made digital. Built for Nigerian schools: a teacher takes the class register in two minutes, and the head sees every unmarked class at a glance.

**Live demo:** https://termy-demo.vercel.app (sample data; nothing is saved)

| Path | What it is |
|---|---|
| `/` | Marketing website (phones are sent to `/m`) |
| `/login` | Desktop sign-in → desktop web app (`/web-app/...`) |
| `/m` | Mobile marketing site |
| `/app` | Mobile app demo (laptops are sent to the web app) |

Demo class code: `JSS1A7`.

## Build

```bash
python3 -I deploy/build_site.py                # builds deploy/site
python3 -I deploy/serve.py deploy/site &       # local preview on :8765
NODE_PATH=$(npm root -g) node deploy/check2.js # link and routing checks
NODE_PATH=$(npm root -g) node mobileapp/test.js
```

Deploying and canvas syncing are described in `.claude/skills/termy-build-deploy/SKILL.md`.

Requires Python 3 and Node with Playwright (Chromium).
