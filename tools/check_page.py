#!/usr/bin/env python3
"""
check_page.py - Lint an HTML page against Lauren's style + voice + privacy rules.

Runs three classes of checks on a single HTML file:

  1. STRUCTURE - dated header comment, Inter font, @media print, etc.
  2. VOICE     - banned buzzwords, emoji, vague TODO leftovers.
  3. PRIVACY   - heuristic FERPA/COPPA red flags (raw-looking score next
                 to a capitalized first name, common roster patterns).

Each finding has a SEVERITY:
    error   - must fix before committing
    warn    - should fix; might be intentional in rare cases
    info    - nice to know

USAGE
    python check_page.py path/to/file.html
    python check_page.py path/to/file.html --strict   # treat warns as errors
    python check_page.py *.html

EXIT CODES
    0   no errors (warns allowed unless --strict)
    1   one or more errors found
    2   bad usage / file not readable
"""

from __future__ import annotations

import argparse
import glob
import re
import sys
from dataclasses import dataclass
from pathlib import Path


# ---------------------------------------------------------------------------
# Finding type
# ---------------------------------------------------------------------------
@dataclass
class Finding:
    severity: str   # 'error' | 'warn' | 'info'
    code: str
    message: str
    line: int | None = None

    def format(self, path: Path) -> str:
        loc = f":{self.line}" if self.line else ""
        return f"{path}{loc} [{self.severity.upper():5s}] {self.code}: {self.message}"


# ---------------------------------------------------------------------------
# Rule lists
# ---------------------------------------------------------------------------
BANNED_BUZZWORDS = [
    "synergy", "leverage", "stakeholder", "passionate about",
    "results-driven", "results driven", "team player", "go-getter",
    "rockstar", "ninja", "dynamic individual", "thought leader",
    "best-in-class", "best in class", "world-class", "world class",
    "move the needle", "circle back", "deep dive",
]

# Common US first names that, if found right next to a number that looks
# like a raw assessment score, suggest a FERPA leak. Kept short on purpose
# to limit false positives. The point is to flag obvious slips, not to be
# a real PII detector.
COMMON_FIRST_NAMES = {
    "aiden", "ava", "benjamin", "charlotte", "daniel", "ella", "ethan",
    "emma", "grace", "hannah", "isabella", "jackson", "james", "jacob",
    "jayden", "liam", "logan", "lucas", "madison", "mason", "mia",
    "noah", "olivia", "samantha", "sophia", "william", "zoe",
}

# DIBELS composite scores typically range ~50-700; raw subtest scores
# typically 0-150. Tight range to keep false positives low.
SCORE_RE = re.compile(r"\b(?:[5-9]\d|[1-6]\d{2})\b")

