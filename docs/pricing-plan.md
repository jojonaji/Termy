# Termy pricing plan (decisions so far)

Status: working plan agreed with Jojo on 18/12/2026. Prices are drafts to test, not final. The live model is the private price planner (docs/pricing-calculator.html, also an Artifact).

## Model
- A base plan by school size, plus add-on modules priced per pupil, per staff, per boarder or flat. Schools pick what they want.
- Free tier capped at **100 pupils** (attendance only).
- **Complete bundle discount**: default 15%, can go to 20%. Applies only when Parent Connect, Fees and Payments, and Homework are all on.
- Nigeria first (naira, per term). Kenya later. States adopting Termy for all schools is the long-term goal.

## Base plan (per term)
| Pupils | Price |
|---|---|
| up to 100 | free |
| up to 150 | N75,000 |
| up to 400 | N180,000 |
| up to 800 | N350,000 |
| up to 1,500 | N600,000 |
| above 1,500 | N400 per pupil |

## Modules (per term)
| Module | Draft price |
|---|---|
| Parent Connect (digest, alerts) | N350 per pupil |
| Fees and Payments | N150 per pupil |
| Homework | N100 per pupil |
| CBT | N250 per pupil tested |
| Staff payments tracking | N1,200 per staff |
| Admissions | N40,000 flat |
| Operations pack | N60,000 flat |
| Boarding | N300 per boarder (off the website and demo until Jojo says) |
| Insight Pro | N100 per pupil |
| Network console | N40,000 per extra campus |
| Onboarding fee | N150,000 once |

## Scope decisions
- **No payroll.** Staff payments tracking only: record payments, or import them from an Excel sheet or a bank statement. No bank licence or partner needed.
- **Fees** include part payments, arrears, and receipt-photo capture: a teacher photographs the parent's receipt and fills in the details.
- Card wallet (swipe, barcode, PIN) needs a licensed bank partner (CBN stored-value rules). Parked.

## Running costs (model)
- Infrastructure is about 3% of revenue. Messaging is about N180 per pupil per term (17.5 messages at about N10.3 each).
- Competitor prices come from promotional articles and are not verified with vendors.

## Build order (approved)
1. Fees and Payments  2. Parent Connect  3. Homework  4. Admissions  5. CBT  6. Boarding  7. ID cards and expenses  8. Network console
