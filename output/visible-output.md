# Tesla-Informed Meridian — Visible Executed Output

> **AI use:** Codex supported development; the in-app AI risk workflow is guarded and reviewed. The student remains responsible for the analysis and decision. Education only; not investment advice.

**Corporate valuation date:** 2026-09-30  
**Portfolio price-data boundary:** 2026-10-22 download; monthly price history through 2026-10

## Frozen base case

- Corporate intrinsic value / downside value / market reference: $21.21 / $18.38 / $354.81
- Corporate valuation upside: -94.02%
- Corporate guard: FAIL — DCF upside of -94.0% is below the required 20.0%.
- TSLA maximum weight handed to portfolio engine: 0%
- Portfolio allocation: SGOV 60%, VGIT 0%, VCIT 0%, ACWI 40%, TSLA 0%
- Expected return / volatility / reserve-eligible weight: 6.61% / 5.99% / 60.00%
- Portfolio guard: PASS — Lowest-volatility feasible grid allocation.
- Action recommendation: Do not authorize a TSLA allocation; retain TSLA on the watch list.
- System-use recommendation: Defer system approval pending a corporate case that passes the documented guards.

## Locked market-reference-price stress ($354.81 to $15.00)

- Corporate intrinsic value / downside value / market reference: $21.21 / $18.38 / $15.00
- Corporate valuation upside: 41.40%
- Corporate guard: PASS — Valuation and downside guards pass.
- TSLA maximum weight handed to portfolio engine: 5%
- Portfolio allocation: SGOV 60%, VGIT 0%, VCIT 0%, ACWI 40%, TSLA 0%
- Expected return / volatility / reserve-eligible weight: 6.61% / 5.99% / 60.00%
- Portfolio guard: PASS — Lowest-volatility feasible grid allocation.
- Action recommendation: Authorize at most a 5% TSLA satellite sleeve, subject to all displayed constraints.
- System-use recommendation: Approve a non-funded pilot; validate live implementation costs before any adoption.

## Corporate-pass scenario

- Corporate intrinsic value / downside value / market reference: $500.00 / $300.00 / $354.81
- Corporate valuation upside: 40.92%
- Corporate guard: PASS — Valuation and downside guards pass.
- TSLA maximum weight handed to portfolio engine: 5%
- Portfolio allocation: SGOV 60%, VGIT 0%, VCIT 0%, ACWI 40%, TSLA 0%
- Expected return / volatility / reserve-eligible weight: 6.61% / 5.99% / 60.00%
- Portfolio guard: PASS — Lowest-volatility feasible grid allocation.
- Action recommendation: Authorize at most a 5% TSLA satellite sleeve, subject to all displayed constraints.
- System-use recommendation: Approve a non-funded pilot; validate live implementation costs before any adoption.

## Cross-component contradiction test

This scenario forces a corporate-pass case while raising the reserve minimum to 95%. It must not return an ineligible allocation.

## Corporate-pass but portfolio-infeasible scenario

- Corporate intrinsic value / downside value / market reference: $500.00 / $300.00 / $354.81
- Corporate valuation upside: 40.92%
- Corporate guard: PASS — Valuation and downside guards pass.
- TSLA maximum weight handed to portfolio engine: 5%
- Portfolio allocation: No feasible allocation.
- Expected return / volatility / reserve-eligible weight: N/A / N/A / N/A
- Portfolio guard: FAIL — No feasible long-only portfolio meets all active constraints.
- Action recommendation: Do not authorize a TSLA allocation; the integrated constraints are infeasible.
- System-use recommendation: Revise the system because the corporate and portfolio components cannot produce an eligible action.

## AI guard test

- PASS: malformed AI output rejected (AI output is not valid JSON.)

## Interpretation

The frozen corporate valuation does not support a TSLA allocation, so the system passes a 0% TSLA cap to the portfolio engine and recommends watch/defer. A corporate-pass scenario can pass a 5% cap, but a conflicting portfolio constraint stops the process rather than overriding the mandate. The TSLA scenario inputs require a dated documented price series before the system can be approved beyond a non-funded pilot.
