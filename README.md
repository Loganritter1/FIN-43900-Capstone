# Tesla-Informed Meridian Decision System

> **AI use:** This capstone will use OpenAI Codex (GPT-5) for planning and implementation support and a bounded generative-AI risk-extraction component inside the app. The student reviews all evidence, selects the inputs and decision rules, and remains responsible for the analysis and decision. This analysis is for education only and is not investment advice.

## Decision

This system supports the Meridian Foundation Reserve Committee in deciding whether Tesla, Inc. (`TSLA`) may be included as a small satellite allocation in a reserve portfolio, and whether the committee should approve, revise, defer, or reject the system for decision use.

The system connects a dated Tesla corporate-finance valuation and downside assessment to the Meridian allocation engine. A failed corporate guard sets TSLA's permitted portfolio weight to zero; a passing corporate result permits a capped allocation only if the portfolio also satisfies its return, volatility, reserve, and concentration rules.

The initial specification is in [`docs/decision-specification.md`](docs/decision-specification.md). Input lineage and primary-source locators are in [`docs/source-ledger.md`](docs/source-ledger.md), while transformations and limits are in [`docs/data-card.md`](docs/data-card.md).

## Current status

Run the app from this folder:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Run the current calculation checks:

```powershell
python -m unittest discover -s tests -v
python run_validation.py
```

The generated [visible output](output/visible-output.md) states the current action and system-use recommendations without requiring a reviewer to run the app.

The frozen base-case committee decision is **do not authorize TSLA; defer live decision use of the system**. The visible output separately labels validation scenarios, including the completed locked changed-input test; a scenario result does not replace the frozen-base decision.
