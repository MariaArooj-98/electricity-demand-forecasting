from unittest import TestCase
from src.starter import rolling_mae, seasonal_naive


class StarterTest(TestCase):
    def test_cycle_repeats(self):
        self.assertEqual(seasonal_naive([1, 2, 3, 4], 2, 5), [3, 4, 3, 4, 3])

    def test_rolling_backtest(self):
        self.assertEqual(rolling_mae([2, 4, 2, 4, 2, 4], 2, 2), 0)
        self.assertEqual(rolling_mae([1, 2, 3], 1, 1), 1)
