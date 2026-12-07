# Capstone Video Scripts and Screen Directions

Use these as speaking notes, not something you must recite perfectly. Keep your face on camera, use a normal conversational pace, and correct YouTube captions after upload. Do not display an API key, `.env` file, password, or private browser tab.

Every video begins with this disclosure:

> I used OpenAI Codex, GPT-5, for development support, and this system contains a guarded generative-AI risk-extraction component. I reviewed the evidence and made the analysis and decision myself. This is for education only and is not investment advice.

## Video 1 — How I built it with AI

**Target length:** 4–5 minutes. **Maximum:** 6 minutes.

### Before recording

- Open the GitHub repository, README, `ai_risk.py`, and `docs/validation-and-ai-use.md` in separate tabs.
- Keep your face visible beside the shared screen.

### Script

**[0:00 — Face on camera; show the repository README]**

> I used OpenAI Codex, GPT-5, for development support, and this system contains a guarded generative-AI risk-extraction component. I reviewed the evidence and made the analysis and decision myself. This is for education only and is not investment advice.
>
> This capstone is the Tesla-Informed Meridian Decision System. It answers two committee questions: first, whether Tesla can be included as a small satellite position in the Meridian Foundation Reserve; and second, whether the committee should approve, revise, defer, or reject the system for decision use.

**[0:40 — Show `README.md` and `docs/decision-specification.md`]**

> I did not build a third unrelated project. I reused and repaired two earlier projects. Project 1 supplied the dated Tesla FCFF valuation and downside analysis. Project 2 supplied the constrained Meridian reserve-portfolio engine. The important integration is that the corporate result becomes a portfolio input: if Tesla fails the corporate guard, the portfolio engine receives a zero percent TSLA cap. If it passes, TSLA can only be considered up to five percent.

**[1:30 — Show `ai_risk.py`, especially the prompt and validation functions]**

> The required generative-AI component is intentionally narrow. It reads a source-cited filing or management excerpt and returns one structured risk label in JSON. My deterministic code cannot decide whether text from a filing is about demand, margin, capital expenditure, liquidity, regulation, or competition. The AI can assist with that extraction, but the response is guarded.
>
> The app rejects output that is not valid JSON, uses an unsupported label, lacks evidence, or has a citation that does not match the source. A high-severity flag only creates a review hold after an analyst confirms it. The AI cannot change the DCF, select an allocation, or authorize a trade.

**[2:35 — Show the completed AI-output challenge in `validation-and-ai-use.md`]**

> I also documented a case where I challenged the AI. Using Tesla’s 2025 Form 10-K discussion of expected 2026 capital expenditures above twenty billion dollars, the initial output labeled the risk high severity. I reviewed the excerpt and concluded that it supports elevated planned capital expenditures, but it does not establish financial distress or a funding shortfall. I corrected the severity to medium. The final medium result passed the validation guard and did not create a hold.

**[3:35 — Show the source ledger and validation record]**

> AI helped with development support and the bounded text extraction. I selected the decision rules, the source evidence, the valuation inputs, and the recommendation. The source ledger, tests, and locked changed-input record make those choices reviewable.

**[4:10 — Face on camera]**

> The main design choice is that AI is a constrained indicator, not an authority. The financial analysis and final committee decision remain mine.

## Video 2 — Technical Overview

**Target length:** 7–8 minutes. **Maximum:** 10 minutes.

### Before recording

- Open PowerShell in the `Capstone` folder.
- Start the app with `python -m streamlit run app.py`.
- Have `output/visible-output.md`, `docs/validation-and-ai-use.md`, and the tests ready in separate tabs.
- Do not show a terminal containing any API key.

### Script

**[0:00 — Face on camera; then show the running app]**

> I used OpenAI Codex, GPT-5, for development support, and this system contains a guarded generative-AI risk-extraction component. I reviewed the evidence and made the analysis and decision myself. This is for education only and is not investment advice.
>
> This is the running Tesla-Informed Meridian Decision System. I will show the full technical flow from corporate valuation to the portfolio recommendation.

**[0:35 — Point to the three corporate input boxes]**

> The three corporate inputs are Tesla intrinsic value per share, downside value per share, and market reference price. The frozen Project 1 base values are twenty-one dollars and twenty-one cents intrinsic value, eighteen dollars and thirty-eight cents downside value, and a three-hundred-fifty-four-dollar-and-eighty-one-cent market reference price dated September 30, 2026.

**[1:15 — Point to Corporate guard and TSLA cap]**

> The corporate guard calculates valuation upside and checks the downside condition. In the frozen base case, upside is negative ninety-four percent, so the corporate guard fails. That result is not just displayed: it passes a zero percent TSLA maximum weight to the portfolio engine.

**[1:55 — Point to Portfolio outcome and Committee recommendations]**

> The investment component reuses the Meridian long-only reserve allocation engine. It uses the frozen SGOV, VGIT, VCIT, and ACWI data, along with return, volatility, reserve, and concentration constraints. The base allocation is sixty percent SGOV and forty percent ACWI, with zero TSLA. The action is not to authorize TSLA and retain it on the watch list. The system-use recommendation is to defer live decision use.

