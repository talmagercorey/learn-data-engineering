# Lesson 1 — Your first extract script

**Goal:** Run a Python script on your Mac that downloads unemployment data from BLS and saves a CSV.
**Time:** ~1–2 hours.

---

## Step 1: Check your tools (5 min)

Open **Terminal** (Cmd + Space, type "Terminal") and run each line:

```bash
python3 --version
git --version
```

- If `python3` shows 3.10 or higher, you're set. If not, install it from https://www.python.org/downloads/.
- If `git` asks to install "command line developer tools", click **Install** and wait for it to finish.

## Step 2: Go to this folder (2 min)

```bash
cd ~/Desktop/ClaudeCode/"Learn Data Engineering"/lesson-01
ls
```

You should see `LESSON.md` and `fetch_bls.py`. `cd` moves into a folder; `ls` lists what's there.

## Step 3: Make a virtual environment (10 min)

A virtual environment ("venv") is a private box of Python packages for one project, a bit like
`renv` in R. Every data engineering project uses one.

```bash
cd ..                          # go up to "Learn Data Engineering"
python3 -m venv .venv          # create the box (once)
source .venv/bin/activate      # step into it (every new Terminal window)
pip install requests pandas    # install packages (like install.packages())
```

Your prompt now starts with `(.venv)`. That means it's active.

## Step 4: Run the script (5 min)

```bash
cd lesson-01
python fetch_bls.py
```

You should see the last 5 months printed and `Saved ... rows to unemployment.csv`.
Open the CSV in Excel or RStudio to look at it.

> Look at October 2025: the value is blank. BLS never collected it during the government
> shutdown. Real pipelines have to handle gaps like that, and you'll handle it in later lessons.

## Step 5: Read the code (20 min)

Open `fetch_bls.py` in **VS Code** (free: https://code.visualstudio.com) or any text editor.
Read the comments. The script has three parts: **settings → fetch → reshape into a table**.
That's the shape of almost every extract job.

---

## Exercises (this is the important part)

1. **Add more series.** Add the CPI for all urban consumers (`CUUR0000SA0`) to `SERIES_IDS` and
   rerun. How many rows do you get now?
2. **Answer a question in pandas.** At the bottom of the script, before the CSV is saved, add
   code that prints the highest unemployment rate since 2016 and the month it happened.
   *Hint:* `df.loc[df["value"].idxmax()]`, or filter by series first.
3. **Break it on purpose.** Change the series ID to `"FAKE123"` and run it. Read the error.
   Then change it back. Reading errors calmly is half of this job.
4. **R translation.** In a comment at the top, write how you'd do step 2 of `to_table` in R
   (dplyr). This helps you map what you already know onto Python.

## Done?

Tell Claude **"done with lesson 1"** and paste your exercise 2 code and its output.
Next up: Git and GitHub. You'll put this folder online as your portfolio repo.

## Troubleshooting
- `command not found: python` → use `python3`, or activate the venv first (Step 3).
- `ModuleNotFoundError: requests` → venv isn't active; run `source ../.venv/bin/activate`.
- `REQUEST_NOT_PROCESSED` / daily threshold → BLS allows ~25 requests a day without a key.
  Get a free key at https://data.bls.gov/registrationEngine/ (we'll add it in a later lesson).
