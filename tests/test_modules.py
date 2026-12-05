import unittest
from src.scout import estimate_probability
from src.trader import compare_market
from src.risk import evaluate

class ModuleTests(unittest.TestCase):
    def test_scout_probabilities_sum_to_one(self):
        result = estimate_probability(68000, 0.2)
        self.assertAlmostEqual(result.up_probability + result.down_probability, 1.0)

    def test_trader_passes_without_edge(self):
        result = compare_market(0.50, 0.49, fee_allowance=0.02)
        self.assertEqual(result.decision, "PASS")

    def test_risk_rejects_small_edge(self):
        result = evaluate(0.01)
        self.assertFalse(result.allowed)
        self.assertEqual(result.paper_units, 0.0)

if __name__ == "__main__":
    unittest.main()
