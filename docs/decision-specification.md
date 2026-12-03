# Capstone Decision Specification

> **AI use:** OpenAI Codex (GPT-5) assisted with planning this specification. The student selected the decision, constraints, evidence boundary, and validation plan and remains responsible for the analysis and decision. This analysis is for education only and is not investment advice.

## 1. Committee decision

**Intended user:** Meridian Foundation Reserve Committee.

**Decision horizon:** Seven-year reserve horizon with annual rebalancing. Corporate valuation evidence is dated September 30, 2026; portfolio-market inputs will retain their own published as-of date.

**Two required recommendations:**

1. **Action recommendation:** whether to authorize a TSLA satellite allocation and, if authorized, its maximum weight and operating conditions.
2. **System-use recommendation:** whether to approve, revise, defer, or reject the integrated system for committee decision use.

The system is a classroom decision-support tool. It does not authorize a trade or provide investment advice.

## 2. Reused work and integration boundary

| Component | Reused source | Capstone role | Material handoff |
| --- | --- | --- | --- |
| Corporate finance | `Project-1/tesla_fcff.py` and its dated source ledger | Tesla five-year FCFF/DCF valuation, downside case, and valuation guard | valuation gap, downside result, and corporate eligibility flag |
| Investment | `Project 2/lab13 files/portfolio.py` and `mandate.py` | long-only reserve allocation, return/volatility calculation, reserve and issuer constraints | TSLA maximum weight and allocation verdict |
| Generative AI | New bounded risk-extraction adapter | turns a cited management/filing excerpt into a proposed structured risk flag | cannot override the financial engines; it can impose a review hold or reduce the TSLA cap after validation and analyst confirmation |

The capstone will not present these as independent panels. The corporate component produces the TSLA eligibility and maximum allocation input used by the investment component.

## 3. Decision rules

The final frozen thresholds must be documented with units and justification in the data card. The initial design uses the following transparent rules:

| Rule | Initial value | Effect |
| --- | ---: | --- |
| Corporate valuation date | 2026-09-30 | locks Project 1 valuation evidence |
| Corporate result: watch/defer, do not initiate, or failed downside guard | n/a | TSLA maximum portfolio weight = 0% |
| Corporate result: valuation and downside guards pass | subject to final validation | TSLA becomes eligible up to a small satellite cap, initially no more than 5% |
| Reserve-eligible minimum | inherited from Meridian configuration | required portfolio constraint |
| Expected return objective | 6.5% annual, inherited pending revalidation | required portfolio constraint |
| Volatility limit | 10% annual provisional limit | required portfolio constraint |
| Issuer/concentration limit | 5% TSLA cap, stricter than the inherited 8% issuer limit | required portfolio constraint |

The final app must display every active rule, whether it passed, and why a failed rule stops or changes the recommendation.

## 4. AI component and guardrails

The application will accept a source-cited Tesla filing or earnings-call excerpt and send it to a generative-AI model with a narrow request: identify only supported operating/financial risks and return JSON matching a fixed schema. This is semantic work the deterministic valuation code cannot perform.

The initial API adapter is `ai_risk.py:call_purdue_genai`, using Purdue GenAI Studio's OpenAI-compatible non-streaming chat-completions endpoint and a model ID available to the user's account. It reads `GENAI_API_KEY` and optional `GENAI_MODEL` only from the local environment. The manual input route remains available if the API cannot be used.

Required controls:

- Store no API key in the repository; use a local environment variable and an `.env.example` with no secret.
- Reject output that is not valid JSON, lacks the source citation, uses an unsupported label, or gives a probability/risk score outside the allowed range.
- Show the exact prompt, source excerpt, raw response, parsed response, validation result, and analyst disposition.
- AI output may not alter the DCF assumptions or place an order. It may only trigger a visible review hold or reduce the allowable TSLA cap after explicit analyst confirmation.
- Record at least one challenge/correction of an AI output in `docs/validation-and-ai-use.md`.
- If API access fails, support the assignment's documented manual protocol: exact prompt, pasted output, validation, and analyst disposition.

## 5. Core scenarios and validation plan

### Base case

Use the frozen Project 1 Tesla valuation result and the frozen/revalidated Meridian portfolio data. Record the resulting corporate eligibility, TSLA cap, allocation, all mandate verdicts, and both recommendations.

### Locked Changed-Input Record

Before the run, the student writes and commits an AI-off prediction for one input that travels through both components. Candidate: lower Tesla terminal growth or FY2027 margin, which should reduce valuation support, change/zero the TSLA cap, and change the allocation/action recommendation. The record will contain the commit ID, old/new values and units, expected direction, actual result, decision effect, and failure diagnosis if needed.

### Cross-component contradiction test

Force a passing corporate case while the investment engine rejects the TSLA sleeve because of the concentration, reserve, or volatility constraint. Expected result: the system must display the disagreement, propose no ineligible allocation, and issue **defer/revise** for system use until the conflict is resolved.

### Other required checks

- Project 1 known-answer valuation/bridge checks continue to pass after reuse.
- Project 2 known-answer allocation/correlation/constraint checks continue to pass after reuse.
- Invalid valuation inputs and invalid portfolio correlations fail loudly.
- Malformed or unsupported AI output is rejected without changing the financial decision.
- A clean-user README cold run reaches saved visible output.

## 6. Conditions, limits, and reversal triggers

The final committee recommendation must name its material limits: dated valuation inputs, historical return estimates rather than forecasts, no live implementation-cost/tax analysis, a limited scenario set, and generative-AI extraction that remains a reviewed indicator rather than an authority.

Reverse or stop the action recommendation if the corporate downside guard fails, the portfolio becomes infeasible, the proposed TSLA sleeve breaches any mandate rule, source data become stale, or a validated AI risk flag requires review.

Reverse the system-use recommendation from pilot/defer to approval only after the documented tests, AI-output challenge, cold-run evidence, and committee-approved thresholds are complete.

## 7. Submission evidence map

The completed project will include `docs/decision-memo.md`, `docs/validation-and-ai-use.md`, `docs/launch-post.md`, a data card, cold-run record, three transcripts, a GitHub-link manifest with the named AI file/function, a runnable application, automated tests, and visible executed output. Edition A/B and PDFs are intentionally excluded under the capstone-specific instructions.
