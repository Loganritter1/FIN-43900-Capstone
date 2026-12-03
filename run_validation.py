"""Generate readable, reproducible capstone output without starting Streamlit."""

from pathlib import Path

from ai_risk import validate_model_output
from capstone_engine import (
    FROZEN_DCF_PER_SHARE,
    FROZEN_DOWNSIDE_PER_SHARE,
    MARKET_PRICE,
    PORTFOLIO_AS_OF,
    VALUATION_DATE,
    evaluate_system,
)


OUTPUT = Path(__file__).parent / "output" / "visible-output.md"


def pct(value):
    return "N/A" if value is None else f"{value:.2%}"


def weights(result):
    if not result.portfolio.weights:
        return "No feasible allocation."
    return ", ".join(f"{name} {weight:.0%}" for name, weight in result.portfolio.weights.items())


def section(title, result):
    return f"""## {title}

- Corporate intrinsic value / downside value / market reference: ${result.corporate.intrinsic_value:,.2f} / ${result.corporate.downside_value:,.2f} / ${result.corporate.market_price:,.2f}
- Corporate valuation upside: {pct(result.corporate.upside)}
- Corporate guard: {'PASS' if result.corporate.eligible else 'FAIL'} — {result.corporate.reason}
- TSLA maximum weight handed to portfolio engine: {result.tsla_cap:.0%}
- Portfolio allocation: {weights(result)}
- Expected return / volatility / reserve-eligible weight: {pct(result.portfolio.expected_return)} / {pct(result.portfolio.volatility)} / {pct(result.portfolio.reserve_weight)}
- Portfolio guard: {'PASS' if result.portfolio.feasible else 'FAIL'} — {result.portfolio.reason}
- Action recommendation: {result.action_recommendation}
- System-use recommendation: {result.system_recommendation}
"""


def main():
    base = evaluate_system()
    # Locked Changed-Input Record: market reference price only; not a forecast.
    locked_market_price_stress = evaluate_system(market_price=15.00)
    # Demonstrates the corporate-to-investment handoff, not a forecast.
    passing_corporate = evaluate_system(intrinsic_value=500, downside_value=300)
    contradiction = evaluate_system(intrinsic_value=500, downside_value=300, minimum_reserve=0.95)
    try:
        validate_model_output("not valid JSON", "Tesla source")
        ai_guard = "FAIL: malformed AI output was accepted."
    except ValueError as error:
        ai_guard = f"PASS: malformed AI output rejected ({error})"

    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(
        f"""# Tesla-Informed Meridian — Visible Executed Output

> **AI use:** Codex supported development; the in-app AI risk workflow is guarded and reviewed. The student remains responsible for the analysis and decision. Education only; not investment advice.

**Corporate valuation date:** {VALUATION_DATE}  
**Portfolio price-data boundary:** {PORTFOLIO_AS_OF}

{section('Frozen base case', base)}
{section('Locked market-reference-price stress ($354.81 to $15.00)', locked_market_price_stress)}
{section('Corporate-pass scenario', passing_corporate)}
## Cross-component contradiction test

This scenario forces a corporate-pass case while raising the reserve minimum to 95%. It must not return an ineligible allocation.

{section('Corporate-pass but portfolio-infeasible scenario', contradiction)}
## AI guard test

- {ai_guard}

## Interpretation

The frozen corporate valuation does not support a TSLA allocation, so the system passes a 0% TSLA cap to the portfolio engine and recommends watch/defer. A corporate-pass scenario can pass a 5% cap, but a conflicting portfolio constraint stops the process rather than overriding the mandate. The TSLA scenario inputs require a dated documented price series before the system can be approved beyond a non-funded pilot.
""",
        encoding="utf-8",
    )
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
