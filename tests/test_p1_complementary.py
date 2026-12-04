"""Independent synthetic checks for the complementary P1 ratio chart."""

import unittest
from pathlib import Path
import sys
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.regenerate_p1_iqr import analyze, BAND, ELIGIBLE, EUI, USE, YEAR


class P1ComplementaryTests(unittest.TestCase):
    def test_group_support_and_nonpositive_limit(self):
        # Positive-limit group: one alert; zero-limit group: one alert excluded
        # from the ratio; 19-record group: not comparable.
        values = [1] * 19 + [100] + [0] * 19 + [10] + [1] * 18 + [100]
        n = len(values)
        df = pd.DataFrame(
            {
                "ID": [str(i) for i in range(n)],
                "Row_ID": [str(i) for i in range(n)],
                YEAR: [2020] * n,
                USE: ["a"] * 20 + ["b"] * 20 + ["c"] * 19,
                BAND: ["x"] * n,
                ELIGIBLE: [True] * n,
                EUI: values,
            }
        )
        top, counts = analyze(df)
        self.assertEqual(
            counts,
            {"candidates": 59, "comparable": 40, "alerts": 2, "nonpositive_limits": 1},
        )
        self.assertEqual(top["ID"].tolist(), ["19"])
        self.assertEqual(float(top["factor"].iloc[0]), 100.0)

    def test_excess_tie_is_deterministic(self):
        vals = [1] * 18 + [10, 10]
        df = pd.DataFrame(
            {
                "ID": [str(i).zfill(2) for i in range(20)],
                "Row_ID": [str(i) for i in range(20)],
                YEAR: [2020] * 20,
                USE: ["a"] * 20,
                BAND: ["x"] * 20,
                ELIGIBLE: [True] * 20,
                EUI: vals,
            }
        )
        top, _ = analyze(df.iloc[::-1])
        self.assertEqual(top["ID"].tolist(), ["18", "19"])


if __name__ == "__main__":
    unittest.main()
