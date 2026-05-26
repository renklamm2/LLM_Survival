<#
.SYNOPSIS
    Safe git commit + push wrapper for Lauren's projects.

.DESCRIPTION
    Runs `git status`, stages all changes, commits with a sanity-checked
    message, and pushes. Refuses to:
      - force-push
      - accept vague commit messages ("update", "fix", "wip", etc.)
      - commit common secret/PII filename patterns

    Designed to be called by a weak LLM or a human. The script will
    explain what it is doing at every step.

.PARAMETER Message
    The commit message. Must be specific (>= 10 chars, not a banned vague word).

.PARAMETER NoPush
    If set, commits locally but does not push to origin.

.EXAMPLE
    .\commit.ps1 -Message "Update theatre-educator page and add resume PDF"

.EXAMPLE
    .\commit.ps1 -Message "Fix typo in Education section heading" -NoPush
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$Message,

    [switch]$NoPush
)

$ErrorActionPreference = 'Stop'

function Write-Step($text) { Write-Host "==> $text" -ForegroundColor Cyan }
function Write-Ok($text)   { Write-Host "    $text" -ForegroundColor Green }
function Write-Warn($text) { Write-Host "    $text" -ForegroundColor Yellow }
function Write-Err($text)  { Write-Host "    $text" -ForegroundColor Red }

# ---------------------------------------------------------------------------
# 1. Validate we are in a git repo
# ---------------------------------------------------------------------------
Write-Step "Verifying git repository"
try {
    $null = git rev-parse --is-inside-work-tree 2>&1
    if ($LASTEXITCODE -ne 0) { throw "not a git repo" }
} catch {
    Write-Err "Current folder is not a git repository. Aborting."
    exit 1
}
Write-Ok "OK"

# ---------------------------------------------------------------------------
# 2. Validate the commit message
# ---------------------------------------------------------------------------
Write-Step "Validating commit message"

$banned = @('update', 'updates', 'fix', 'fixes', 'fixed', 'wip', 'asdf',
            'stuff', 'misc', 'changes', 'edit', 'edits', 'tweak', 'tweaks',
            '.', 'test', 'temp')

$trim = $Message.Trim()

if ($trim.Length -lt 10) {
    Write-Err "Commit message too short (< 10 chars). Be specific."
    exit 1
}

if ($banned -contains $trim.ToLower()) {
    Write-Err "Commit message '$trim' is on the banned vague-word list."
    Write-Err "Write a specific message describing WHAT changed."
    exit 1
}

if ($trim -match '^[a-z]') {
    Write-Warn "Commit message starts with a lowercase letter."
    Write-Warn "Lauren's convention starts with a capitalized verb (Add/Update/Fix/Correct/Remove)."
}

Write-Ok "Message OK: $trim"

# ---------------------------------------------------------------------------
# 3. Show status
# ---------------------------------------------------------------------------
Write-Step "git status"
git status --short
$status = git status --porcelain
if ([string]::IsNullOrWhiteSpace($status)) {
    Write-Warn "Nothing to commit. Working tree clean. Exiting cleanly."
    exit 0
}

# ---------------------------------------------------------------------------
# 4. Block obviously-bad files (secrets, env files, common PII names)
# ---------------------------------------------------------------------------
Write-Step "Scanning staged paths for risky filenames"

$risky = @('\.env$', '\.env\.', 'secrets?\.', 'credentials?\.', '\.pem$',
           '\.key$', 'id_rsa', '\.pfx$', 'students\.csv$', 'roster\.csv$')

$paths = $status | ForEach-Object {
    if ($_ -match '^\s*[AMR?]+\s+(.+)$') { $matches[1] }
} | Where-Object { $_ }

$blocked = @()
foreach ($p in $paths) {
    foreach ($pat in $risky) {
        if ($p -match $pat) { $blocked += $p; break }
    }
}

if ($blocked.Count -gt 0) {
    Write-Err "Refusing to commit. The following paths look risky:"
    $blocked | ForEach-Object { Write-Err "  $_" }
    Write-Err "If this is intentional, add them in a separate manual commit."
    exit 1
}
Write-Ok "No risky filenames detected"

# ---------------------------------------------------------------------------
# 5. Stage and commit
# ---------------------------------------------------------------------------
Write-Step "git add ."
git add .
if ($LASTEXITCODE -ne 0) { Write-Err "git add failed"; exit 1 }
Write-Ok "Staged"

Write-Step "git commit"
git commit -m $trim
if ($LASTEXITCODE -ne 0) { Write-Err "git commit failed"; exit 1 }
Write-Ok "Committed"

# ---------------------------------------------------------------------------
# 6. Push (unless -NoPush)
# ---------------------------------------------------------------------------
if ($NoPush) {
    Write-Warn "-NoPush set. Skipping push. Run 'git push' manually when ready."
} else {
    Write-Step "git push"
    git push
    if ($LASTEXITCODE -ne 0) {
        Write-Err "Push failed. If the remote is ahead, run:  git pull --rebase  then  git push"
        exit 1
    }
    Write-Ok "Pushed to origin"
}

# ---------------------------------------------------------------------------
# 7. Show recent history
# ---------------------------------------------------------------------------
Write-Step "Recent commits"
git log --oneline -5

Write-Host ""
Write-Host "Done." -ForegroundColor Green
