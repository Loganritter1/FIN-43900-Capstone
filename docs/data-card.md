# Data Card — Integrated Capstone Inputs

> **AI use:** OpenAI Codex (GPT-5) assisted with organizing this data card. The student selected the sources and remains responsible for the analysis and decision. This analysis is for education only and is not investment advice.

| Input | Source and as-of boundary | Transformation and use | Limitation |
| --- | --- | --- | --- |
| Tesla DCF per-share value | Project 1 `tesla_fcff.py`; valuation date 2026-09-30 | FCFF DCF enterprise-to-equity bridge produces $21.21 per share, passed to the corporate eligibility guard | DCF terminal value is 99.0% of enterprise value; it is a scenario-driven estimate, not a market forecast |
| Tesla downside value | Project 1 operating-cash reserve sensitivity; 2026-09-30 | $18.38 per share downside guard is tested against the reference market price | This is a sensitivity, not an independent full downside valuation |
| Tesla reference price | Project 1 frozen market-price input; 2026-09-30 | $354.81 per share is the denominator for valuation upside | Historical reference price; not a live quote |
| Meridian ETF prices | `data/meridian_prices.csv`, reproduced from Project 2; Yahoo Finance adjusted closes downloaded 2026-10-22, monthly history through 2026-10 | Monthly simple returns; mean × 12 for annual return and sample standard deviation × √12 for annual volatility; covariance uses sample correlations | Historical estimates are not forecasts; the final October bucket may be partial |
| Meridian assets | SGOV, VGIT, VCIT, ACWI | Project 2 reserve portfolio universe and long-only grid allocation | Excludes taxes, live costs, turnover, capacity, and individual securities other than the proposed TSLA sleeve |
| TSLA scenario sleeve | Interim scenario inputs in `capstone_engine.py` | Used only when an analyst supplies a passing corporate scenario; never needed by the frozen base result because TSLA is capped at 0% | Must be replaced by a dated, documented TSLA price series before any system approval beyond a non-funded pilot |

The frozen price CSV is checked for blank, non-numeric, non-positive, and insufficient observations. The application rejects invalid price data and asymmetric or out-of-range correlations rather than imputing or silently continuing.

The primary-source locators and the Project 1-to-Capstone lineage are consolidated in [source-ledger.md](source-ledger.md).
