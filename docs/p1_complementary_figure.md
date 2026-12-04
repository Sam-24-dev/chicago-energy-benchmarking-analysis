# Complementary P1 IQR figure

This figure complements the original P1 histogram and does not modify Notebook 03. It reproduces the exposure chart from the verified C2C SQLite and matching manifest. The script checks the input CSV hash recorded in the manifest, verifies the SQLite SHA-256, and opens the database read-only.

From the project root, with the dependencies in `requirements.txt` installed, use a **new** output path:

```bash
python scripts/regenerate_p1_iqr.py --c2c-dir data/processed --output p1_iqr_check.png
```

`--c2c-dir` must contain `chicago_c2c.sqlite3` and `manifiesto_c2c.json` generated together by Notebook 02. The output must not already exist. No input data is written by the script. Follow the [notebook guide](../notebooks/README.md) to configure a fresh output directory for Notebook 02.

P1 uses eligible property-year records grouped by reporting year, primary use and floor-area band. Groups require at least 20 records. An alert exceeds `Q3 + 1.5 × IQR` for its group. The chart selects the ten greatest **absolute excesses** above that limit and plots `Site EUI / upper limit`; ranking is not by ratio. Equal excesses are ordered deterministically by ID, year and Row_ID. Alerts with non-positive limits remain in the alert count but are excluded from the ratio chart, avoiding division by zero or a misleading negative ratio. Fewer than ten eligible ratios cause a clear error.

For the audited snapshot: 22,692 candidates, 19,134 comparable property-years, 536 alerts and no alert with a non-positive limit. The ten IDs and years, Site EUI, limits and excesses were compared with the independently supplied exposure CSV. Alerts are descriptive flags, not confirmed data errors or diagnoses.
