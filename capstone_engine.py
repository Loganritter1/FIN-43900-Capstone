"""Integrated corporate-to-portfolio decision engine for the FIN 43900 capstone.

The frozen Tesla valuation snapshot is derived from Project 1.  The portfolio
construction convention, mandate constraints, and grid-search approach are
adapted from Project 2.  This module keeps the handoff explicit and testable.
"""

import csv
from dataclasses import dataclass
from itertools import product
from math import sqrt
from pathlib import Path
from typing import Dict, Optional


VALUATION_DATE = "2026-09-30"
PORTFOLIO_AS_OF = "2026-10-22 download; monthly price history through 2026-10"
MARKET_PRICE = 354.81
FROZEN_DCF_PER_SHARE = 21.21
FROZEN_DOWNSIDE_PER_SHARE = 18.38
MINIMUM_UPSIDE = 0.20
TSLA_SATELLITE_CAP = 0.05
OBJECTIVE_RETURN = 0.065
MINIMUM_RESERVE = 0.03
MAX_VOLATILITY = 0.10
GRID_STEP = 0.05


PORTFOLIO_INPUT_FILE = Path(__file__).parent / "data" / "meridian_prices.csv"


def estimate_from_prices(csv_path: Path) -> tuple[Dict[str, dict], Dict[str, Dict[str, float]]]:
    """Reproduce Project 2's annualized simple-return estimates from frozen prices."""
    with csv_path.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) < 3:
        raise ValueError("The frozen price file needs at least three monthly observations.")
    tickers = list(rows[0])[1:]
    prices = {ticker: [] for ticker in tickers}
    for row_number, row in enumerate(rows, start=2):
        for ticker in tickers:
            try:
                price = float(row[ticker])
            except (KeyError, TypeError, ValueError) as error:
                raise ValueError(f"Invalid price for {ticker} on CSV row {row_number}.") from error
            if price <= 0:
                raise ValueError(f"Price for {ticker} on CSV row {row_number} must be positive.")
            prices[ticker].append(price)
    returns = {ticker: [later / earlier - 1 for earlier, later in zip(values, values[1:])] for ticker, values in prices.items()}
    observations = len(next(iter(returns.values())))
    means = {ticker: sum(values) / observations for ticker, values in returns.items()}
    monthly_volatility = {
        ticker: sqrt(sum((value - means[ticker]) ** 2 for value in values) / (observations - 1))
        for ticker, values in returns.items()
    }
    if any(value == 0 for value in monthly_volatility.values()):
        raise ValueError("Each price series needs variation to estimate correlations.")
    assets = {
        ticker: {"return": means[ticker] * 12, "volatility": monthly_volatility[ticker] * sqrt(12), "reserve_eligible": ticker in {"SGOV", "VGIT"}}
        for ticker in tickers
    }
    correlations = {ticker: {} for ticker in tickers}
    for left in tickers:
        for right in tickers:
            if left == right:
                correlations[left][right] = 1.0
            else:
                correlations[left][right] = sum(
                    (a - means[left]) * (b - means[right]) for a, b in zip(returns[left], returns[right])
                ) / ((observations - 1) * monthly_volatility[left] * monthly_volatility[right])
    return assets, correlations


def frozen_portfolio_inputs() -> tuple[Dict[str, dict], Dict[str, Dict[str, float]]]:
    """Load Project 2's frozen ETF inputs and append a disclosed scenario-only TSLA sleeve."""
    assets, correlations = estimate_from_prices(PORTFOLIO_INPUT_FILE)
    # TSLA is blocked by the frozen corporate result. These scenario-only values
    # are intentionally segregated until a dated, documented price series is added.
    assets["TSLA"] = {"return": 0.120, "volatility": 0.550, "reserve_eligible": False}
    tsla_correlations = {"SGOV": 0.00, "VGIT": -0.05, "VCIT": 0.20, "ACWI": 0.60, "TSLA": 1.00}
    correlations["TSLA"] = tsla_correlations
    for ticker in ("SGOV", "VGIT", "VCIT", "ACWI"):
        correlations[ticker]["TSLA"] = tsla_correlations[ticker]
    return assets, correlations


ASSETS, CORRELATIONS = frozen_portfolio_inputs()


@dataclass(frozen=True)
class CorporateAssessment:
    intrinsic_value: float
    downside_value: float
    market_price: float
    upside: float
    eligible: bool
    reason: str


@dataclass(frozen=True)
class PortfolioAssessment:
    weights: Optional[Dict[str, float]]
    expected_return: Optional[float]
    volatility: Optional[float]
    reserve_weight: Optional[float]
    feasible: bool
    reason: str


@dataclass(frozen=True)
class SystemAssessment:
    corporate: CorporateAssessment
    portfolio: PortfolioAssessment
    action_recommendation: str
    system_recommendation: str
    tsla_cap: float
    ai_review_hold: bool


def validate_correlations(correlations: Dict[str, Dict[str, float]], assets: Dict[str, dict]) -> None:
    """Reject incomplete, out-of-range, or asymmetric correlation inputs."""
    for left in assets:
        if left not in correlations:
            raise ValueError(f"Correlation table is missing row: {left}")
        for right in assets:
            if right not in correlations[left]:
                raise ValueError(f"Correlation table is missing {left}/{right}")
            value = correlations[left][right]
            if not -1 <= value <= 1:
                raise ValueError(f"Correlation for {left}/{right} must be between -1 and 1.")
            if abs(value - correlations.get(right, {}).get(left, float("nan"))) > 1e-12:
                raise ValueError(f"Correlation table is not symmetric at {left}/{right}.")


