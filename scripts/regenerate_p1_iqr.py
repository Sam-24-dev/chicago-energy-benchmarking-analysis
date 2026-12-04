"""Regenerate the complementary P1 chart without modifying source data."""

import argparse
import hashlib
import json
import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

CSV_SHA256 = "29ae8388a20c6a3b6e1b3159801756392a87b53c377b4c253a1c1b0af0523fe4"
EUI = "Site EUI (kBtu/sq ft)"
YEAR = "Data Year"
USE = "Primary Property Type"
BAND = "P1_contexto_r5w__tramo_superficie"
ELIGIBLE = "P1_contexto_r5w__candidato_provisional"


def load_snapshot(directory: Path) -> pd.DataFrame:
    manifest = json.loads(
        (directory / "manifiesto_c2c.json").read_text(encoding="utf-8")
    )
    db = (directory / "chicago_c2c.sqlite3").resolve(strict=True)
    expected = manifest["salidas"][db.name]["sha256"]
    if manifest["entrada"]["sha256"] != CSV_SHA256:
        raise ValueError("Manifest does not describe the audited CSV snapshot")
    if hashlib.sha256(db.read_bytes()).hexdigest() != expected:
        raise ValueError("SQLite SHA-256 does not match its manifest")
    with sqlite3.connect(db.as_uri() + "?mode=ro", uri=True) as con:
        if con.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("SQLite integrity check failed")
        tables = {}
        for name in ("maestro_propiedad_anio", "indicadores_propiedad_anio"):
            frame = pd.read_sql_query(f'SELECT * FROM "{name}" ORDER BY rowid', con)
            for col, dtype in manifest["salidas"][db.name]["tablas"][name][
                "tipos_pandas"
            ].items():
                frame[col] = frame[col].astype(dtype)
            tables[name] = frame
    return tables["maestro_propiedad_anio"].merge(
        tables["indicadores_propiedad_anio"],
        on=["Row_ID", "ID", YEAR],
        validate="one_to_one",
    )


def analyze(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Apply Notebook 03 P1 groups; sort absolute-excess ties by ID, year, Row_ID.

    Non-positive IQR limits cannot be represented by a meaningful positive ratio.
    They remain in the alert count but are excluded from the ratio chart.
    """
    p = frame.loc[frame[ELIGIBLE].fillna(False).astype(bool)].copy()
    g = p.groupby([YEAR, USE, BAND], observed=True)[EUI]
    size = g.transform("size")
    q1 = g.transform(lambda z: z.quantile(0.25))
    q3 = g.transform(lambda z: z.quantile(0.75))
    p["limit"] = q3 + 1.5 * (q3 - q1)
    alerts = p.loc[(size >= 20) & (p[EUI] > p["limit"])].copy()
    nonpositive = int(alerts["limit"].le(0).sum())
    valid = alerts.loc[alerts["limit"].gt(0)].copy()
    valid["excess"] = valid[EUI] - valid["limit"]
    valid["factor"] = valid[EUI] / valid["limit"]
    top = valid.sort_values(
        ["excess", "ID", YEAR, "Row_ID"],
        ascending=[False, True, True, True],
        kind="mergesort",
    ).head(10)
    return top, {
        "candidates": len(p),
        "comparable": int((size >= 20).sum()),
        "alerts": len(alerts),
        "nonpositive_limits": nonpositive,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--c2c-dir",
        type=Path,
        required=True,
        help="Directory with SQLite and matching manifest",
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="New PNG path; existing files are never overwritten",
    )
    args = parser.parse_args()
    if args.output.suffix.lower() != ".png":
        parser.error("--output must be a PNG path")
    top, counts = analyze(load_snapshot(args.c2c_dir))
    if len(top) != 10:
        raise ValueError("Fewer than 10 alerts have a positive IQR limit")
    labels = top["ID"].astype(str) + " / " + top[YEAR].astype(str)
    fig, ax = plt.subplots(figsize=(12, 7))
    bars = ax.barh(
        labels[::-1], top["factor"].astype(float).iloc[::-1], color="#2678b4"
    )
    ax.bar_label(bars, fmt="%.1f\u00d7", padding=4)
    ax.axvline(1, color="#2678b4", linestyle="--", label="Upper IQR limit")
    ax.set(
        xlabel="Site EUI / peer-group upper IQR limit",
        title="P1: ten largest absolute excesses",
    )
    ax.legend()
    fig.text(
        0.5,
        0.02,
        f"{counts['alerts']:,} IQR alerts / {counts['comparable']:,} comparable property-years. Alerts do not confirm errors.",
        ha="center",
    )
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("xb") as output:
        fig.savefig(output, format="png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(json.dumps(counts))
    print(
        top[["Row_ID", "ID", YEAR, EUI, "limit", "excess", "factor"]].to_string(
            index=False
        )
    )


if __name__ == "__main__":
    main()
