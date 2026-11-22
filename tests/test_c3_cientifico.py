"""Synthetic regression tests against code extracted from Notebook 03 cells."""

import json
import unittest
from pathlib import Path
import numpy as np
import pandas as pd

NB = Path(__file__).resolve().parents[1] / "notebooks/03_analisis_visualizacion.ipynb"


def source(n):
    return "".join(json.loads(NB.read_text(encoding="utf8"))["cells"][n]["source"])


def base(df):
    return {
        "x": df,
        "pd": pd,
        "np": np,
        "yr": "year",
        "use": "use",
        "area": "area",
        "eui": "eui",
        "norm": "norm",
        "ghg": "ghg",
        "inten": "inten",
        "candidato": lambda name: df["eligible"],
    }


class ScientificChecks(unittest.TestCase):
    def test_p1_iqr_and_minimum_group(self):
        x = pd.DataFrame(
            {
                "eligible": [True] * 39,
                "year": [2020] * 39,
                "use": ["large"] * 20 + ["small"] * 19,
                "P1_contexto_r5w__tramo_superficie": ["a"] * 39,
                "ID": range(39),
                "eui": [1] * 19 + [100] + [1] * 18 + [100],
            }
        )
        e = base(x)
        exec(source(4).split("rango =", 1)[0], e)
        self.assertEqual(
            e["p"].atipico_alto.tolist(), [False] * 19 + [True] + [False] * 19
        )

    def test_p3_spearman_with_ties_and_quadrants(self):
        x = pd.DataFrame(
            {
                "eligible": [True] * 4,
                "ENERGY STAR Score": [1, 1, 50, 100],
                "eui": [4, 4, 2, 1],
                "ghg": [4, 4, 2, 1],
                "inten": [1, 1, 2, 4],
            }
        )
        e = base(x)
        e["corr"] = lambda a, b: a.rank(method="average").corr(b.rank(method="average"))
        exec(source(8).split("fig,ax=", 1)[0], e)
        self.assertAlmostEqual(e["rho1"], -1)
        self.assertAlmostEqual(e["rho2"], -1)
        self.assertAlmostEqual(e["rho3"], 1)
        self.assertEqual(e["p"].cuadrante.nunique(), 2)

    def test_p5_paired_rank_and_zero_denominator(self):
        x = pd.DataFrame(
            {
                "eligible": [True] * 3,
                "year": [2020] * 3,
                "use": ["x"] * 3,
                "P5_contexto_r5w__tramo_superficie": ["a"] * 3,
                "eui": [0.0, 10.0, 20.0],
                "norm": [5.0, 20.0, 10.0],
            }
        )
        e = base(x)
        exec(source(12).split("fig,ax=", 1)[0], e)
        p = e["p"]
        self.assertEqual(p.delta.tolist(), [5.0, 10.0, -10.0])
        self.assertTrue(pd.isna(p.relativo.iloc[0]))
        self.assertEqual(p.relativo.iloc[1:].tolist(), [1.0, -0.5])
        np.testing.assert_allclose(p.cambio_rango, [0, 1 / 3, -1 / 3])

    def test_p8_boundaries_and_age(self):
        x = pd.DataFrame(
            {
                "eligible": [True] * 4,
                "year": [2023] * 4,
                "Year Built": [1950, 1980, 2000, 2001],
                "area": [50000, 100000, 200000, 200001],
                "eui": [10.0] * 4,
                "inten": [1.0] * 4,
            }
        )
        e = base(x)
        exec(source(20).split("usos8 =", 1)[0], e)
        p = e["b8"]
        self.assertEqual(
            p.cohorte.astype(str).tolist(),
            ["\u22641950", "1951\u20131980", "1981\u20132000", ">2000"],
        )
        self.assertEqual(
            p.tamano.astype(str).tolist(),
            ["\u226450k", "50\u2013100k", "100\u2013200k", ">200k"],
        )
        self.assertEqual(p.edad_aparente.tolist(), [73.0, 43.0, 23.0, 22.0])

    def test_p9_abc_crossing_and_zero_total(self):
        x = pd.DataFrame(
            {
                "eligible": [True] * 6,
                "year": [2020] * 4 + [2021] * 2,
                "ID": [1, 2, 3, 4, 5, 6],
                "ghg": [79.0, 2.0, 14.0, 5.0, 0.0, 0.0],
            }
        )
        e = base(x)
        exec(source(22).split("summary=", 1)[0], e)
        p = e["p"].sort_values(["year", "ID"])
        self.assertEqual(p.loc[p.year.eq(2020), "ABC"].tolist(), ["A", "C", "A", "B"])
        self.assertTrue(p.loc[p.year.eq(2021), "ABC"].isna().all())


if __name__ == "__main__":
    unittest.main()
