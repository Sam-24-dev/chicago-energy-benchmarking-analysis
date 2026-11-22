"""Targeted checks for the reviewed C3 notebook; no external dataset required."""

import ast
import json
import unittest
from pathlib import Path

import pandas as pd

NOTEBOOK = (
    Path(__file__).resolve().parents[1] / "notebooks/03_analisis_visualizacion.ipynb"
)


def cells():
    return json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]


class TestC3RevisionMatias(unittest.TestCase):
    def test_community_group_keeps_original_and_missing(self):
        source = "".join(cells()[2]["source"])
        module = ast.parse(source)
        assignment = next(
            node
            for node in module.body
            if isinstance(node, ast.Assign)
            and any(
                isinstance(t, ast.Subscript)
                and isinstance(t.slice, ast.Constant)
                and t.slice.value == "Community Area (normalizada)"
                for t in node.targets
            )
        )
        original = pd.Series(["Loop", " LOOP ", "loop", None], dtype="string")
        frame = pd.DataFrame({"Community Area": original.copy()})
        exec(
            compile(ast.Module(body=[assignment], type_ignores=[]), "cell", "exec"),
            {"x": frame},
        )
        pd.testing.assert_series_equal(
            frame["Community Area"], original, check_names=False
        )
        self.assertEqual(
            frame["Community Area (normalizada)"].iloc[:3].tolist(), ["LOOP"] * 3
        )
        self.assertTrue(pd.isna(frame["Community Area (normalizada)"].iloc[3]))
        self.assertIn("Community Area (normalizada)", "".join(cells()[14]["source"]))
        self.assertIn("Community Area (normalizada)", "".join(cells()[22]["source"]))

    def test_p10_trajectories_keep_gaps_separate(self):
        source = "".join(cells()[28]["source"]).split("# ---- 2)", 1)[0]
        pv = pd.DataFrame(
            [
                [1, 1, 2, 2, 3, 4],
                [4, 4, 3, 3, 2, 1],
                [2, 2, 2, 2, 2, 2],
                [2, 3, 2, 3, 2, 3],
                [1, None, 2, 2, 3, 4],
            ],
            columns=range(2018, 2024),
        )
        valid = pv.apply(lambda s: s.between(1, 4).fillna(False)).all(axis=1)
        sost = (
            valid
            & pv.diff(axis=1).iloc[:, 1:].ge(0).all(axis=1)
            & pv[2023].gt(pv[2018])
        )
        context = {"pd": pd, "pv": pv, "valid": valid, "sost": sost}
        exec(compile(source, "cell", "exec"), context)
        self.assertEqual(
            context["clase"].tolist(),
            [
                "mejora sostenida",
                "deterioro sostenido",
                "estable",
                "mixta",
                "sin seis años válidos",
            ],
        )


if __name__ == "__main__":
    unittest.main()
