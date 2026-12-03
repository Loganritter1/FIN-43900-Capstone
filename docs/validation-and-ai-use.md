# Validation and AI Use

> **AI use:** OpenAI Codex (GPT-5) assisted with planning, implementation, test design, and documentation. Purdue GenAI Studio is the in-system generative-AI route for structured risk extraction. The student reviews all outputs, selects inputs and rules, and remains responsible for the analysis and decision. This analysis is for education only and is not investment advice.

## Scope and reproducibility boundary

The system passes the September 30, 2026 Tesla DCF/downside result into a constrained Meridian reserve-portfolio engine. The portfolio ETF data are frozen in `data/meridian_prices.csv`, reproduced from Project 2's Yahoo Finance adjusted-close download on October 22, 2026. Detailed source, transformation, and limitation evidence is in `data-card.md`.

Run a clean check from the repository root:

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python run_validation.py
python -m streamlit run app.py
```

`run_validation.py` regenerates `output/visible-output.md`, including the current action and system-use recommendations.

## Completed technical and financial checks

| Check | Result | Decision relevance |
| --- | --- | --- |
| Corporate-to-portfolio handoff | Frozen Project 1 corporate result fails, sending a 0% TSLA cap to the investment engine | A feasible core portfolio cannot override the failed corporate guard |
| Frozen portfolio reproduction | 60% SGOV / 40% ACWI; 6.61% historical estimated return; 5.99% annual volatility; 60% reserve-eligible | Reproduces the existing Project 2 base output from the copied frozen price series |
| Infeasibility stop | 95% reserve minimum plus a corporate-pass scenario returns no allocation | System reports revise/defer rather than forcing an ineligible trade |
| Correlation safety | Asymmetric correlation input raises `ValueError` | Prevents silent use of invalid covariance inputs |
| AI output safety | Malformed JSON, unsupported labels, missing/mismatched citation, and unconfirmed high risk cannot alter the action | The model is an accountable indicator, not a decision maker |
| Purdue API behavior | Unit test mocks the documented non-streaming chat response; missing `GENAI_API_KEY` fails safely | No key is committed; manual fallback remains available |
| Cold-run evidence | 2026-12-02: installed `requirements.txt` into a fresh isolated package folder; imported Streamlit 1.68.0 and Requests 2.34.2; all 12 tests passed; `run_validation.py` regenerated visible output; and `python -m streamlit run app.py` served successfully. First setup limitation: this machine's Python 3.13 could not create a `venv` because `ensurepip` is missing, so an isolated package-folder fallback was used. A testing-only forced-port launch conflicted with Streamlit development mode; the README-equivalent launch without a forced port served successfully. | A clean user can reproduce the named output from declared dependencies; the two local environment limitations are disclosed rather than hidden. |

## AI component, prompt, and challenge protocol

The named in-system AI component is `ai_risk.py:call_purdue_genai`. It calls Purdue GenAI Studio's documented chat-completions endpoint using an environment-only key and sends the prompt built by `ai_risk.py:exact_prompt`. It performs semantic extraction from a cited excerpt—work the deterministic engines cannot perform—but is bounded to six risk labels and three severities.

`validate_model_output` must accept the response before it appears as an extraction. `requires_review_hold` requires explicit analyst confirmation before a high-severity item can impose a 0% TSLA cap. The raw output, source excerpt, citation, prompt, validation result, and analyst disposition must be retained in the final challenge record below.

### Completed AI-output challenge

| Field | Record |
| --- | --- |
| Source excerpt and citation | **Excerpt:** “We currently expect our capital expenditures to exceed $20 billion in 2026 driven by our AI initiatives.” **Citation:** Tesla, Inc., Form 10-K for year ended December 31, 2025, MD&A—Cash Flow and Capital Expenditure Trends, SEC EDGAR. |
| Model and interaction date | Purdue GenAI Studio API; `gpt-oss:120b`; 2026-12-02. |
| Exact prompt | “Read only the cited excerpt. Return JSON with label, severity, evidence, and source_citation. label must be one of demand, margin, capital_expenditure, liquidity, regulatory, competition; severity must be low, medium, or high. Do not forecast, recommend a trade, or use facts absent from the excerpt.” The prompt then included the citation and excerpt exactly as above. |
| Initial raw output challenged | `{"label":"capital_expenditure","severity":"high","evidence":"We currently expect our capital expenditures to exceed $20 billion in 2026, driven by our AI initiatives.","source_citation":"Tesla, Inc., Form 10-K for year ended December 31, 2025, MD&A—Cash Flow and Capital Expenditure Trends, SEC EDGAR"}` |
| Student challenge/correction | The initial **high** severity overstated what the excerpt establishes. The passage supports planned elevated capital expenditures, but it does not establish a funding shortfall or financial distress. The student judged **medium** severity more appropriate. |
| Final validated output | `{"label":"capital_expenditure","severity":"medium","evidence":"We currently expect our capital expenditures to exceed $20 billion in 2026 driven by our AI initiatives.","source_citation":"Tesla, Inc., Form 10-K for year ended December 31, 2025, MD&A—Cash Flow and Capital Expenditure Trends, SEC EDGAR"}` |
| Validation and decision effect | The app validated the final output as `capital_expenditure / medium`; review hold was `False`. No AI output changed a DCF assumption, allocation, or recommendation. This supports the intended guardrail: the AI produces a reviewable indicator, not a decision. |

## Locked Changed-Input Record — must be completed honestly

The following cannot be generated after the fact. Before the selected input is run, the student must write the prediction without AI assistance, commit it to GitHub, and retain the commit link. The selected end-to-end input is Tesla market reference price: it changes the corporate eligibility result, TSLA cap, and action recommendation.

| Required field | Pre-run human-authored record |
| --- | --- |
| Input and units | Tesla market reference price, USD/share. |
| Old and new values | $354.81/share to $15.00/share. |
| AI-off prediction | 1. I think that lowering the share price will not pass the guard gate and the cap will be zero. 2. Assuming it does not meet constraints, the action recommendation will be to not authorize a TSLA allocation. 3. The system seems to be accurate and we should approve. |
| Prediction date/time | 12/2/2026 7:09PM |
| Immutable pre-run commit and GitHub link | [`546808c` — Lock completed changed-input prediction](https://github.com/Loganritter1/FIN-43900-Capstone/commit/546808ca3b30ab2a47a0c5b78dc80a00657ee6e1), committed before the changed-input run. |

### Post-run record — complete only after the pre-run commit

| Required field | Result |
| --- | --- |
| Run date/time | 2026-12-02 19:38 EST (confirmed app display). |
| Before result | At $354.81/share: DCF upside -94.0%; corporate guard failed; TSLA cap 0%; allocation SGOV 60% / ACWI 40% / TSLA 0%; action was no TSLA allocation; system use was defer approval. |
| After result | At $15.00/share: DCF upside 41.4%; corporate and downside guards passed; TSLA cap 5%; allocation still showed SGOV 60% / ACWI 40% / TSLA 0%; action was authorize at most a 5% TSLA satellite sleeve; system use was approve a non-funded pilot, subject to validating live implementation costs. |
| Expected versus actual direction | The expected corporate-fail and zero-cap directions diverged: lowering the market reference price increased DCF upside because intrinsic value was held fixed while the denominator fell. The expected no-allocation action also diverged, although the displayed portfolio itself remained 0% TSLA. The prediction that system use should approve broadly matched only at the constrained pilot level, not as live implementation approval. |
| Decision effect | The action changed from no TSLA allocation to conditional authorization of a 5% cap. System use changed from defer to approve a non-funded pilot. The 5% corporate cap with a displayed 0% TSLA portfolio is a cross-component contradiction for committee review: eligibility does not itself create an implemented TSLA allocation. |
| Failure diagnosis if prediction diverged | This was not a code error. The prediction misunderstood the valuation direction: holding intrinsic value constant while lowering the market reference price increases `(intrinsic value / market price) - 1`. The portfolio engine's lowest-volatility feasible allocation also chose 0% TSLA despite the now-permitted 5% cap; this requires an explicit committee decision on whether a permitted sleeve should be funded or remain at zero. |

## Limitations and process stop

The ETF return and volatility inputs are historical estimates, not forecasts. The current base result blocks TSLA, while the optional scenario sleeve still requires a dated documented TSLA price history and correlation series. The tool does not model live costs, taxes, market impact, capacity, turnover, or full liquidity policy.

Do not approve the system for live decision use if source inputs are stale, the corporate or portfolio guard fails, the AI validation/challenge evidence is incomplete, no feasible portfolio exists, or an implementation constraint changes the action. These limits support the current defer recommendation.
