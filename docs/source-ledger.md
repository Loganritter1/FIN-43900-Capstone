# Source Ledger — Material Capstone Inputs

This ledger carries forward the material evidence used by the frozen Project 1 Tesla valuation and the reused Project 2 portfolio engine. It is a source map, not a claim that the historical inputs are current market data.

| Input | Value / unit | As-of boundary | Primary source / locator | Transformation into this system | Key limitation |
| --- | ---: | --- | --- | --- | --- |
| Tesla FY2025 revenue | $94,827 million | Year ended 2025-12-31 | [Tesla 2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1318605/000162828026003952/tsla-20251231.htm), MD&A revenue table and Statements of Operations | Project 1 reported base-year input for the FCFF forecast | Historical reported fact; not a September 2026 market input. |
| Cash and short-term investments | $16,513 million + $27,546 million | 2025-12-31 | [Tesla 2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1318605/000162828026003952/tsla-20251231.htm), Consolidated Balance Sheets | Added as liquidity in the Project 1 enterprise-to-equity bridge | Treating all reported liquidity as non-operating is a disclosed valuation policy. |
| Debt and finance leases | $8,376 million | 2025-12-31 | [Tesla 2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1318605/000162828026003952/tsla-20251231.htm), Consolidated Balance Sheets | Deducted in the Project 1 enterprise-to-equity bridge and used in WACC weighting | Lease treatment must stay consistent with FCFF convention. |
| Capital-expenditure guidance | More than $20,000 million in 2026 | 2026 guidance in FY2025 filing | [Tesla 2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1318605/000162828026003952/tsla-20251231.htm), MD&A cash-flow/capital-expenditure discussion | Project 1 uses $20,000 million as its FY2026 capex floor; same excerpt supports the bounded AI review | Guidance is not actual capex and may change. |
| Diluted-share convention | 3,528 million shares | FY2025 / model convention | [Tesla 2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1318605/000162828026003952/tsla-20251231.htm), diluted EPS disclosure | Used consistently for DCF per-share conversion and market-cap weighting | Weighted-average diluted shares are not spot shares outstanding. |
| TSLA reference close | $354.81/share | 2026-09-30 close | [Yahoo Finance historical data](https://finance.yahoo.com/quote/TSLA/history/) | Frozen comparison price for DCF upside; not a live quote | Provider, adjustment, and close conventions can differ; date is fixed in this capstone. |
| Risk-free rate | 5.29% | 2026-09-30 | [Federal Reserve H.15](https://www.federalreserve.gov/releases/h15/) 10-year Treasury constant-maturity series | Project 1 CAPM input | Term selection is a valuation convention. |
| Beta and equity-risk premium | 1.85; 5.0% | Captured September 2026; long-run assumption | Yahoo Finance TSLA statistics page; student judgment for ERP | Combined with risk-free rate to produce 14.54% cost of equity | Beta is provider-defined and unstable; ERP is not directly observable. |
| WACC | 14.46% | 2026-09-30 | Recalculated from the above frozen Project 1 inputs | Discount rate for five-year FCFF DCF | Sensitive to beta, ERP, debt cost, share convention, and bridge policy. |
| DCF value / downside value | $21.21/share / $18.38/share | 2026-09-30 valuation | Reused Project 1 `tesla_fcff.py` results; formula implementation is summarized in `capstone_engine.py` | Passed to the corporate eligibility guard; compared to $354.81/share | Scenario-driven outputs, not forecasts or live price targets. |
| Meridian ETF prices | SGOV, VGIT, VCIT, ACWI adjusted closes | Downloaded 2026-10-22; monthly history through 2026-10 | `data/meridian_prices.csv`, reproduced from Project 2 Yahoo Finance download | Monthly returns; annual mean = monthly mean × 12, annual volatility = sample standard deviation × √12 | Historical estimates, not forecasts; final October bucket may be partial. |

## Reproducibility and exclusions

- The code intentionally freezes the Project 1 corporate valuation rather than silently mixing it with current market data.
- `data/meridian_prices.csv` is retained in this repository for reproducible portfolio calculations.
- The TSLA scenario return, volatility, and correlation values in `capstone_engine.py` are explicitly interim scenario inputs, not sourced historical TSLA series. This is why the final recommendation defers live use and permits no funded TSLA position.
- No credentials, private client data, or paid/redistributed data are included.
