# Weekly status: Checkout rebuild, week of 2026-12-01

**At risk.** The payment sandbox access slipped three days, so the card flow test starts a week late.

## Done
- Order summary page shipped to staging and passes the layout review.
- Address validation cut median response from 1.8 s to 0.4 s.
- Refund webhook handler merged with 12 of 12 replayed events passing.

## Next
- Run the card flow end to end once sandbox access lands.
- Start the mobile checkout layout for the two smallest screen sizes.

## Blockers
- Payment sandbox credentials not issued to the test environment. Owner: payments integration lead. Ask: issue sandbox keys to the test environment by Wednesday 2026-12-03.

## Metrics
| Metric | Actual | Target |
|---|---|---|
| Checkout completion rate (staging test) | 71% | 85% |
| Address lookup median response | 0.4 s | under 0.5 s |
| Open defects, severity 1 or 2 | 2 | 0 by release |
