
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