# Lesson 2 — Git and GitHub: put your project online

**Goal:** Turn "Learn Data Engineering" into a Git repo, make clean commits, and push it to GitHub
as your portfolio repo.
**Time:** ~1.5–2 hours.

Git is version control: a saved history of every change to your code. GitHub is where that
history lives online, so employers (and future you) can see it. Every data engineering job uses both.

---

## Step 0: Finish Lesson 1 first (10 min)

Fix the exercise 2 bug (see Claude's feedback) and add the exercise 4 R comment. You'll commit
the finished version in this lesson.

## Step 1: Fix a hidden problem: your Desktop is already a repo (5 min)

Run this from inside `Learn Data Engineering`:

```bash
git rev-parse --show-toplevel
```

It prints `/Users/talmagecorey/Desktop`. At some point `git init` was run on your **whole Desktop**.
That repo has zero commits, so nothing is in it, but it means Git thinks your resumes, LSAT
folder, and settlement spreadsheet are all part of one project. You don't want that.

Remove it (this deletes only Git's empty tracking folder, **not** your files):

```bash
ls -a ~/Desktop/.git           # look first: you should see HEAD, config, objects...
rm -rf ~/Desktop/.git
```

> Habit to build: **look before you delete.** `rm -rf` has no undo.

## Step 2: Make this folder a repo (10 min)

```bash
cd ~/Desktop/ClaudeCode/"Learn Data Engineering"
git init -b main
git status
```

`git status` is the command you'll run most. It shows what Git sees: right now everything is
"untracked".

## Step 3: Write a .gitignore (15 min)

Some files should **never** go online: your venv (huge, rebuildable), Mac junk files, and later,
passwords and API keys. Create a file named `.gitignore` in `Learn Data Engineering`:

```
# Python
.venv/
__pycache__/

# Mac
.DS_Store

# Secrets (you'll need this in later lessons)
.env

# Data outputs: the script makes these, so the code is what matters
*.csv
```

Run `git status` again. `.venv` and the CSVs should be gone from the list.

> **Why ignore the CSVs?** In data engineering, you commit the *code that makes the data*, not
> the data. Anyone can rerun `fetch_bls.py` to get fresh numbers.

## Step 4: Your first commits (20 min)

Git saves work in two moves: **stage** (`git add`: pick what goes in) then **commit**
(`git commit`: save a snapshot with a message).

```bash
git add .gitignore
git commit -m "Add .gitignore"

git add README.md lesson-01/ lesson-02/
git commit -m "Lesson 1: BLS extract script"

git log --oneline
```

Good commit messages say *what changed*, in a few words, in the present tense: "Add CPI series",
not "stuff" or "updates".

## Step 5: Put it on GitHub (25 min)

1. Make a free account at https://github.com if you don't have one.
2. Install GitHub's command-line tool and log in (pick **GitHub.com → HTTPS → Login with a web browser**):

   ```bash
   brew install gh
   gh auth login
   ```

3. Create the online repo and push in one step:

   ```bash
   gh repo create learn-data-engineering --public --source=. --push
   ```

4. Open it: `gh repo view --web`. Your code is online.

## Step 6: The everyday loop (10 min)

From now on, every work session ends the same way:

```bash
git status                     # what changed?
git add <files>                # stage it
git commit -m "Short message"  # save it
git push                       # send it to GitHub
```

---

## Exercises

1. **Make a change and push it.** Edit `fetch_bls.py` so `OUTPUT_FILE` is `"bls_data.csv"`
   (a better name now that it holds two series). Commit and push. Find the change on GitHub
   (click the commit; green lines are additions and red lines are removals).
2. **Use `git diff`.** Change a comment in the script, then run `git diff` *before* staging.
   What does it show? Then run `git restore fetch_bls.py`. What happened to your change?
3. **Test the .gitignore.** Create a file `.env` with `BLS_KEY=test`. Run `git status`.
   Does Git see it? Explain in one sentence why that matters.
4. **Write a real README.** Replace the top of `README.md` with 3–4 sentences a recruiter would
   read: what the project is, what data it uses, and what tools you're learning. Commit and push.

## Done?

Tell Claude **"done with lesson 2"** and paste:
- your GitHub repo link
- the output of `git log --oneline`
- your answer to exercise 3

Next up: Lesson 3, pandas cleaning and writing functions (Python for R users).

## Troubleshooting
- `Author identity unknown` → run `git config --global user.name "Your Name"` and
  `git config --global user.email "you@example.com"` (use the email on your GitHub account).
- `rejected ... fetch first` on push → the GitHub copy has changes yours doesn't. Run `git pull`,
  then `git push`.
- Committed something by mistake (not pushed yet) → `git reset --soft HEAD~1` undoes the last
  commit but keeps your files.
- `brew: command not found` → install Homebrew from https://brew.sh.
