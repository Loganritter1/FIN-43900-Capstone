# Meridian Foundation Reserve Committee — Tesla-Informed Decision Memo

> **AI use:** OpenAI Codex (GPT-5) supported planning, code, documentation, and the guarded generative-AI feature. The student selected the inputs and decision rules, reviewed the evidence, and remains responsible for the analysis and decision. This analysis is for education only and is not investment advice.

## Committee ask and recommendation

**Ask:** Decide whether to authorize a TSLA satellite allocation in the Meridian Foundation Reserve and whether to approve the integrated decision system for committee use.

**Recommendation:** Do **not** authorize a TSLA allocation at the frozen valuation date; retain TSLA on the watch list. **Defer** approval of the integrated system for live committee decision use. A non-funded pilot may be considered only after a dated TSLA market-data series, implementation-cost treatment, and a cold-run check are in place.

The intended user is the Meridian Foundation Reserve Committee. The decision horizon is seven years with annual rebalancing. The system is an educational decision-support tool; it neither forecasts market returns nor authorizes a trade.

## What the integrated system does

The system reuses the dated Project 1 Tesla FCFF valuation and Project 2 Meridian constrained-allocation engine. Tesla's corporate result is not displayed beside the portfolio as a separate dashboard: it creates the TSLA allocation cap handed to the investment engine. A failed corporate guard sets the cap to 0%; a passing case may allow no more than 5%, subject to long-only, return, volatility, reserve, and concentration constraints.

At the September 30, 2026 corporate boundary, Project 1's DCF produces $21.21 per share against a $354.81 market reference, or -94.02% valuation upside. The $18.38 downside sensitivity is also below the required downside guard. Both results fail the corporate entry rule, so the investment engine receives a 0% TSLA cap.

Using Project 2's frozen Yahoo adjusted-close ETF data downloaded October 22, 2026, the lowest-volatility eligible core allocation remains 60% SGOV and 40% ACWI. Its historical estimated annual return is 6.61%, annual volatility is 5.99%, and reserve-eligible weight is 60%. These are historical estimates, not forecasts. The portfolio outcome does not override the corporate guard: an otherwise feasible core portfolio does not make TSLA eligible.

## Validation and challenge evidence

The system rejects invalid or asymmetric correlations, invalid price cells, and malformed AI output. Twelve automated tests pass, including known behavior for the corporate-to-portfolio handoff, the locked market-price change, a confirmed high-severity AI review hold, an infeasible reserve constraint, and a mocked Purdue API response.

The completed Locked Changed-Input Record lowered only the market reference price from $354.81 to $15.00 per share. With intrinsic value held at $21.21, DCF upside changed from -94.0% to 41.4%, so the corporate guard passed and handed the portfolio engine a 5% TSLA cap. The lowest-volatility portfolio still selected 0% TSLA. That difference is a deliberate decision-use finding: a corporate eligibility cap is a limit, not an instruction to fund a position. It reinforces the frozen-base no-allocation/defer recommendation rather than replacing it.

The cross-component challenge deliberately creates a corporate-pass case ($500 intrinsic value and $300 downside value) but imposes a 95% reserve minimum. The portfolio engine returns no feasible allocation. The system does not force a TSLA position; it changes the action recommendation to no authorization and the system recommendation to revise. This is the intended behavior when corporate enthusiasm conflicts with portfolio rules.

The generative-AI component in `ai_risk.py:call_purdue_genai` reads a source-cited management or filing excerpt and proposes one constrained risk label in JSON. `validate_model_output` rejects invalid structure, unsupported labels, missing evidence, and mismatched citations. Only an analyst-confirmed high-severity label can impose a review hold; it cannot change DCF inputs or place a trade. The API uses a local `GENAI_API_KEY`, never a committed secret, with the course-approved manual prompt/output/validation route retained as fallback.

## Conditions and reversal triggers

Do not change the current action recommendation unless the corporate valuation and downside guard pass using refreshed, documented evidence. Even then, TSLA cannot exceed 5% and must pass every portfolio rule.

Stop or reverse the recommendation if any of the following occurs:

- the corporate downside guard fails or source inputs become stale;
- no long-only portfolio satisfies the expected-return, reserve, volatility, or concentration constraints;
- an analyst-confirmed high-severity AI extraction requires review;
- transaction costs, taxes, liquidity, or turnover make the portfolio infeasible; or
- a documented input challenge materially changes the allocation or system-use verdict.

For a non-funded pilot, require a documented TSLA price series and correlations, corrected AI-output challenge evidence, a fresh cold run, and approved implementation-cost assumptions. Do not move from pilot to live decision use until the committee explicitly decides whether an eligible 5% sleeve must be funded or may remain at 0%, and the resulting portfolio passes every active constraint.
