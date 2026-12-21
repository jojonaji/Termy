# TERMY OVERNIGHT JOB (Jojo asleep; reviews in the morning)
Canvas: https://claude.ai/artifact/XCk9m1jJvaRqg9Qwgu2rgW (local copy artifact-files/f495ef1c-.../project/)
Mobile marketing site: https://claude.ai/artifact/BBnvN5Zqgg53CGAgxLBArR (scratchpad/mobile/, build2.py + extra.py -> index.html)
Skill to follow: anthropic-skills:jojo-design-process. Rules: no paid generation, boarding system deferred, NORI STUDIO link goes nowhere, reply nothing in threads unless comments arrive.
Always re-read canvas.json before publishing (Jojo rearranges boards). Generator for app screens: scratchpad/app/app.py -> scratchpad/app/out/*.dc.html

RULE (Jojo, 15/11): STOP USING FABLE. Never spawn agents with model "fable"; do the work directly on the session model.

## Brief
1. Design ALL remaining screens (desktop 1366x768): Teacher (attendance, grades upload, timetable, class stats, exam question builder with save/online edit/print) and Admin (school overview stats, manage teachers, per-class access+performance, take over a class). Every button/link leads to a page (skip external links).
2. Mobile marketing site: hero logo+line further LEFT, belt animation smaller, space cards out (clumped on entry).
3. Mobile APP screens + clickable prototype (admin + teacher).
4. Finally spawn best model (Agent model "fable", else opus) to do a full redesign polish pass over the whole system.

## Checklist
- [ ] 0 progress file + reminder (reminder set via send_later 180min, id trig_01QNAJiKEov7jnQK42sb5tT1)
- [ ] 1 mobile marketing hero fix, republish Version 4
- [x] 2 desktop app generator + screens published to canvas (new row on canvas.json)
- [x] 3 link audit: no href="#" in any board
- [x] 4 mobile app prototype (new standalone artifact), published
- [x] 5 fable/opus redesign pass agent launched + result checked (canvas Version 92, mobile app Version 2)
- [x] 6 final summary to Jojo (sent; open issues listed there)

## Notes / state log
- [x] 1 mobile marketing hero fix published as Version 4 (hero logo+beam left at 30%, belt 250px, cards 188x54 gap 34)
- app generator: scratchpad/app/{base.py,teacher.py,admin.py,build.py}; preview harness: NODE_PATH=$(npm root -g) node app/dcprev.js app/out app/shots Name1 Name2
- teacher screens DONE locally (12): TeacherHome Attendance TPupils TGrades TReports TTimetable TStats TExams TExamEditor TExamPrint TProfile TNotes (not yet published)
- NEXT: admin.py (AdminHome Classes AClass ATeachers ATeacher AStats ATakeover AProfile ANotes), patch old admin boards' sidebar nav + href="#", publish, canvas.json rows
- admin+teacher screens generated & copied into project/ (not yet published). Forgot/Export pages added. old boards nav+links patched.
- PUBLISHED canvas Version 91: 10 teacher + 9 admin new boards (rows at y=14100 and y=16000), old admin boards nav patched, dead links fixed (Forgot, Export pages). External-only href="#" left: NORI STUDIO/LinkedIn/Facebook/X in footers.
- NEXT: mobile APP prototype (standalone artifact, scratchpad/mobileapp/index.html), then Fable redesign agent (model "fable"), then final summary.
- PUBLISHED mobile app prototype v1: https://claude.ai/artifact/EuZkFqswxSuLPaGgSbBEQF (scratchpad/mobileapp/index.html, test: NODE_PATH=$(npm root -g) node mobileapp/test.js). 32 routes, hash routing, all links resolve.
- NEXT: step 5 = spawn Fable agent for full redesign pass (brief in this file below once launched), then step 6 summary.
- [~] 5 FABLE redesign agent LAUNCHED in background (agent id a8be9c6047c7d07c1, model fable) at ~11:00Z. If this session restarts and no result: check mcp list_sessions / TERMY_PROGRESS.md for its notes; if it never finished, relaunch with same brief (polish app screens + old admin boards + mobile app, publish both artifacts, link audit).
- 6 final summary to Jojo still to write after agent finishes.

## Step 5: redesign polish pass (in progress)
- backups: app_backup_prepolish/, mobileapp/index.prepolish.html
- harness now serves real fonts (scratchpad/fonts/) and the logo, so shots are faithful
- base.py REWRITTEN (new shell: grouped nav with glossy squircle icons, kpi(), linechart(), barchart(), hbars(), empty(), crumb(), write()); date is now TUESDAY 17/11/2026 (14/11 was a Saturday); SIZES sums to 640 with JSS 1A = 26
- teacher.py REWRITTEN (12 screens). Teacher links now go to TPupil / THelp / TImport (to be generated in admin.py with teacher shell)
- NEXT: admin.py rewrite + old boards (Absent ClassList History Import PupilProfile Setup States Help) + TPupil THelp TImport, screenshots, mobile, link audit, publish
- desktop: admin.py REWRITTEN incl. old boards (Absent ClassList History Import PupilProfile Setup States Help) + new TPupil THelp TImport; 34 boards build clean in harness, all screenshotted. Dynamic lists use div tables (.tb/.tr) not <table> (sc-for inside tbody gets foster-parented). NEXT: publish canvas, then mobile app polish.
- PUBLISHED canvas Version 92 (34 app boards regenerated, 3 new boards TPupil/TImport/THelp at y=17696 + note t9). Runtime facts learned from dc-runtime.js: template parsed via <template>.innerHTML after table tags are rewritten to sc-raw-*; sc-for/sc-if are Fragments; text holes render as span.sc-interp; style strings are parsed. NEXT: mobile app polish (mobileapp/index.html), test.js, publish, final report.
- mobile app REWRITTEN (mobileapp/index.html; backup index.prepolish.html); test.js extended (fonts, W=360 run, dead-link + clipping check, SHOTS env). Functional checks pass; fixing 2px overflow on a few routes, then publish mobile + final report.
- PUBLISHED mobile app Version 2 (https://claude.ai/artifact/EuZkFqswxSuLPaGgSbBEQF). test.js at 390 and 360: 32 routes, no overflow, no JS errors, no dead links; register/grades/exam/login interactions pass.
- [x] 5 redesign polish pass DONE: canvas Version 92 + mobile app Version 2. Remaining: step 6 final summary to Jojo (by the coordinator).
- Known leftovers: desktop boards not seen in the real Design canvas renderer (only the local harness, which now mimics sc-interp spans); admin "cover" actions open teacher-shell boards (Attendance/TGrades as Mrs Okonkwo); Classes/ATeachers rows all open the JSS 1C / Miss Okeke detail boards; Landing still shows 14/11/2026 as a date-format example (app uses Tue 17/11/2026); mobile /t/pupil is one profile (Chiamaka Eze) for every pupil link.

## Step 7: shadcn rebuild (Jojo 15/11: "rebuild the whole site with shadcn")
- Scope: EVERYTHING (marketing pages + 34 app boards + mobile app + mobile marketing site). Style: shadcn shape (8-12px radius, 1px soft borders, shadow-sm, ring focus, pill tab tracks, rounded chips) but TERMY colours (navy/blue/gold), logo and fonts. No Fable.
- Backups: project_backup_preshadcn/, app_backup_preshadcn/, mobileapp/index.preshadcn.html, mobile/index.preshadcn.html
- PUBLISHED canvas Version 102: 34 app boards (app/shad.py layer appended via base.py) + Landing Pricing About Team TeamA TeamC Contact Login SchoolCode Signup (compare/shad_site.py). Not done: footers FootA/B/C/CL, Main/Logo/Icons/Textures (library boards). NEXT: mobileapp/index.html, mobile/ marketing site, then summary.
- PUBLISHED mobile app Version 3 (shad layer in mobileapp/index.html) and mobile site Version 5 (mobile/shad_m.py exec'd in build2.py). Step 7 DONE except footers + library boards.
- Canvas V103-107: About gaps 24px; icons no boxes + blue nav icons; blue term chip; PURE shadcn (zinc) for tables, toasts, dialogs + NEW class dropdown & date picker on History (admin.py; backup admin.pre_dd.py). Mobile app not yet given pure-shadcn toasts/sheets/tables.
- Canvas V108: dropdown() helper + DD_JS in base.py; TGrades class+subject dropdowns (8 subjects, 3 classes w/ rotated names), TReports class+term dropdowns (others disabled). Mobile app V4: pure shadcn toasts/sheets/rows (backup index.pre_pure.html).
- V111: Forgot rebuilt as shadcn card (.scard in shad.py, admin.py forgot()). Jojo edits boards in canvas (V109/110 came from the page, e.g. Forgot radius). BEFORE next bulk app publish: read all live boards and diff against app/out; merge Jojo's edits, don't overwrite.
- V113 timetable hairlines; V114 profile pure shadcn; V115 ALL 34 app screens pure shadcn (app/pure.py: PURE css + sentence_labels() post-process in base.write; backups base.pre_pure.py shad.pre_pure.py). Blue/navy accent cards kept. Website pages + mobile NOT in this pass (Jojo chose app only).
- V119 softer light-blue chart glow. Mobile site V6: floating glass menu (mobile/menu_m.py exec'd in build2.py; backups build2.premenu.py index.premenu.html). Jojo installing Claude Code desktop on Windows; can't see Code tab.
- School logo strip (shared/logos.py, 8 made-up schools, marquee loop w/ edge fade): mobile site V7 centred hero, V8 strip; Landing canvas V120 strip inserted before ICON ARC.
- Mobile site V9: 'Why schools move off the book' rebuilt as bento (mobile/bento_m.py exec'd after menu_m.py; backup index.prebento.html). Desktop Landing comparison table NOT changed yet.
- Mobile site V10: bento redone in dark piplanning style (mobile/bento_m.py; previous colourful version in bento_m.v1.py / index.bento1.html).
- Mobile site V11: pricing plans bento (Starter wide, School+Network side by side, Network navy w/ white btn, Boarding wide) via CSS in bento_m.py.
- Mobile site V12: Jojo's 3D icons (images/27-31.png → icons3d/*.png + uris.py, white bg keyed out) replace icon row; 'Help' relabelled 'Class lists' (folder). Handshake icon was sent inline only — no file on disk; asked Jojo to resend.
- Canvas V121: Landing icon colours reverted to original softer set (punchy V95 colours undone). Logo strip kept. Waiting for Jojo's web-version icons.
- Mobile app V5: tab bar icons all blue; active keeps blue pill w/ white icon (backup index.pretabs.html). App rules doc: https://claude.ai/artifact/VU2TfBabPanwEY99dj7Bsg (Jojo reviewing, do nothing to it). Canvas V122 beam flare removed.
- Mobile app V6: soft bar charts (datachartpro style: paired #3d5afe/#8aa0ff, dashed grid, stagger grow, hover dim + dark tooltip; backup index.prebars.html) + floating pill nav (inactive icons blue, active grey pill w/ label; backup index.prepill.html). Desktop app bar charts NOT yet restyled.
- Nav bar options page https://claude.ai/artifact/RwaKp5byh5oW2nnwyyLAV6 (compare/navpick*.): A soft pill (current), B Apple Liquid Glass, C Material 3. Waiting for Jojo's pick to apply to mobile app.

- 16/11 Mobile app V8: nav = A pill (floats over content) + Liquid Glass lens on the open tab only, no shrink; A/B/C switcher removed (B/C CSS kept under data-nav for reference); bell icon border removed. Backups index.prenavpick / index.prelens.

- 16/11 Mobile app V9: SOFT layer (end of <style>, all #shell-scoped) from Fluentify/learning-timeline refs: soft lavender gradient ground, 28px borderless cards, pastel tiles (blue/yellow/periwinkle) on .c.k, navy .nv tile, round white icon buttons, dark pill buttons, pill tabs/seg/tags, hatched progress track, blue hero band removed. Nav unchanged. Backup index.presoft.html.

- 16/11 V11: stat-tile icons bubble-free (colour per tile); Teachers invite = round blue person-plus .fab beside h1, opens existing sheet (sticky button removed); forgot/signup get round back .iconb. Backup index.preinvite.html.

## Deploy (16/11)
- LIVE https://termy-demo.vercel.app (Vercel project termy-demo). / = desktop pages from LIVE canvas boards (deploylive/), phones -> /m (mobile site), /app = mobile app demo (sign in on /m or /login goes to app).
- Rebuild: re-read live boards into deploylive/project, then python3 -I deploy/build_site.py ; test: python3 -I deploy/serve.py deploy/site & + node deploy/check.js ; ship: python3 -I deploy/vercel_deploy.py deploy/site termy-demo (Vercel token is a network secret on the environment).
- 17/11 redeploy: pages fluid >=1366 (no centred 1366 box), nav full-bleed (radius 0, padding max(40px,4vw)); <1366 still zoom-to-fit.
- 17/11 Canvas V125: website boards (Landing Pricing About Team Contact TeamA TeamC) header square (radius 0) + padding max(40px,4vw), matches live site.
- 17/11 App V12: yellow demo note on sign-in (backup index.predemo.html); redeployed termy-demo.vercel.app.
- 17/11 redeploy: /web-app/<kebab> = 33 desktop app boards (live12), fit-to-window; desktop sign-in -> web app; /app on desktop -> web app, /web-app on phone -> /app; round "Try the demo app" FAB bottom-right on desktop (->/login) + mobile site (->/app); site content max-width clamp(1312px,84vw,1880px). check: deploy/check2.js
- 17/11 Canvas V126: pages [design "Look and website", web-app "Web app screens" (37 boards: sign-in row, teacher 4-col grid, admin grid; notes wa0-2; old t7-t9 removed), mobile-app "Mobile app screens" (32 static snapshot boards project/mobile/m-*.dc.html from deploy/mboards.js, 390 wide full height; notes ma0-2)]. Regenerate mobile boards after app changes: node deploy/mboards.js + deploy/pages_index.py (re-read live canvas.json into live13 first).
- 17/11 comment fixes (app V13 + canvas mobile boards + redeploy): icons no circles everywhere (.sq), home Yesterday note white, home 5-day chart -> lineChart(), card shadows off, register filters 3-col fit (All/To mark/Absent-late), P/A/L 38px, unmarked row grey stripe removed. Backup index.precircle.html.
- 17/11 comment round 2 (app V14, canvas, redeploy): grade boxes 38px, chart card white + no area fill, old .sq bubble rules removed, flat ground #f4f6fa, softer blue/dark tile shadows, stats weekly -> line chart (single-series lineChart), shadcn calendar (rounded tinted cells, pupil marks mP/mL/mA), bell no circle, report strip flat (.rstrip), round unread dot, .stick static at page end. Jojo had moved the nav in m-t-grades board; saved as deploy/m-t-grades.jojo-edit.dc.html, board regenerated.
- 17/11 round 3 (app V15): admin class grid light tints, avatars round (.av min-height 0), compact a.card.row, History present tile light blue (lb2). Boards: #tabs now first child of #shell (Jojo moved it there on Grades+Reports).
- 30/11 Project at /home/user/termy (canonical). Audit (impeccable method) + fixes: aria-pressed runtime, table roles, contrast; desktop web app soft layer app/soft.py; TeacherHome line chart. Canvas V134, app V16, redeployed.
- 30/11 Fluid gooey-follow buttons (shared/fluid.js): main buttons only, injected by build_site into site, web app, /m; inlined in mobileapp. Not in canvas boards (canvas runtime disallows script-built UI).
- 02/12 Live site was empty: Vercel got connected to GitHub and built an empty repo root. Added root vercel.json (build python3 deploy/build_site.py, output deploy/site). Deploy is now git push.
- 02/12 PWA live (/app installable, offline via shared/pwa/sw.js; tested on Pixel 7 emulation). Round 1 test plan doc: https://claude.ai/artifact/11jEX3gavHqY4BDWmPJCTH. Boarding discussed, not built.
- 02/12 Jojo confirmed on real iPhone: wordmark icon + offline (airplane mode) work. Root /sw.js (termy-v3) covers whole site; manifest scope / start /app.
- 02/12 Mock parent alerts in mobile app register: card after save + WhatsApp/SMS preview sheet (parentAlerts/alertCard/alertSheet). Demo only, nothing sent.
- 02/12 Cloudflare Workers live: https://termy.studiosbeon.workers.dev (auto-deploys from GitHub main via Workers Builds, wrangler.jsonc static assets). Full check passed: 33 screens, 42 links, redirects, offline (iPhone+Pixel emulation), parent alerts. SW termy-v4 stores clean copies of redirected pages. Vercel still live in parallel.

## 14/12/2026: Termy HQ and the demo lock-out

- Added `hq/index.html` (Termy HQ): overview and needs-attention list, school list, onboarding wizard with a 9-step checklist and readiness ring, offboarding checklist (notice, export, read-only, revoke, deletion date, archive), per-school features with start/end times, access rules (read-only switch, auto-suspend date, term-only access with grace days), feature matrix, activity log, backup/restore. Records live in the browser until a backend exists.
- Added the access gate (`shared/gate.js`, `gate.json`, `locked.html`): lock, wipe, link-expiry time, invite codes with revoke. Service worker v5 never caches the gate. 14 browser checks pass (lock, unlock, expiry, wipe, offline, codes, revoked code).
- Added `deploy/tombstone.py` to delete the site and make installed copies remove themselves.
- Tested in a desktop browser with mocked GitHub; not tested on a real phone, and not yet tested with a real GitHub token.

## 14/12/2026: Boarding module (standalone)

- Added `boarding/index.html`: a separate hostel-master app, not part of the website build and not deployed. Morning, prep and night roll calls (here, late, absent, exeat, sick bay), per-pupil remarks with quick phrases and a weekly "remarks done" ring, meal tickets and swipes (scan or type an ID, double swipes and empty tickets blocked, special diets flagged, guest meals), pocket-money wallets (deposit, spend, daily limit with override, lock). Two houses, 48 made-up pupils.
- Records live in the browser. 29 browser checks pass on a phone-sized screen; not tested on a real phone or with a real card scanner.
- Next: decide how it joins the main product (separate login, roles, parent view of remarks and wallet).

## 14/12/2026: Worker for the gate

- Added `worker/index.js` (Cloudflare Worker in front of the static site) and `docs/worker-setup.md`. Instant lock, server-enforced expiry and wipe, invite codes limited to a number of devices, brute-force slowdown. Falls back to the static site on any error or without KV.
- HQ publishes through the Worker when given the admin key and shows devices used per code with reset.
- Fixed: the service worker was caching `/api/check` (stale "allowed" answers); now excluded, service worker v6.
- 41 unit checks, plus end-to-end runs in the real Workers runtime (wrangler dev): lock, panic, expiry, codes, revoke, reset, HQ to Worker. Not yet run on the live Cloudflare account: KV and ADMIN_KEY still need to be set up (docs/worker-setup.md).

- Vercel retired (Dec 2026) at Jojo's request. Cloudflare (termy.studiosbeon.workers.dev) is the only live host. The Vercel project still exists until Jojo pauses or deletes it in the Vercel dashboard.

- 14 Dec: Worker switched on (KV termy-gate bound as GATE, ADMIN_KEY set as a runtime secret; the Builds box does not count). HQ shows "Instant (Worker)"; lock test passed. Added Reopen button in HQ, hid the code box on the paused screen. Mobile: pinned header, tab bar lifted for iPhone corners, glass count cards. Not yet tested: invite codes on the live Worker, installs on real phones.

## 18/12/2026: Nourico-style solid icons

- New icon set in `icon/library/nourico-set/` (27 icons, solid, rounded, real cut-outs, no colour tricks). `build.py` draws them with shapely and writes `icons.json`; `apply.py` swaps old outline icons inside built boards; `make_board.py` rebuilds the canvas board "Nourico-style icon set (draft)" (page 1, bottom).
- Swapped everywhere: mobile app (`ic()` in `mobileapp/index.html`), 32 mobile boards (rebuilt), 33 web boards (in place, hand edits kept), generator (`app/base.py` + `app/nourico.json`, CSS in `app/soft.py`). Arrows, chevrons, plus, tick, close and search stay as strokes.
- Landing glossy app-icon tiles left alone on purpose (Jojo). Mobile timetable card left as is (Jojo).
- Checked in desktop Chromium only (mobile app, TeacherHome, AdminHome, mobile More/Today); not on a real phone. Site build: 33 web-app screens, 0 bad links.

## 18/12/2026: Pricing plan and Fees and Payments (mobile)

- Added `docs/pricing-calculator.html` (private price planner, also an Artifact, not on the website), `docs/pricing-plan.md` (decisions so far) and `docs/competitor-quote-questions.md` (questions for other vendors). Competitor prices come from articles and are unverified.
- Decisions: free tier capped at 100 pupils; Complete bundle discount 15% (up to 20%); payroll replaced by staff payments tracking (record or import, no bank licence); fees with part payments and receipt-photo capture.
- Built Fees and Payments in the mobile app (`mobileapp/index.html`): admin Fees overview (collected, owed, by class, pupil list with Paid / Part paid / Unpaid tabs), teacher Fees for their class, pupil fee statement, Record payment sheet (method, amount, full or half balance, reference) and Receipt photo capture (camera or gallery, thumbnail kept with the payment). Links from Admin More, Admin Today and Teacher More. Mobile boards rebuilt (36, four new: Admin Fees, Admin Pupil fee, Teacher Fees, Teacher Pupil fee).
- Demo data only: one class of 26 pupils, a flat N185,000 fee, school totals are a made-up base plus anything recorded. Reminders and payment links are flash messages (SMS, WhatsApp and Paystack are not connected). Photos stay in memory only.
- Checked in desktop Chromium at 390px (all four routes, part payment, over-balance block, receipt photo upload, no page errors; `mobileapp/test.js` clean; site build 33 pages, 0 bad links). Not checked on a real phone or a real camera.
- Next: web boards for Fees, then Parent Connect (weekly digest), Homework, Admissions.

## 18/12/2026: Parent Connect, Homework, Admissions and the web fee boards

- Jojo's decisions: parents see the Paystack link in their Parent Connect page; messages go out only to parents who opt in; one flat fee (N185,000) for now while pricing is settled; build the rest and review next day.
- **Mobile app** (`mobileapp/index.html`): Parent Connect (admin: opt-in count, switches for weekly digest / late and absent alerts / fee reminders, digest preview, per-parent opt-in switches, "see what a parent sees"); parent page (`/p/home`: fee balance with Pay with Paystack, part payments, attendance week, homework to hand in, opt-in and WhatsApp/SMS switches; the demo payment updates the admin fee screens); Homework (teacher list, set homework sheet, per-pupil handed-in switches, remind parents of the missing, opted-in only); Admissions (pipeline tabs Applied, Test booked, Offered, Accepted, Declined; applicant page with next-step button; add applicant sheet). Fee reminders now say how many parents were messaged versus in-app only.
- **Desktop boards** (new, generated by `app/money.py`): AFees, AFee, TFees, TFee, AParents, ParentPage, THomework, AAdmissions. Sidebar links added in place to the other 33 admin and teacher boards with `app/inject_money_nav.py` (idempotent); `app/base.py` nav lists updated for the generator. Registered in `deploy/pages_index.py` and `deploy/build_site.py` (41 web-app screens, 0 bad links). Desktop boards are static layouts with working links, not interactive like the mobile app.
- Mobile boards rebuilt (42). Canvas now v184, mobile app artifact v30.
- Checked in desktop Chromium (390px app, 1366x768 boards): all new routes, opt-in toggles, parent part payment shows on the admin fee list, set homework, hand-in switch, admissions next step and add applicant; `mobileapp/test.js` clean; site check 0 bad links. Not checked on a real phone or camera.
- Demo only: nothing is sent, Paystack is not connected, the application link is a message, photos stay in memory.
- Not built yet: CBT, boarding, ID cards and expenses, network console, staff payments tracking (import from Excel or bank statement), a real backend.

## 18/12/2026: Staff pay (records only)

- Jojo chose staff payments tracking as the next build. No payroll, no money moves, no bank licence.
- **Mobile app**: Admin More, Money, Staff pay. Month tabs (Sep, Oct, Nov), recorded versus not recorded, per-staff page with history, Record payment sheet (bank transfer or cash, amount, date, reference), remove a record. Import payments: choose a real CSV file (an Excel sheet saved as CSV, or a bank statement export). Termy scans each row for a staff name (two name parts must match) and the first amount of N10,000 or more, shows Ready / Replaces / Skipped, and records the matched rows. A sample bank statement is built in. A live bank link is shown as "Later".
- **Desktop boards**: AStaffPay and AStaffImport (static layouts), "Staff pay" link added in place to the admin boards (`app/inject_money_nav.py`, idempotent). Mobile boards rebuilt (45). Canvas v185, mobile app artifact v31. Site: 43 web-app screens, 0 bad links.
- Checked in desktop Chromium: real CSV upload (3 of 4 rows matched, 1 skipped), sample statement, record and undo, over-empty amount blocked, no page errors; `mobileapp/test.js` clean.
- Limits: direct .xlsx import is not built (save as CSV first), names are matched by exact words only, staff and amounts are made-up demo data, records live in memory only, not on a real phone.

## 19/12/2026: Online test (CBT)

- Jojo chose "CBT then boarding". CBT sits on the existing exam paper, so there is one set of questions, not two.
- **Mobile app**: Teacher More, Online test. Open or close the test, time limit (15, 30, 45, 60 min), shuffle the questions, one try only, show the score at the end. Results list (handed in, to mark, not started), marking screen per pupil, and a pupil screen (pick your name, one question at a time, live countdown, auto hand-in when time is up, hand-in confirm, result screen). Preview as a pupil saves nothing; "Open the pupil screen" saves the result.
- Objective questions mark themselves from the answer key. Fill-in and theory are marked by the teacher; the score shows "to mark" until they are.
- **Desktop boards**: TCbt (results and settings), TCbtMark, PupilTest. "Online test" link added after Exam papers on the teacher boards (`app/inject_money_nav.py`, idempotent). Mobile boards rebuilt (49). Site: 46 web-app screens, 0 bad links.
- Checked in desktop Chromium: open and close, settings, mark theory answers, take the test as a pupil, hand in, one-try lock, timer auto-submit (fast-forwarded clock), no page errors; `mobileapp/test.js` clean. Not checked on a real phone.
- Limits: demo data only, nothing is sent online yet, no real pupil login or class code check, results live in memory, answers are not saved if the page is closed mid-test.
- Not built yet: boarding extras (cards and scanning), ID cards and expenses, network console, a real backend.

## 19/12/2026: Boarding extras (standalone, not on the website)

- `boarding/index.html` only. Not part of the site build or the live demo until Jojo says so.
- **ID cards**: Pupils, ID cards and PINs. One card per boarder (name, class, room, bed, Code 39 barcode of the pupil ID, PIN) with a Print the cards button (2 per row on paper).
- **Scanning**: Meals, Scan a card with the camera (phone browsers that support `BarcodeDetector`; others get a type-the-ID box). A hand scanner that types into the ID box already worked.
- **PIN**: spending pocket money now asks for the pupil's PIN. Demo PINs are derived from the ID and shown on the sheet; real ones would be random and kept private.
- **Parent updates**: new page built from today's roll calls (absent, sick bay, exeat) and remarks marked "share". Urgent ones first, Send or Send all (demo, nothing is sent). Saving a roll call with absences opens it; Today shows a "ready to send" banner.
- Checked in desktop Chromium: cards render (24), the barcode image decodes back to the right ID with a real decoder (zxing-cpp), typed-ID swipe, wrong and right PIN, parent updates and Send all, no page errors. Not checked: the camera scanner on a real phone, printing on paper, a physical hand scanner.
- Still open for boarding: real guardian opt-in per pupil, lost card reissue, ID card photo.

## 19/12/2026: Expenses and school ID cards

- **Mobile app** (Admin More): **Expenses** (month tabs, spent and change on last month, where it went by category, filter chips, add an expense with category, amount, what for, date and a receipt photo, one-expense page with receipt photo, remove) and **ID cards** (Pupils or Staff, printed versus needs photo, take a photo, print one or all, report lost and reissue with an R number). The card has a real Code 39 barcode of the ID number (same generator as boarding, decoded back correctly in the boarding test).
- **Desktop boards**: AExpenses and ACards (static layouts; the barcodes on the desktop card board are decorative). Nav links added in place (`app/inject_money_nav.py`). Mobile boards rebuilt (53). Site: 48 web-app screens, 0 bad links.
- Checked in desktop Chromium: add and remove an expense with a photo, totals and category bars update, month switch, print all, photo on a card, lost card reissue, staff tab, no page errors; `mobileapp/test.js` clean. Not checked on a real phone, camera or printer.
- Limits: demo data only; expenses are records, not payments; photos and records live in memory only; card printing is a message (no print layout yet); only JSS 1A pupils have names.
- Not built yet: network console, direct .xlsx import for staff pay, a real backend.

## 19/12/2026: Network console (owner view across campuses)

- Matches the pricing plan item "Network console, one view across campuses, N40,000 per extra campus". Demo group: Lakeview Group of Schools, 3 campuses, 1,540 pupils, 88 teachers (same numbers as the HQ demo).
- **Mobile app** (Admin More, Network console; own tab bar Network, Compare, Campuses): Network home (pupils, in school today weighted, fees collected, needs you, a card per campus with attendance and fees bars and flags), one-campus page (attendance this week, fees collected and owed, registers not marked, applications, spend, message or open as admin), Compare (attendance, fees, marked on time, spend per pupil, ranked bars), Campuses (add a campus, shows as Setting up until it has pupils).
- **Desktop boards**: NHome, NCampus, NCompare with their own "owner" nav (`app/base.py` role `net`). Mobile boards rebuilt (57). Site: 51 web-app screens, 0 bad links.
- Checked in desktop Chromium: all four routes, metric switch, add a campus and its setting-up page, no page errors; `mobileapp/test.js` clean. Not checked on a real phone.
- Limits: demo numbers only; no real owner login or multi-school data; "Open as admin" and "Message" are demo messages; campus fees use the one flat fee.
- Not built yet: direct .xlsx import for staff pay, a real backend, hooking the network view to HQ.

## 19/12/2026: Insight Pro (early warnings)

- Jojo ranked the next options "A<D<B<C" and, asked which end comes first, chose A: Insight Pro (N100 per pupil). The other options stay queued: Operations pack, Backend plan, Polish and fixes.
- **Mobile app**: Admin More, Insight Pro (18 classes with high and watch counts; only JSS 1A opens, it has the pupil names) and Teacher More, Class insight. The class page shows pupils to check, attendance and average score against last term, "does attendance matter here" (average score by attendance band, worked out from the same data), subjects this term against last, and a High / Watch / Watchlist list. A pupil page shows why they were flagged, last term against this term, and actions: message the parent (only if they opted in to Parent Connect), watchlist, mark as followed up.
- **Rules** (plain, shown to the user): attendance under 85%, attendance down 8 points or more, average score under 50, average score down 10 points or more, more than half of fees owed. Score 4 or more is High, 2 to 3 is Watch.
- **Desktop boards**: AInsight and AInsightPupil (same numbers as the mobile app), "Insight Pro" nav link added in place. Mobile boards rebuilt (62). Site: 53 web-app screens, 0 bad links.
- Checked in desktop Chromium: admin and teacher routes, filters, pupil page, message with opt-in check, watchlist, no page errors; `mobileapp/test.js` clean. Not checked on a real phone.
- Limits: the numbers come from a fixed formula, not real marks; last-term values are invented; the class average here (66) and attendance (93.1%) are close to, not identical with, the Class stats page; other classes show made-up counts.

## 19/12/2026: Goals on the stats page, and every button now goes somewhere

- **Jojo's ask (sent late, before bed):** every button on every screen must be clickable and lead somewhere; the stats page should scroll and breathe, with a card for the most important insight against the school's goal and a button where the admin sets goals and targets.
- **Stats page (mobile and desktop):** new "most important now" card driven by a chosen main goal (attendance, average score, pass rate or fees collected), a "School goals" section with progress bars and a "Set goals and targets" button, then the numbers, attendance by class, subject averages. More spacing between sections. Desktop AStats now scrolls inside the frame.
- **Set goals (mobile `/a/goals`, desktop `AGoals`):** pick the main goal, raise or lower four targets with plus and minus (limits shown), Suggest button, Save goes back to Statistics. Also linked from Admin More. Demo only: goals live in memory.
- **Dead buttons:** 16 button-looking spans on desktop boards (Save payment, Cancel, Pay with Paystack, Message, Set homework, Open the test, Save marks, Hand in test and others) are now real links (`app/linkbtn.py`, run by `app/build.py`, applied in place to the canvas). Two new boards give the payment and test buttons somewhere to land: `ParentPaid` (payment received) and `PupilTestDone` (test handed in). Mobile buttons that only showed a message now also take you to the next screen (`data-go`).
- **Not done:** filter tabs on some desktop money boards (All, Paid, Part paid, Unpaid) are still pictures of tabs. Operations pack: Jojo picked Transport and Stores before the message above; not started.

## 19/12/2026: Operations pack, first two modules (Transport and Stores), report card draft

- **Operations pack (N60,000 flat):** Jojo picked Transport and Stores first (Library later). Built at the Lite level, demo data only.
- **Transport** (mobile `/a/bus`, `/a/busone`; desktop `ABus`, `ABusRoute`): 3 routes with driver, plate, seats and riders; per-route roster by stop with an on-the-bus tick (morning and afternoon); "running late" 10, 20 or 30 min messages parents who opted in (demo: nothing sent); link to Bus costs under Expenses.
- **Stores** (mobile `/a/store`, `/a/storeone`, `/a/reorder`; desktop `AStore`, `AStoreItem`): 10 items with minimum levels, low-stock flags and filter, give out to a person or place, restock, add an item, reorder list with suggested amounts, Record the purchase goes to Expenses. Admin More has an Operations group; the desktop admin nav has an Operations group.
- **Report card redesign (draft only, not in the app):** `app/reportcard.py` builds an A4 portrait card (one page, checked as a PDF), Beyond principles, a loud term result, grades shown in shape so it prints on a black and white printer, a room for each subject's teacher comment, ruled space for the class teacher's comment and the principal's remarks, house colour accent. Previews in `docs/report-card/`. Waiting on Jojo's feedback before it goes into the app or the canvas.
- **Saved for later:** `docs/reference/id-card-house-colour-inspiration.webp`, Jojo's reference for ID cards coloured by sporting house.
- **Open:** Library is not built. Not checked on a real phone or a real printer.

## Report card: grade colours, conduct form, page 2 (draft)
- Grades now run green (A) to red (F) on the report card draft and in the app: A green, B light green, C yellow, D orange, E deep orange, F red hatched. Letters stay printed, so it still reads in black and white.
- Conduct dots take the same red to green colour by rating.
- Teacher conduct form in the mobile app (`/t/conduct`): six skills rated 1 to 5 per pupil, set all to 4, copy from previous pupil, teacher comment with tap-to-add phrases, progress "N of 26 done". The mobile report card view shows the ratings and comment.
- Page 2 of the report card draft ("Activities and honours"): honours and awards, extracurricular activities with performance, sporting achievements and house standing, groups and organisations with office held, hours and contribution, games master remark.
- Teacher form for page 2 (`/t/activities`): add honours, clubs, sports results and groups per pupil, rate performance.
- Checked in a browser only (Playwright). Not checked on a real phone or printer. Page 2 sample data is made up.

## Report card: print view and canvas board
- Approved draft is now built in. Mobile app `/t/card`: two A4 pages for the chosen pupil, made from the marks, conduct ratings, teacher comment and activities already in the app, with "Print or save as PDF". The report card page Print button opens it.
- Canvas: new board "Teacher: Printable report card (2 pages)" (TReportCard, 1736 by 1171, both pages at full size). The desktop Reports Print button links to it. Site: /t/card in the app and /web-app/t-report-card.
- Print view tested in a browser: 2 pages, no overflow, no errors. Not tested on a real phone or printer.
- Later (said "for now"): admin settings so each school sets its own logo, house colours, grading scale and skills teachers rate. Today the school name, crest, grading scale and skills list are fixed.

## Report card settings (admin)
- Mobile app `/a/rcset` (Admin More, Set up, "Report card"): school name, line under the name, principal, next term date, logo upload or crest colour, four sporting houses (name and colour), grading boundaries (A to E, with two presets; A green to F red stays), conduct skills (3 to 8, add and remove), one or two pages.
- Every report card, conduct form and grade tag in the app now reads these settings. Removing a skill also drops its saved ratings.
- Browser-tested only (settings, logo upload, print preview, conduct form). Settings are held in the demo state: they reset on reload, as everything else in the demo does. No desktop board for settings yet.

## Website fix: report card page, plus desktop settings board
- Fixed: the report card board on the live site (/web-app/t-report-card) had its header overlapping the table, because the shared app styles clash with the card's class names. The card now sits in an isolated frame, so it renders the same as the print version.
- New desktop board AReportSettings (/web-app/a-report-settings): school on the card, houses, grading scale, skills, pages, with a live preview. "Report card" link added to the admin side menu under Set up (injected in place into 33 boards).
- Checked in a browser against the built site: report card and settings pages render with no errors; link check 62 pages, 71 internal links, none broken.


## Sign-in screens fill any monitor
- Admin sign in, Class teacher access and Join Termy now fill the whole window on wide monitors (checked at 2560x1300, 1920x1080, 1366x768 and 900x700 in a browser): picture about 58%, white form pane for the rest, white to the edge, form content a little smaller and centred.
- Admin sign-in overlay step cards are capped at 380px so they match the teacher access page.
- Reset password keeps its grid, which now runs to the screen edge.
- Done in `deploy/build_site.py` (fluid auth layout); `Login.dc.html` only got the card width cap. Not checked on a real 32-inch monitor.

## Sign up screen matches the other sign-in screens
- Join Termy overlay step cards capped at 380px (same as admin and teacher). Wide-monitor layout (white to the edge, picture about 58%) was already shared; checked at 2560, 1920 and 1366 wide in a browser.

## Web-app screens fill any monitor
- All 61 web-app screens (`/web-app/...`) now fill the whole window: they scale up to 125% and then the layout grows wider, so there is no grey strip beside a fixed 1366 box. Checked in a browser at 2560x1300 and 1366x768: no horizontal overflow on any page.
- The printable report card board (`/web-app/t-report-card`) was cut off on the right on wide screens; it now scales both A4 pages to the window width, centred, and scrolls down.
- Done in `deploy/build_site.py`; canvas boards unchanged. Not checked on a real 32-inch monitor.

## Canvas comments: toggles, pupil test, campus card, banner
- Parent page and admin Parent Connect: every toggle is now a real switch you can click (with a short on/off message). The parent's "Send me updates" and "Use WhatsApp" lines change with the switch.
- Pupil test is now a working 5-question test: nothing is chosen at the start, you pick an answer, use Next and Back or the numbered chips, and the last question hands in. Answers are not saved anywhere (demo).
- Network campus: the attendance card and the "Today at the campus" card now size to their content and scroll once they reach the page maximum; more padding at the bottom of the attendance card.
- Report card settings: removed the grey outline on the info banner at the top of the page.
- Boards: ParentPage, AParents, PupilTest, NCampus, AReportSettings (generated from `app/money.py` and `app/admin.py`). Checked in a browser only.

## School goals: smaller stepper buttons
- The minus and plus buttons on Set your goals went from 52px to 36px (about 30% smaller), with a smaller symbol. They still step the value. Checked in a browser only.

## Month tabs: empty badge removed
- The month tabs on Expenses and Staff pay drew an empty grey badge (a dash) next to each month. The badge is now left out when there is no count. Checked in a browser only.

## Drag-to-read line charts, roomier Admin home lists, no coloured card edges
- Every line chart now has a draggable blue end dot: drag it (or use the arrow keys, Home and End when it has focus) across the line to read the value for each week or day, shown in the flag beside it. Desktop: School today, Teacher home, both Statistics boards. Mobile app: Teacher home and Statistics. Dragging does not open the card's link. On the mobile Teacher home the chart card is no longer one big link; only "Stats →" is.
- School today: "Needs you now" and "This morning" rows have the same roomy spacing and both lists scroll inside their cards; the chart and heatmap card heights were rebalanced.
- Class page: the "Lowest attendance" rows are plain hairline rows with a soft pill for the percentage, no embossed boxes.
- Removed the coloured strip at the start of cards: Statistics main-goal card, exam editor question cards, Compare toast, and the mobile exam question cards. The attendance register row status colours (present, absent, late) were left on purpose.
- Checked in a browser only (1366 wide and a 390 wide window); not on a real phone, touchscreen or 32-inch monitor.

## Typing in lists no longer drops the cursor
- On the score entry and exam editor boards (and the other boards with typed fields in repeated rows) the cursor left the box after every letter, so you had to click again. A small focus keeper in `app/base.py` (`FOCUS_JS`) now puts the cursor back in the same box, at the same spot, each time the list redraws. Added to TGrades, TExamEditor, TPupils, TReports, TImport, Import, Setup, ATeachers, AReportSettings and Forgot.
- Checked in a browser by typing into score boxes, question text, answer options and mid-word edits. The mobile app did not have this problem. Not checked on a real phone keyboard.

## Pop-ups on Admissions and Early warnings, working payment methods on the fee page
- Admissions: every applicant card opens a pop-up over a blurred page with the full details: phone, parent, age, last school, entrance test scores with a verdict, remarks, scholarship request and documents. Reject (asks for a reason, then confirms) or Accept. Accepting shows a congratulations message with confetti and the offer sent to the parent: place, term fees, scholarship taken off tuition, and what to pay to confirm. The card moves to the Offered column and the counts update. Offered applicants get "Mark as accepted"; accepted ones get "Enrol in a class". X button, Escape and clicking outside all close it.
- Early warnings: each pupil row opens a pop-up with attendance, average score and fees against last term, why they are flagged, comments from their teachers and what to focus on, with Message the parent, Add to watchlist and Mark as followed up. The All / High / Watch tabs work now, and "Open first pupil" opens the first pop-up. Click only; hover just tints the row.
- Fee statement (admin and teacher): the four methods are real tabs. Paystack link sends a link (demo, with a copy button). Bank transfer and Receipt photo ask for a file (real file picker) and an amount. Cash needs only an amount. Save payment adds a row, updates the balance, bar and status, and refuses more than the balance.
- Nothing real is sent or charged; files stay in the browser. Checked in a browser at 1366 only.

## Website mosaic cards now reshape with the pointer
- The "Replaces the paper register, not the way you teach" cards on the home page are now one 3 x 3 grid with 10px gaps. The grid tracks follow the pointer with the same maths as the Framer mosaic you sent (strength 2.4, radius 0.24, smoothness 0.11): the card under the pointer grows and its neighbours shrink, then it eases back to the centred layout when the pointer leaves. Rest layout has the "2 min" card biggest in the middle.
- Kept our colour flip: a card turns from blue to white when hovered. The small 2px lift was removed because the growing card replaces it. Corners are 18px like the reference.
- Because text cannot be cropped like photos, text scales with the card (container units) and secondary bits (chips, the 8 class buttons, the sub-line) hide when a card gets short, so nothing overflows. Checked at five pointer positions in a browser, no overflow. Touch screens and narrow windows (under 600px) keep the plain stacked layout. Not checked on a real 32-inch monitor or a touch device.

## Attendance history: click a day for its pop-up (on a branch, not live)
- Each school day on the History calendar is now a button. It opens a blurred pop-up with the day's timeline (register opened, saved, alerts sent, corrections) and the absent pupils with reasons. Holidays and "not marked yet" days show a short note. X, Escape and clicking outside close it. Checked in a browser at 1366 only.
- Kept on branch `claude/history-day-popup`; not merged to main, so not on the live site or the canvas yet.

## Pupil test locks Next until answered; no coloured edge on register rows
- Pupil test: "Next question" stays greyed out until an answer is picked on that question, with a small "Pick an answer to go on." hint. On the last question "Hand in test" is greyed until it is answered too. The numbered chips still let you jump around. Checked in a browser.
- Attendance register (desktop and mobile app): removed the coloured strip at the start of every pupil row. Status still shows in the P / A / L buttons, the pink Absent and cream Late row tint, and the status word on mobile.
- Mobile board snapshots were regenerated (they embed the same row style); only the register board was updated on the canvas.