EMOJI_RE = re.compile(
    "["                       # most emoji ranges
    "\U0001F300-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U0001F1E6-\U0001F1FF"
    "]",
    flags=re.UNICODE,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def line_of(text: str, idx: int) -> int:
    return text.count("\n", 0, idx) + 1


def find_all(pattern: str, text: str, *, flags: int = 0) -> list[tuple[int, str]]:
    return [(m.start(), m.group(0)) for m in re.finditer(pattern, text, flags)]


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------
def check_structure(text: str) -> list[Finding]:
    f: list[Finding] = []

    # Dated header comment within first 30 lines
    head = "\n".join(text.splitlines()[:30])
    if "Author: Lauren Klamm" not in head:
        f.append(Finding("error", "STRUCT001",
            "Missing 'Author: Lauren Klamm' in the top-of-file HTML comment."))
    if not re.search(r"Date:\s*\d{2}/\d{2}/\d{4}", head):
        f.append(Finding("error", "STRUCT002",
            "Missing dated 'Date: MM/DD/YYYY' line in the top-of-file HTML comment."))

    # <title>
    if not re.search(r"<title>\s*Lauren Klamm", text, re.IGNORECASE):
        f.append(Finding("warn", "STRUCT003",
            "<title> should contain 'Lauren Klamm' for consistent browser-tab branding."))

    # Inter font
    if "family=Inter" not in text:
        f.append(Finding("error", "STRUCT004",
            "Inter font @import is missing. All Lauren pages use Inter."))

    # @media print
    if "@media print" not in text:
        f.append(Finding("error", "STRUCT005",
            "Missing @media print block. Pages must be printable to PDF."))

    # no-print class on print button area
    if "window.print()" in text and "no-print" not in text:
        f.append(Finding("warn", "STRUCT006",
            "Print button found but no '.no-print' class. The button will appear in the PDF."))

    # Embedded <style> block
    if "<style" not in text:
        f.append(Finding("error", "STRUCT007",
            "No embedded <style> block found. Lauren's pages keep CSS embedded."))

    # Forbidden frameworks
    if re.search(r"\b(tailwindcss|cdn\.tailwindcss|bootstrap|react|vue\.js)\b",
                 text, re.IGNORECASE):
        f.append(Finding("error", "STRUCT008",
            "Detected a forbidden framework reference (Tailwind/Bootstrap/React/Vue)."))

    # Absolute paths in href/src that look like internal links
    for idx, m in find_all(r'(href|src)="(/[^"#?][^"]*)"', text):
        attr_val = m
        # Allow /, /#anchor, and protocol-only roots; flag plain absolute
        # internal paths that would break under GitHub Pages /repo/ subpath.
        if re.search(r'(href|src)="/[^/]', attr_val):
            f.append(Finding("warn", "STRUCT009",
                f"Absolute internal path {attr_val!r}. Use a relative path so the page works under /repo/.",
                line=line_of(text, idx)))

    # Inline style attributes (warn only - existing pages have a few)
    inline = find_all(r'style="[^"]+"', text)
    if len(inline) > 5:
        f.append(Finding("warn", "STRUCT010",
            f"Found {len(inline)} inline style=\"...\" attributes. "
            "Prefer the embedded <style> block; many inline styles is a smell."))

    return f


def check_voice(text: str) -> list[Finding]:
    f: list[Finding] = []
    lower = text.lower()

    for word in BANNED_BUZZWORDS:
        idx = lower.find(word)
        if idx >= 0:
            f.append(Finding("error", "VOICE001",
                f"Banned buzzword: {word!r}. See EDU_GLOSSARY_AND_VOICE.md.",
                line=line_of(text, idx)))

    # Emoji
    for m in EMOJI_RE.finditer(text):
        f.append(Finding("error", "VOICE002",
            f"Emoji {m.group(0)!r} found. Lauren's pages do not use emoji.",
            line=line_of(text, m.start())))

    # Stale TODO placeholders from new_page.py
    for m in re.finditer(r"\[TODO[^\]]*\]", text):
        f.append(Finding("warn", "VOICE003",
            f"Unfilled placeholder {m.group(0)!r}. Replace before shipping.",
            line=line_of(text, m.start())))

    # Lorem ipsum
    if re.search(r"\blorem ipsum\b", lower):
        f.append(Finding("error", "VOICE004",
            "Lorem ipsum text found. Replace before shipping."))

    return f


def check_privacy(text: str) -> list[Finding]:
    """
    Heuristic FERPA/COPPA scan. NOT a substitute for human review.
    Flags any common first name within 30 characters of a number that
    looks like a raw assessment score.
    """
    f: list[Finding] = []
    lower = text.lower()

    # Strip HTML tags for proximity scanning so 'class="job"' doesn't count.
    text_only = re.sub(r"<[^>]+>", " ", text)
    text_only_lower = text_only.lower()

    name_positions = []
    for name in COMMON_FIRST_NAMES:
        for m in re.finditer(rf"\b{name}\b", text_only_lower):
            name_positions.append((m.start(), name))

    for pos, name in name_positions:
        window = text_only[max(0, pos - 30): pos + 30 + len(name)]
        if SCORE_RE.search(window):
            f.append(Finding("error", "PRIV001",
                f"Possible FERPA leak: first name {name!r} appears within 30 chars "
                "of a number that looks like a raw score. Use 'Student A' and "
                "normalized indices instead."))

    # Plain "Student #1234" or 4+ digit IDs near the word "student"
    for m in re.finditer(r"student[^a-z]{1,8}\d{4,}", lower):
        f.append(Finding("error", "PRIV002",
            "Possible FERPA leak: 'student' immediately followed by a 4+ digit ID."))

    # SSN-shaped numbers
    if re.search(r"\b\d{3}-\d{2}-\d{4}\b", text):
        f.append(Finding("error", "PRIV003",
            "SSN-shaped number found. Remove."))

    return f


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------
def lint_file(path: Path) -> list[Finding]:
    text = path.read_text(encoding="utf-8", errors="replace")
    findings: list[Finding] = []
    findings += check_structure(text)
    findings += check_voice(text)
    findings += check_privacy(text)
    return findings


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("paths", nargs="+", help="HTML file(s) to lint. Globs OK.")
    p.add_argument("--strict", action="store_true",
                   help="Treat warns as errors.")
    p.add_argument("--quiet", action="store_true",
                   help="Only print errors (suppress warns and infos).")
    return p.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    files: list[Path] = []
    for raw in args.paths:
        matched = [Path(p) for p in glob.glob(raw)] or [Path(raw)]
        files.extend(matched)

    files = [p for p in files if p.is_file()]
    if not files:
        print("ERROR: no readable files matched", file=sys.stderr)
        return 2

    total_errors = 0
    total_warns = 0

    for path in files:
        findings = lint_file(path)
        for f in findings:
            if args.quiet and f.severity != "error":
                continue
            print(f.format(path))
            if f.severity == "error":
                total_errors += 1
            elif f.severity == "warn":
                total_warns += 1

    print()
    print(f"Summary: {len(files)} file(s), {total_errors} error(s), {total_warns} warn(s).")

    if total_errors > 0:
        return 1
    if args.strict and total_warns > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
