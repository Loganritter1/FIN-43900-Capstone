# Capstone Video Recording Plan

Every video opens with this two-sentence statement:

> **AI use:** I used OpenAI Codex (GPT-5) for development support, and this system contains a guarded generative-AI risk-extraction component. I reviewed the evidence and made the analysis and decision myself; this is for education only and is not investment advice.

Record face on camera and leave YouTube captions enabled. Correct material terms such as TSLA, SGOV, ACWI, DCF, FCFF, Purdue GenAI Studio, and the dollar values after upload.

## Video 1 — How I built it with AI (maximum 6:00)

1. State the disclosure above and the decision question: whether TSLA can enter the Meridian reserve portfolio and whether the system is ready for committee use.
2. Explain reuse: Project 1 supplied the dated Tesla DCF/downside guard; Project 2 supplied the constrained reserve allocation engine.
3. Show the bounded AI component in `ai_risk.py`: cited excerpt in, JSON risk label out, validation guard, analyst confirmation required for a high-severity hold.
4. Describe the challenge: the initial capital-expenditure output was high severity; after review, the student judged medium severity because the cited excerpt did not establish funding distress.
5. Explain what AI did not do: it did not select inputs, determine the recommendation, or place a trade.

## Video 2 — Technical overview (maximum 10:00)

1. State the disclosure above.
2. Start `streamlit run app.py` and show the app’s three corporate inputs.
3. Trace the handoff: corporate guard pass/fail → 0% or 5% TSLA cap → portfolio engine → action and system-use recommendation.
4. Show the frozen base result: $21.21 intrinsic value versus $354.81 market reference, -94.0% upside, 0% cap, no TSLA allocation, defer.
5. Show the guarded AI review and explain that medium severity does not impose a hold.
6. Show `run_validation.py`, visible output, and the 12 passing automated checks.
7. Describe the locked market-price test and the infeasible-reserve cross-component test.

## Video 3 — Committee presentation (maximum 8:00)

1. Begin with the app visibly running live, then state the disclosure above.
2. Committee ask: authorize TSLA or keep it on watch; approve, revise, defer, or reject the system.
3. Base evidence: dated valuation, -94.0% upside, failed corporate guard, 0% cap, 60% SGOV / 40% ACWI core portfolio.
4. Final recommendation: do not authorize TSLA in the frozen base case; defer live decision use.
5. Explain the locked $15 market-price test: guard passed, 5% cap, but the lowest-volatility allocation remained 0% TSLA. Eligibility is a limit, not an order.
6. Name reversal triggers: refreshed corporate guard pass, feasible portfolio, valid AI review, current sources, and approved implementation cost assumptions.
7. End with the committee ask: defer live use; consider only a non-funded pilot after documented TSLA data, implementation assumptions, and a cold run.