def assess_corporate(
    intrinsic_value: float = FROZEN_DCF_PER_SHARE,
    downside_value: float = FROZEN_DOWNSIDE_PER_SHARE,
    market_price: float = MARKET_PRICE,
    minimum_upside: float = MINIMUM_UPSIDE,
) -> CorporateAssessment:
    """Convert the Project 1 valuation output into a portfolio eligibility guard."""
    if intrinsic_value <= 0 or downside_value <= 0 or market_price <= 0:
        raise ValueError("Per-share values and market price must be positive.")
    if not 0 <= minimum_upside <= 1:
        raise ValueError("Minimum upside must be between 0% and 100%.")
    upside = intrinsic_value / market_price - 1
    if upside < minimum_upside:
        reason = f"DCF upside of {upside:.1%} is below the required {minimum_upside:.1%}."
        eligible = False
    elif downside_value < market_price * 0.75:
        reason = "Downside valuation is below the 75% market-price guard."
        eligible = False
    else:
        reason = "Valuation and downside guards pass."
        eligible = True
    return CorporateAssessment(intrinsic_value, downside_value, market_price, upside, eligible, reason)


def covariance_matrix(assets: Dict[str, dict], correlations: Dict[str, Dict[str, float]]) -> Dict[str, Dict[str, float]]:
    validate_correlations(correlations, assets)
    return {
        left: {
            right: correlations[left][right] * assets[left]["volatility"] * assets[right]["volatility"]
            for right in assets
        }
        for left in assets
    }


def portfolio_metrics(weights: Dict[str, float], assets: Dict[str, dict], correlations: Dict[str, Dict[str, float]]) -> tuple[float, float, float]:
    covariance = covariance_matrix(assets, correlations)
    expected = sum(weights[name] * assets[name]["return"] for name in assets)
    variance = sum(weights[left] * covariance[left][right] * weights[right] for left in assets for right in assets)
    reserve = sum(weights[name] for name in assets if assets[name]["reserve_eligible"])
    return expected, sqrt(max(variance, 0)), reserve


def _weight_candidates(names: list[str], step: float):
    increments = round(1 / step)
    if abs(increments * step - 1) > 1e-9:
        raise ValueError("Grid step must divide 100% evenly.")
    for counts in product(range(increments + 1), repeat=len(names) - 1):
        final = increments - sum(counts)
        if final >= 0:
            yield {name: count * step for name, count in zip(names, (*counts, final))}


def select_portfolio(
    tsla_cap: float,
    assets: Dict[str, dict] = ASSETS,
    correlations: Dict[str, Dict[str, float]] = CORRELATIONS,
    objective_return: float = OBJECTIVE_RETURN,
    minimum_reserve: float = MINIMUM_RESERVE,
    maximum_volatility: float = MAX_VOLATILITY,
    step: float = GRID_STEP,
) -> PortfolioAssessment:
    """Find the lowest-volatility feasible long-only portfolio on a transparent grid."""
    if not 0 <= tsla_cap <= 1:
        raise ValueError("TSLA cap must be between 0% and 100%.")
    if not 0 <= minimum_reserve <= 1 or not 0 < maximum_volatility:
        raise ValueError("Portfolio constraints are outside valid bounds.")
    covariance_matrix(assets, correlations)
    best = None
    for weights in _weight_candidates(list(assets), step):
        if weights["TSLA"] > tsla_cap + 1e-9:
            continue
        expected, volatility, reserve = portfolio_metrics(weights, assets, correlations)
        if expected < objective_return or reserve < minimum_reserve or volatility > maximum_volatility:
            continue
        candidate = (volatility, weights, expected, reserve)
        if best is None or candidate[0] < best[0]:
            best = candidate
    if best is None:
        return PortfolioAssessment(None, None, None, None, False, "No feasible long-only portfolio meets all active constraints.")
    volatility, weights, expected, reserve = best
    return PortfolioAssessment(weights, expected, volatility, reserve, True, "Lowest-volatility feasible grid allocation.")


def evaluate_system(
    intrinsic_value: float = FROZEN_DCF_PER_SHARE,
    downside_value: float = FROZEN_DOWNSIDE_PER_SHARE,
    market_price: float = MARKET_PRICE,
    ai_review_hold: bool = False,
    **portfolio_kwargs,
) -> SystemAssessment:
    """Run the full corporate-to-portfolio handoff and issue both recommendations."""
    corporate = assess_corporate(
        intrinsic_value=intrinsic_value,
        downside_value=downside_value,
        market_price=market_price,
    )
    tsla_cap = TSLA_SATELLITE_CAP if corporate.eligible and not ai_review_hold else 0.0
    portfolio = select_portfolio(tsla_cap=tsla_cap, **portfolio_kwargs)
    if not corporate.eligible:
        action = "Do not authorize a TSLA allocation; retain TSLA on the watch list."
        system = "Defer system approval pending a corporate case that passes the documented guards."
    elif ai_review_hold:
        action = "Do not authorize a TSLA allocation until the validated AI risk flag is resolved."
        system = "Revise the system record after analyst disposition of the AI risk flag."
    elif not portfolio.feasible:
        action = "Do not authorize a TSLA allocation; the integrated constraints are infeasible."
        system = "Revise the system because the corporate and portfolio components cannot produce an eligible action."
    else:
        action = f"Authorize at most a {tsla_cap:.0%} TSLA satellite sleeve, subject to all displayed constraints."
        system = "Approve a non-funded pilot; validate live implementation costs before any adoption."
    return SystemAssessment(corporate, portfolio, action, system, tsla_cap, ai_review_hold)
