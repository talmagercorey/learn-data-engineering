"""
Lesson 1: your first extract step.

Downloads the U.S. unemployment rate from the Bureau of Labor Statistics
and saves it as a CSV file. This is the "E" in ETL (Extract).

Run it from Terminal (inside this folder, with your venv active):
    python fetch_bls.py
"""

import requests      # makes web requests (like httr in R)
import pandas as pd  # data frames (like a data.frame / tibble in R)

# --- Settings -----------------------------------------------------------
# Each BLS series has an ID. LNS14000000 = national unemployment rate, seasonally adjusted.

SERIES_IDS = ["LNS14000000", "CUUR0000SA0"]
START_YEAR = "2016"
END_YEAR = "2026"
OUTPUT_FILE = "unemployment_updated.csv"

API_URL = "https://api.bls.gov/publicAPI/v2/timeseries/data/"


def fetch(series_ids, start_year, end_year):
    """Ask the BLS API for data and return the raw JSON response as a Python dict."""
    payload = {"seriesid": series_ids, "startyear": start_year, "endyear": end_year}
    response = requests.post(API_URL, json=payload, timeout=30)
    response.raise_for_status()          # stop with an error if the request failed
    data = response.json()
    if data["status"] != "REQUEST_SUCCEEDED":
        raise RuntimeError(f"BLS said: {data.get('message')}")
    return data



def to_table(raw):
    """Turn the nested JSON into a flat table: one row per series per month."""
    rows = []
    print(raw["Results"]["series"])
    for series in raw["Results"]["series"]:
        for obs in series["data"]:
            if not obs["period"].startswith("M") or obs["period"] == "M13":
                continue                 # skip annual averages (M13) and non-monthly rows
            rows.append({
                "series_id": series["seriesID"],
                "year": int(obs["year"]),
                "month": int(obs["period"][1:]),   # "M07" -> 7
                "value": obs["value"],
            })
    df = pd.DataFrame(rows)
    print(df.head())  # like head() in R
    # BLS uses "-" for missing values; turn those into proper blanks (NA)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df["date"] = pd.to_datetime(dict(year=df["year"], month=df["month"], day=1))
    return df.sort_values(["series_id", "date"]).reset_index(drop=True)


if __name__ == "__main__":
    raw = fetch(SERIES_IDS, START_YEAR, END_YEAR)
    df = to_table(raw)
    df.to_csv(OUTPUT_FILE, index=False)
    print(df.tail())                     # like tail() in R
    print(f"\nSaved {len(df)} rows to {OUTPUT_FILE}")

unemp = df[df["series_id"] == "LNS14000000"]
print(f"Maximum value: {unemp.loc[unemp['value'].idxmax()]}")

