import unittest
from margin_br import compute_margin


class TestMarginBr(unittest.TestCase):
    def test_mercadolivre_margin(self):
        out = compute_margin(149.9, 55.0, channel="mercadolivre_premium", tax_pct=6.0)
        self.assertGreater(out["net_profit_brl"], 50.0)
        self.assertLess(out["breakeven_price_brl"], 100.0)

    def test_kiwify_digital_margin(self):
        out = compute_margin(97.0, 0.0, channel="kiwify", tax_pct=6.0)
        self.assertGreater(out["net_margin_pct"], 80.0)


if __name__ == "__main__":
    unittest.main()
