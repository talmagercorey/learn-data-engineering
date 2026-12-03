"""
Lesson 3: the "T" in ETL (Transform).

Reads the raw BLS file made by lesson-01/fetch_bls.py and turns it into a clean,
analysis-ready table: one row per month, one column per measure.

Run it from Terminal (inside lesson-03, with your venv active):
    python transform.py
"""

import pandas as pd

# --- Settings -----------------------------------------------------------
INPUT_FILE = "../lesson-01/bls_data.csv"
OUTPUT_FILE = "labor_market_clean.csv"

# Raw BLS series IDs -> readable column names
SERIES_NAMES = {
    "LNS14000000": "unemployment_rate",
    "CUUR0000SA0": "cpi",
}


def load_raw(path):
    """Read the raw CSV. parse_dates turns the text dates into real dates."""
    return pd.read_csv(path, parse_dates=["date"])


def to_wide(df):
    """Long -> wide: one row per date, one column per series.
    R: tidyr::pivot_wider(df, id_cols = date, names_from = series_id, values_from = value)
    """
    # TODO (Step 3): pivot, then rename the columns using SERIES_NAMES.
    # Hint: df.pivot(index=..., columns=..., values=...).rename(columns=...)
    raise NotImplementedError("Fill in to_wide()")


def add_inflation(wide):
    """Add cpi_yoy: the % change in CPI from the same month a year earlier."""
    # TODO (Step 4): use .pct_change(12, fill_method=None) on the cpi column.
    raise NotImplementedError("Fill in add_inflation()")


def check_quality(wide):
    """Print simple data-quality checks. Pipelines check data before they save it."""
    # TODO (Step 5): print the number of rows, the first and last date,
    # and how many values are missing in each column.
    raise NotImplementedError("Fill in check_quality()")


if __name__ == "__main__":
    raw = load_raw(INPUT_FILE)
    wide = to_wide(raw)
    wide = add_inflation(wide)
    check_quality(wide)
    wide.to_csv(OUTPUT_FILE)
    print(wide.tail())
    print(f"\nSaved {len(wide)} rows to {OUTPUT_FILE}")
