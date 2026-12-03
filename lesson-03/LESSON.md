# Lesson 3 — Python for R users: pandas cleaning and functions

**Goal:** Write the "T" in ETL. Turn the raw BLS file into a clean table with one row per month,
then compute inflation. You'll write the code yourself, one function at a time.
**Time:** ~2–3 hours (2 sessions is fine).

---

## Step 0: Tidy up Lesson 1 (15 min)

Three leftovers in `lesson-01/fetch_bls.py`:

1. The last two lines (`unemp = ...` and `print(...)`) sit **outside** the
   `if __name__ == "__main__":` block. Indent them 4 spaces so they're inside it, above `df.to_csv(...)`.
   *Why:* code outside that block runs whenever another file imports this one. Lesson 4 will
   import your functions, and you don't want that to trigger an API call.
2. Delete the debug prints in `to_table`: `print(raw["Results"]["series"])` and `print(df.head())`.
3. Add the exercise 4 R comment at the top.

Then rerun it so `bls_data.csv` exists (you renamed the output, so the old CSVs are stale):

```bash
cd lesson-01
python fetch_bls.py
```

Commit: `git add lesson-01/fetch_bls.py` → `git commit -m "Clean up lesson 1 script"` → `git push`.

## Step 1: The R ↔ pandas cheat sheet (20 min)

You already know how to do all of this in R. Here's the translation:

| You want to… | dplyr / tidyr | pandas |
|---|---|---|
| Read a CSV | `read_csv("f.csv")` | `pd.read_csv("f.csv")` |
| Look at it | `glimpse(df)` | `df.info()`, `df.head()` |
| Filter rows | `filter(df, x > 5)` | `df[df["x"] > 5]` |
| Pick columns | `select(df, a, b)` | `df[["a", "b"]]` |
| New column | `mutate(df, c = a / b)` | `df["c"] = df["a"] / df["b"]` |
| Sort | `arrange(df, desc(x))` | `df.sort_values("x", ascending=False)` |
| Group + summarize | `df %>% group_by(g) %>% summarise(m = mean(x))` | `df.groupby("g")["x"].mean()` |
| Long → wide | `pivot_wider(...)` | `df.pivot(index=, columns=, values=)` |
| Missing? | `is.na(x)` | `df["x"].isna()` |
| Lag | `lag(x, 12)` | `df["x"].shift(12)` |

Two things that trip up R users:
- **Indexes.** pandas rows have labels (the "index"). After a pivot, `date` becomes the index
  instead of a column. `df.reset_index()` turns it back into a column.
- **Methods instead of pipes.** Instead of `%>%`, you chain with dots:
  `df.groupby("g")["x"].mean().round(2)`.

Practice: open a Python prompt (`python` in Terminal; type `exit()` to leave) and try a few
rows of the table on `bls_data.csv`.

## Step 2: Read the skeleton (10 min)

Open `lesson-03/transform.py`. It has the same shape as Lesson 1: **settings → functions → main**.
`load_raw` is already done. The other three functions say `TODO`. Your job is to fill them in.

Run it now: `cd lesson-03` then `python transform.py`. You'll get `NotImplementedError: Fill in to_wide()`.
That's expected. Each step below makes the error move one function further.

## Step 3: Long → wide (20 min)

The raw file is **long**: one row per series per month (240 rows). For analysis you want it
**wide**: one row per month and one column per measure (120 rows).

Fill in `to_wide`: pivot so `date` is the index, `series_id` gives the columns and `value`
fills the cells. Then rename the columns with `SERIES_NAMES`. Delete the `raise` line when you're done.

✅ Check: you should get one row per month (120 through Dec 2025, more if BLS has newer months) and two columns, `cpi` and `unemployment_rate`.

## Step 4: Compute inflation (20 min)

Economists report inflation as the **year-over-year % change in CPI**: this month vs. the same
month last year. In pandas, `.pct_change(12)` compares each row with the row 12 rows earlier.
Multiply by 100 to get a percent.

Fill in `add_inflation` so it adds a `cpi_yoy` column, then returns the table.

> Why `fill_method=None`? October 2025 is missing. Without it, pandas would quietly copy
> September's value into October and compute a fake number. In data engineering, **a blank
> is better than a made-up value**. Always know what your tools do with missing data.

✅ Check: the highest `cpi_yoy` should be about **9.06% in June 2022**.

## Step 5: Data-quality checks (20 min)

Fill in `check_quality`. Print:
- the number of rows
- the first and last date (hint: `wide.index.min()`)
- missing values per column (hint: `wide.isna().sum()`)

✅ Check: `cpi_yoy` will be missing in 13 rows. Can you explain why it's 13 and not 1?

## Step 6: Commit (5 min)

```bash
git add lesson-03/
git commit -m "Lesson 3: transform raw BLS data into a clean monthly table"
git push
```

---

## Exercises

1. **Yearly averages.** Print the average unemployment rate for each year, rounded to 2 decimals.
   *Hint:* `wide.groupby(wide.index.year)[...]`. Which year was highest?
2. **Answer the 13-row question** from Step 5 in a comment in `check_quality`.
3. **Write your own function.** Add `def add_real_change(wide):` that adds a column
   `unemp_change_12m`: the change in the unemployment rate vs. 12 months earlier, in
   percentage points (hint: `.diff(12)`). Call it from the main block.
4. **Finish Lesson 2's README.** Your README title is your portfolio's first impression on a
   recruiter. Rewrite it to sound professional (e.g. "BLS Labor Market Pipeline"), add the 3–4
   sentence description from Lesson 2 exercise 4, and tick the Lesson 2 checkbox. Commit and push.

## Done?

Tell Claude **"done with lesson 3"** and paste:
- the output of `python transform.py`
- your answer to exercise 1 (which year, and its average)
- your answer to the Lesson 2 exercise 3 question (does Git see `.env`, and why does that matter?)

Next up: Lesson 4, **PostgreSQL**. Your clean table goes into a real database instead of a CSV.

## Troubleshooting
- `FileNotFoundError: ../lesson-01/bls_data.csv` → you skipped rerunning `fetch_bls.py` in Step 0,
  or you're not running from inside `lesson-03`.
- `KeyError: 'date'` after the pivot → `date` is now the index, not a column. Use `wide.index`.
- `ValueError: Index contains duplicate entries` → the raw file has two rows for the same series
  and month. Look at `raw[raw.duplicated(["series_id", "date"])]`.
