# How To Commit And Push To Git (For A Weak LLM)

This guide tells you, step by step, how to save Lauren's work to GitHub the same way it has been done before. Follow it line by line. Do not skip steps. Do not invent new steps.

The user's machine is **Windows + PowerShell**. All commands below are PowerShell commands.

---

## Rule 0: Never Use `cd`

If you are an agent (Cascade, Windsurf, Cursor, etc.) you must **never** put `cd` inside the command. Instead, set the **working directory (cwd)** of the tool call to the project folder, for example:

```
C:\Users\renkl\Desktop\Cascade_Projects\Drama-sync
```

If you are a human running these in a terminal, just open PowerShell **inside** the project folder (right-click the folder -> "Open in Terminal").

---

## Step 1: Check Where You Are

Always run this first. It tells you what branch you are on, what is changed, and what is untracked.

```powershell
git status
```

If this errors with "not a git repository", you are in the wrong folder. Stop. Ask the user.

---

## Step 2: See What Changed (Optional But Recommended)

```powershell
git diff
```

For files that are brand new (untracked), `git diff` will not show them. To see new files:

```powershell
git status --short
```

---

## Step 3: Stage The Changes

To stage **everything** that changed in the current folder:

```powershell
git add .
```

To stage only **one specific file**:

```powershell
git add index.html
```

Prefer `git add .` for normal work. Only stage one file if the user says so.

---

## Step 4: Commit With A Good Message

The user likes commit messages that:

- **Start with a verb** (`Add`, `Update`, `Fix`, `Correct`, `Remove`, `Genericize`).
- **Are specific.** Say what changed and why if non-obvious.
- **Are short.** One line, ~50&ndash;72 characters when possible.
- **Use a dash `-` for sub-clauses,** not a colon-heavy style.

### Real examples from this user's history (copy this style)

```
Add theatre-educator resume page for Lauren Klamm
Update theatre-educator page and add resume PDF
Update email to renklamm2@gmail.com
Correct title: Instructional Paraprofessional (not Intervention Specialist)
Genericize charts for FERPA/COPPA compliance - normalized indices, no student data
Lauren Klamm paraprofessional resume - 05/05/2026
```

### Bad commit messages (do NOT do this)

- `update` (too vague)
- `fixed stuff` (too vague)
- `WIP` (too vague)
- `asdf` (meaningless)
- `Update index.html` (says the file but not what changed)

### The command

```powershell
git commit -m "Update theatre-educator page and add resume PDF"
```

Use **double quotes** on Windows PowerShell. If your message itself contains a double quote, escape it with a backtick: `` ` ``. Easier: just don't put double quotes inside the message.

---

## Step 5: Push To GitHub

The user's projects already have a remote called `origin` pointing at GitHub. To push:

```powershell
git push
```

If git complains that the upstream is not set (only happens the first time on a new branch), use:

```powershell
git push -u origin main
```

(If the branch is `master` instead of `main`, use `master`. Check with `git branch --show-current`.)

---

## Step 6: Confirm It Worked

```powershell
git log --oneline -5
```

The top line should be your new commit. Done.

---

## The Whole Workflow In One Block (Copy/Paste)

Replace the message in quotes with a real description of your change.

```powershell
git status
git add .
git commit -m "Short clear description of what changed"
git push
git log --oneline -5
```

---

## Common Errors And What To Do

### "Author identity unknown"

Git does not know who you are. Run these once on this machine, then try again:

```powershell
git config --global user.name "Lauren Klamm"
git config --global user.email "renklamm2@gmail.com"
```

### "Updates were rejected because the remote contains work that you do not have"

Someone (or another machine, or GitHub web edit) pushed changes you don't have locally. Pull first, then push:

```powershell
git pull --rebase
git push
```

If `git pull --rebase` reports a conflict, **stop and ask the user**. Do not guess at conflict resolution.

### "fatal: not a git repository"

You are in the wrong folder. The project folder must contain a hidden `.git` directory. Move to the correct project folder (set the tool's `cwd`).

### "nothing to commit, working tree clean"

There is nothing to save. That is fine. Tell the user there were no changes.

### "Permission denied (publickey)" or auth failure on push

The user's auth to GitHub is broken. **Stop and tell the user.** Do not try to fix credentials yourself.

---

## What You Must NEVER Do

- **Never** run `git push --force` or `git push -f`. It can erase the user's history.
- **Never** run `git reset --hard` unless the user explicitly says to.
- **Never** delete the `.git` folder.
- **Never** commit files listed in `.gitignore` (like `*.docx` source files).
- **Never** commit secrets, API keys, passwords, or `.env` files.
- **Never** invent a remote URL. Use whatever `git remote -v` already shows.
- **Never** rebase or rewrite commits that are already on GitHub.

---

## Quick Reference Cheat Sheet

| Goal | Command |
|---|---|
| See what changed | `git status` |
| See line-by-line diff | `git diff` |
| Stage everything | `git add .` |
| Commit | `git commit -m "message"` |
| Push to GitHub | `git push` |
| See recent history | `git log --oneline -10` |
| See remote URL | `git remote -v` |
| See current branch | `git branch --show-current` |

That's it. If you follow Steps 1-6 in order, you will commit correctly every time.