**[2:45 — Show the optional AI risk-review section]**

> This section is the bounded AI workflow. I can enter a source citation, excerpt, and either the Purdue GenAI response or the documented manual fallback. The app validates the response before using it. The completed example is capital expenditure risk at medium severity. Because it is medium, the review hold is false. A high-severity result would still require explicit analyst confirmation before imposing a hold.

**[3:45 — Show `capstone_engine.py` or explain data flow diagrammatically]**

> The central technical handoff is corporate eligibility to portfolio cap. Failed corporate eligibility, or a confirmed high-severity AI review hold, sets the cap to zero. Passed corporate eligibility permits no more than a five percent cap. The portfolio engine then independently checks whether a feasible allocation exists. That prevents a positive corporate view from overriding the mandate.

**[4:40 — Show `output/visible-output.md`]**

> This visible executed output lets a reviewer see the material inputs, as-of dates, results, and recommendation without starting the app. It includes the frozen base case, the locked changed-input test, a corporate-pass scenario, and the cross-component contradiction test.

**[5:25 — Show the locked changed-input record]**

> For the locked changed-input record, I wrote and committed my AI-off prediction before changing the market reference price from three-hundred-fifty-four dollars and eighty-one cents to fifteen dollars. The result differed from my expectation: holding intrinsic value fixed while lowering the denominator increased the DCF upside to forty-one-point-four percent. The corporate guard passed and the cap became five percent. But the lowest-volatility portfolio still selected zero percent TSLA. That shows eligibility is a limit, not an instruction to fund a position.

**[6:30 — Show the 95% reserve infeasibility case and the test output]**

> The cross-component failure test forces a corporate-pass case while raising the reserve minimum to ninety-five percent. No feasible portfolio exists, and the system recommends no authorization and revision rather than forcing an ineligible result. The test suite has twelve passing tests covering the handoff, malformed AI output, high-risk confirmation, correlation safety, the changed-input case, and infeasibility.

**[7:30 — Face on camera]**

> The system is technically reproducible, but it is deliberately not approved for live use until the remaining implementation assumptions and dated TSLA market series are documented.

## Video 3 — Committee Presentation

**Target length:** 5–6 minutes. **Maximum:** 8 minutes.

### Before recording

- Start the Streamlit app before the recording begins.
- Make the live app the first thing on screen. This is required.
- Use the frozen base inputs: intrinsic value `$21.21`, downside value `$18.38`, market reference price `$354.81`.

### Script

**[0:00 — The live, running app must be visible first; keep face on camera]**

> I used OpenAI Codex, GPT-5, for development support, and this system contains a guarded generative-AI risk-extraction component. I reviewed the evidence and made the analysis and decision myself. This is for education only and is not investment advice.
>
> This committee presentation asks for two decisions: whether to authorize a TSLA satellite allocation in the Meridian Foundation Reserve, and whether to approve, revise, defer, or reject this integrated system for committee use.

**[0:40 — Show frozen corporate inputs and Corporate guard]**

> The frozen Project 1 valuation is dated September 30, 2026. Tesla’s intrinsic value is twenty-one dollars and twenty-one cents per share, compared with a market reference price of three-hundred-fifty-four dollars and eighty-one cents. That produces negative ninety-four percent valuation upside. The downside value of eighteen dollars and thirty-eight cents also fails the corporate guard.

**[1:25 — Show the TSLA cap and portfolio outcome]**

> Because the corporate guard fails, the system sends a zero percent TSLA cap to the investment engine. The resulting feasible core reserve allocation is sixty percent SGOV and forty percent ACWI. It has a historical estimated annual return of six-point-six-one percent, volatility of five-point-nine-nine percent, and sixty percent reserve-eligible weight. A feasible core portfolio does not override failed corporate evidence.

**[2:15 — Show Committee recommendations]**

> My action recommendation is: do not authorize a TSLA allocation at the frozen valuation date; retain TSLA on the watch list. My system-use recommendation is: defer live committee decision use. These are separate recommendations because a system can calculate correctly and still lack the evidence required for live deployment.

**[2:55 — Show `visible-output.md` or changed-input record]**

> The locked changed-input test proves the integration travels end to end. When I lowered only the market reference price to fifteen dollars, the valuation guard passed and the corporate component allowed a five percent TSLA cap. But the lowest-volatility portfolio still selected zero percent TSLA. The conclusion is important: eligibility is a ceiling, not a trade order. The committee must not treat a five percent cap as a required allocation.

**[3:55 — Explain risks/reversal triggers]**

> I would reverse or stop this recommendation if the corporate downside guard fails, the portfolio becomes infeasible, source inputs become stale, a validated high-severity AI flag requires review, or implementation costs, taxes, liquidity, or turnover make the portfolio infeasible. I would only consider a non-funded pilot after adding a dated TSLA price series and correlations, implementation-cost assumptions, current source evidence, and a fresh cold run.

**[4:55 — Face on camera; close]**

> My committee ask is to keep TSLA on the watch list and defer live system use today. The system is suitable for a non-funded pilot only after the stated evidence gaps are closed. Thank you.
