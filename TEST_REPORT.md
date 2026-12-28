# Test report: BlazeDemo booking journey

**Scope:** search → choose flight → pay → confirmation, plus light load.
**Environment:** https://blazedemo.com, Chromium (Playwright), Locust.
**Run date:** 28 December 2026

## Summary

| Result | Count |
|---|---|
| Happy-path checks passed | 5 / 5 |
| Defects confirmed (xfail) | 4 / 4 |
| Load: requests / failures / p95 | 291 / 0 / 880 ms |

## Load test

10 simulated passengers for 1 minute (Locust), mixing browsing, searching and booking.

| Step | Requests | Failures | Median | p95 |
|---|---|---|---|---|
| Home | 121 | 0 | 390 ms | 990 ms |
| Search | 100 | 0 | 420 ms | 940 ms |
| Choose flight | 35 | 0 | 450 ms | 840 ms |
| Pay | 35 | 0 | 420 ms | 810 ms |
| **All** | **291** | **0** | **420 ms** | **880 ms** |

No failures at this light load, about 5 requests a second. The slowest step at p95 was the
home page, close to one second. On a real booking site I'd agree a performance budget
(for example p95 under 1 second for search) and fail CI when it's breached.

## Defects

| ID | Severity | What happens | Why it matters on a real booking site |
|---|---|---|---|
| DEF-01 | High | The purchase page shows a fixed route ("TLV to SFO") instead of the route the passenger chose (searched Boston to London). | Passenger pays without seeing what they're buying; complaints and chargebacks. |
| DEF-02 | High | The price on the purchase page doesn't match the flight chosen: listed at $472.56, purchase page shows 400. | A price mismatch at checkout breaks trust and may breach consumer rules. |
| DEF-03 | Medium | The payment form can be submitted with every field empty and still confirms. | Bookings with no passenger or payment details reach fulfilment. |
| DEF-04 | Medium | Any text is accepted as a card number. | No validation; errors only surface later, if at all. |

All four were confirmed by the automated checks on the live site: each check failed on an
assertion about the page (not a timeout or missing element), so the behaviour is real.

## Recommendations

1. Fix DEF-01 and DEF-02 first: both put the wrong itinerary or price in front of a paying customer.
2. Add server-side validation on payment, then client-side hints.
3. Keep the suite running daily in CI so a fix that breaks again is caught the next morning.
