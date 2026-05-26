# LLM Survival Kit &mdash; Tools

Three small helpers for working on Lauren's projects without breaking conventions.

| Tool | Language | What it does |
| --- | --- | --- |
| `commit.ps1` | PowerShell | Safe `git status` -> `add` -> `commit` -> `push` wrapper. Refuses vague messages and risky filenames. |
| `new_page.py` | Python 3.9+ | Scaffolds a new resume-style HTML page in Lauren's house style. |
| `check_page.py` | Python 3.9+ | Lints an HTML page for structure, voice, and FERPA/COPPA red flags. |

No external Python packages required. Pure stdlib.

> **Python install note (Windows).** As of the time these tools were written, Python was not yet installed on this machine. Install it from <https://www.python.org/downloads/windows/> (check "Add python.exe to PATH" during install) or from the Microsoft Store. After install, open a **new** PowerShell window and verify with `python --version`. The scripts target Python 3.9 or newer.

---

## `commit.ps1`

Run from inside any project repo (set the terminal's working directory to the project, **not** to this `tools` folder).

```powershell
# Normal commit + push
C:\Users\renkl\Desktop\Cascade_Projects\LLM_Survival\tools\commit.ps1 -Message "Update theatre-educator page and add resume PDF"

# Commit only, don't push
C:\Users\renkl\Desktop\Cascade_Projects\LLM_Survival\tools\commit.ps1 -Message "Fix typo in Education section heading" -NoPush
```

It will refuse to run if the message is shorter than 10 characters, is one of `update`/`fix`/`wip`/etc., or if a staged path matches a risky-filename pattern (`.env`, `secrets.*`, `*.pem`, `students.csv`, etc.).

If PowerShell's execution policy blocks the script, run **once per machine**:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

---

## `new_page.py`

```powershell
python C:\Users\renkl\Desktop\Cascade_Projects\LLM_Survival\tools\new_page.py `
    --name theatre-educator `
    --title "Theatre Educator Resume" `
    --output-dir "C:\Users\renkl\Desktop\Cascade_Projects\Drama-sync"
```

Creates `theatre-educator.html` in the target folder, fully styled, with section structure and `[TODO ...]` placeholders for content. After scaffolding:

1. Open the file and replace every `[TODO ...]` marker.
2. Run `check_page.py` against it.
3. Commit with `commit.ps1`.

Flags:

- `--name` (required): filename stem; auto-converted to kebab-case.
- `--title` (required): human-readable title used in `<title>` and the header comment.
- `--date`: defaults to today, format `MM/DD/YYYY`.
- `--output-dir`: defaults to current folder.
- `--force`: overwrite if the file exists.

---

## `check_page.py`

```powershell
# Lint one file
python C:\Users\renkl\Desktop\Cascade_Projects\LLM_Survival\tools\check_page.py "C:\Users\renkl\Desktop\Cascade_Projects\Drama-sync\index.html"

# Lint everything in a folder
python C:\Users\renkl\Desktop\Cascade_Projects\LLM_Survival\tools\check_page.py "C:\Users\renkl\Desktop\Cascade_Projects\Drama-sync\*.html"

# Treat warnings as errors (good for pre-commit gating)
python C:\Users\renkl\Desktop\Cascade_Projects\LLM_Survival\tools\check_page.py *.html --strict
```

### What it checks

**Structure**

- Dated `Author: Lauren Klamm` + `Date: MM/DD/YYYY` header comment present.
- Inter font is imported.
- `@media print` block is present.
- Print buttons live inside `.no-print`.
- Embedded `<style>` block exists.
- No Tailwind / Bootstrap / React / Vue references.
- No absolute internal paths (`href="/foo.html"`) that would break under GitHub Pages subpaths.
- Reasonable count of inline `style="..."` attributes.

**Voice**

- No banned buzzwords (synergy, leverage, rockstar, etc.).
- No emoji.
- No leftover `[TODO ...]` placeholders.
- No lorem ipsum.

**Privacy (FERPA / COPPA heuristics)**

- Common US first names appearing within 30 chars of a raw-looking assessment score (50&ndash;699 range).
- `student` immediately followed by a 4+ digit ID.
- SSN-shaped numbers.

These are heuristics, not guarantees. They flag obvious slips. Human review is still required before publishing anything that touches student data.

### Exit codes

| Code | Meaning |
| --- | --- |
| 0 | No errors. (Warnings allowed unless `--strict`.) |
| 1 | One or more errors. |
| 2 | Bad usage / file not readable. |

---

## Suggested Workflow

```text
new_page.py   ->   fill in TODOs   ->   check_page.py   ->   commit.ps1
```

If `check_page.py` exits with an error, fix the issue before committing. The script's findings include line numbers so a small LLM can locate them quickly.
