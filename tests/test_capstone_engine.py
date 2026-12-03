import unittest

from capstone_engine import CORRELATIONS, FROZEN_DCF_PER_SHARE, evaluate_system, select_portfolio, validate_correlations


class CapstoneEngineTests(unittest.TestCase):
    def test_frozen_corporate_case_blocks_tsla(self):
        result = evaluate_system()
        self.assertFalse(result.corporate.eligible)
        self.assertEqual(result.tsla_cap, 0.0)
        self.assertEqual(result.portfolio.weights["TSLA"], 0.0)

    def test_passing_corporate_case_allows_only_capped_tsla(self):
        result = evaluate_system(intrinsic_value=500, downside_value=300)
        self.assertTrue(result.corporate.eligible)
        self.assertEqual(result.tsla_cap, 0.05)
        self.assertLessEqual(result.portfolio.weights["TSLA"], 0.05)

    def test_lower_market_reference_price_changes_corporate_handoff(self):
        result = evaluate_system(market_price=15)
        self.assertTrue(result.corporate.eligible)
        self.assertEqual(result.tsla_cap, 0.05)

    def test_confirmed_high_ai_flag_removes_tsla_eligibility(self):
        result = evaluate_system(intrinsic_value=500, downside_value=300, ai_review_hold=True)
        self.assertEqual(result.tsla_cap, 0.0)
        self.assertIn("AI risk flag", result.action_recommendation)

    def test_infeasible_constraint_stops_process(self):
        result = evaluate_system(intrinsic_value=500, downside_value=300, minimum_reserve=0.95)
        self.assertFalse(result.portfolio.feasible)
        self.assertIn("Revise", result.system_recommendation)

    def test_asymmetric_correlation_is_rejected(self):
        broken = {name: dict(row) for name, row in CORRELATIONS.items()}
        broken["TSLA"]["ACWI"] = 0.10
        with self.assertRaises(ValueError):
            validate_correlations(broken, {name: {} for name in CORRELATIONS})


if __name__ == "__main__":
    unittest.main()
