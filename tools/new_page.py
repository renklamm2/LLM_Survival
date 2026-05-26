#!/usr/bin/env python3
"""
new_page.py - Scaffold a new resume-style HTML page in Lauren's house style.

The output file is a single self-contained HTML file that already follows
HTML_STYLE_GUIDE.md: dated header comment, Inter font, navy/teal/gold
palette, embedded CSS, @media print block, no-print buttons.

The page body is left as TODO placeholders. The LLM/human filling it in
should keep the section structure and only replace the bracketed [...]
placeholders.

USAGE
    python new_page.py --name theatre-educator --title "Theatre Educator Resume"
    python new_page.py --name theatre-educator --title "Theatre Educator Resume" \\
        --output-dir "C:/Users/renkl/Desktop/Cascade_Projects/Drama-sync"

Filename will be lowercased and kebab-cased automatically.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import re
import sys
from pathlib import Path


def kebab(name: str) -> str:
    """Convert any reasonable input into kebab-case."""
    name = name.strip().lower()
    name = re.sub(r"[^\w\s-]", "", name)
    name = re.sub(r"[\s_]+", "-", name)
    name = re.sub(r"-+", "-", name).strip("-")
    return name or "page"


TEMPLATE = """<!DOCTYPE html>
<!--
    {title} - Resume / impact page
    Author: Lauren Klamm
    Date: {date}
    Target Role: [TODO - role and district]
    Notes: Single-file HTML styled to match institutional / professional
           aesthetic. Includes Print/Save-as-PDF button and links to
           supporting data pages.
-->
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lauren Klamm &mdash; {title}</title>
    <style>
        /* Lauren Klamm | {date} | {title} stylesheet */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

        * {{ margin: 0; padding: 0; box-sizing: border-box; }}

        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            color: #1a1a2e;
            background: #f0f0f5;
            line-height: 1.5;
            font-size: 14px;
        }}

        .resume {{
            max-width: 8.5in;
            margin: 20px auto;
            background: white;
            box-shadow: 0 4px 24px rgba(0,0,0,0.12);
            border-radius: 4px;
            overflow: hidden;
        }}

        @media print {{
            body {{ background: white; }}
            .resume {{ box-shadow: none; margin: 0; max-width: 100%; }}
            .no-print {{ display: none; }}
            @page {{ margin: 0.4in; size: letter; }}
        }}

        .header {{
            background: linear-gradient(135deg, #0f2027 0%, #1e3a5f 50%, #2c5364 100%);
            color: white;
            padding: 36px 48px 28px;
            position: relative;
            overflow: hidden;
        }}
        .header::after {{
            content: '';
            position: absolute;
            top: 0; right: 0;
            width: 220px; height: 100%;
            background: linear-gradient(135deg, transparent 40%, rgba(250,204,21,0.15) 100%);
        }}
        .header h1 {{ font-size: 28px; font-weight: 700; letter-spacing: 1.5px; margin-bottom: 4px; }}
        .header .title {{ font-size: 15px; font-weight: 400; color: #fde68a; letter-spacing: 0.5px; margin-bottom: 14px; }}

        .contact-row {{ display: flex; gap: 24px; flex-wrap: wrap; font-size: 12.5px; color: #cbd5e1; }}
        .contact-row span {{ display: flex; align-items: center; gap: 6px; }}

        .credential-badge {{
            display: inline-block;
            margin-top: 12px;
            padding: 4px 14px;
            background: rgba(34,197,94,0.2);
            border: 1px solid rgba(34,197,94,0.5);
            border-radius: 20px;
            color: #86efac;
            font-size: 11.5px;
            font-weight: 600;
            letter-spacing: 0.8px;
        }}

        .body {{ padding: 32px 48px 40px; }}
        .section {{ margin-bottom: 26px; }}
        .section-title {{
            font-size: 13px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 2px;
            color: #1e3a5f;
            border-bottom: 2px solid #1e3a5f;
            padding-bottom: 6px;
            margin-bottom: 14px;
        }}

        .summary {{ font-size: 13.5px; line-height: 1.65; color: #334155; }}
        .summary strong {{ color: #1e3a5f; }}

        .impact-row {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: 14px; }}
        .impact-card {{ border: 1px solid #e2e8f0; border-left: 3px solid #1e3a5f; padding: 10px 12px; background: #f8fafc; }}
        .impact-card .num {{ font-size: 18px; font-weight: 700; color: #1e3a5f; line-height: 1.1; }}
        .impact-card .lbl {{ font-size: 11px; color: #475569; margin-top: 2px; line-height: 1.3; }}

        .skills-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px 32px; }}
        .skill-category h4 {{
            font-size: 12px; font-weight: 600; color: #1e3a5f;
            margin-bottom: 3px; text-transform: uppercase; letter-spacing: 0.5px;
        }}
        .skill-category p {{ font-size: 12.5px; color: #475569; line-height: 1.55; }}

        .highlight {{ margin-bottom: 16px; padding-left: 14px; border-left: 3px solid #fde68a; }}
        .highlight:hover {{ border-left-color: #f59e0b; }}
        .highlight h4 {{ font-size: 13.5px; font-weight: 600; color: #1a1a2e; margin-bottom: 1px; }}
        .highlight .tech {{ font-size: 11.5px; color: #6366f1; font-style: italic; margin-bottom: 4px; }}
        .highlight ul {{ padding-left: 16px; font-size: 12.5px; color: #475569; }}
        .highlight li {{ margin-bottom: 2px; }}

        .job {{ margin-bottom: 20px; page-break-inside: avoid; }}
        .job-header {{ display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; margin-bottom: 2px; }}
        .job h4 {{ font-size: 14px; font-weight: 600; color: #1a1a2e; }}
        .job .dates {{ font-size: 12px; color: #64748b; font-weight: 500; }}
        .job .company {{ font-size: 12.5px; color: #6366f1; font-weight: 500; margin-bottom: 6px; }}
        .job ul {{ padding-left: 16px; font-size: 12.5px; color: #475569; }}
        .job li {{ margin-bottom: 3px; }}
        .job li strong {{ color: #1e293b; }}

        .edu-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6px 32px; font-size: 12.5px; color: #475569; }}
        .edu-item {{ display: flex; align-items: center; gap: 8px; }}
        .edu-item .dot {{ width: 6px; height: 6px; background: #1e3a5f; border-radius: 50%; flex-shrink: 0; }}

        .actions {{ display: flex; gap: 12px; justify-content: center; margin: 16px auto; flex-wrap: wrap; }}
        .btn {{
            padding: 10px 26px; background: #1e3a5f; color: white;
            border: none; border-radius: 6px; font-size: 14px; font-weight: 500;
            cursor: pointer; text-decoration: none; display: inline-block;
        }}
        .btn:hover {{ background: #2d4a73; }}
        .btn.alt {{ background: #047857; }}
        .btn.alt:hover {{ background: #065f46; }}

        a {{ color: inherit; text-decoration: none; }}
        a.link {{ color: #1e3a5f; text-decoration: underline; text-decoration-color: rgba(30,58,95,0.4); font-weight: 500; }}
        a.link:hover {{ text-decoration-color: #1e3a5f; }}
        .header a {{ color: #fde68a; }}
        .header a:hover {{ color: #fef3c7; text-decoration: underline; }}
    </style>
</head>
<body>

<!-- ============================================================
     RESUME BODY
     Lauren Klamm | {date}
     Section order: Summary -> Impact metrics -> Core Skills ->
     Signature Contributions -> Experience -> Education
     ============================================================ -->
<div class="resume">

    <!-- HEADER -->
    <div class="header">
        <h1>LAUREN M. KLAMM</h1>
        <div class="title">[TODO Role] &nbsp;|&nbsp; [TODO Specialty] &nbsp;|&nbsp; [TODO Specialty]</div>
        <div class="contact-row">
            <span>Stafford, VA</span>
            <span>(607) 435-2384</span>
            <span><a href="mailto:renklamm2@gmail.com">renklamm2@gmail.com</a></span>
            <span><a href="performance-data.html">SOL Growth Data &rarr;</a></span>
            <span><a href="student-impact.html">Student Impact &rarr;</a></span>
        </div>
        <div class="credential-badge">VA DOE PROVISIONAL LICENSE &mdash; ELEMENTARY EDUCATION</div>
    </div>

    <!-- BODY -->
    <div class="body">

        <!-- SUMMARY -->
        <div class="section">
            <div class="section-title">Professional Summary</div>
            <p class="summary">[TODO 2-4 sentence summary in first person. Bold key phrases.]</p>

            <div class="impact-row">
                <div class="impact-card"><div class="num">[TODO]</div><div class="lbl">[TODO label]</div></div>
                <div class="impact-card"><div class="num">[TODO]</div><div class="lbl">[TODO label]</div></div>
                <div class="impact-card"><div class="num">[TODO]</div><div class="lbl">[TODO label]</div></div>
                <div class="impact-card"><div class="num">[TODO]</div><div class="lbl">[TODO label]</div></div>
            </div>
        </div>

        <!-- CORE COMPETENCIES -->
        <div class="section">
            <div class="section-title">Core Competencies</div>
            <div class="skills-grid">
                <div class="skill-category"><h4>[TODO Category]</h4><p>[TODO comma-separated skills]</p></div>
                <div class="skill-category"><h4>[TODO Category]</h4><p>[TODO comma-separated skills]</p></div>
                <div class="skill-category"><h4>[TODO Category]</h4><p>[TODO comma-separated skills]</p></div>
                <div class="skill-category"><h4>[TODO Category]</h4><p>[TODO comma-separated skills]</p></div>
            </div>
        </div>

        <!-- SIGNATURE CONTRIBUTIONS -->
        <div class="section">
            <div class="section-title">Signature Contributions</div>
            <div class="highlight">
                <h4>[TODO Contribution title]</h4>
                <div class="tech">[TODO tools / curricula / methods]</div>
                <ul>
                    <li>[TODO bullet with <strong>bolded outcome</strong>]</li>
                    <li>[TODO bullet]</li>
                </ul>
            </div>
        </div>

        <!-- EXPERIENCE -->
        <div class="section">
            <div class="section-title">Professional Experience</div>
            <div class="job">
                <div class="job-header">
                    <h4>[TODO Job Title]</h4>
                    <span class="dates">[TODO YYYY - YYYY or Present]</span>
                </div>
                <div class="company">[TODO Employer] &mdash; [TODO City, State]</div>
                <ul>
                    <li>[TODO action verb + measurable result]</li>
                </ul>
            </div>
        </div>

        <!-- EDUCATION -->
        <div class="section">
            <div class="section-title">Education &amp; Certifications</div>
            <div class="edu-grid">
                <div class="edu-item"><div class="dot"></div><span><strong>[TODO Credential]</strong> &mdash; [TODO Issuer, Year]</span></div>
            </div>
        </div>

    </div>
</div>

<!-- Action buttons | hidden on print -->
<div class="actions no-print">
    <button class="btn" onclick="window.print()">Print / Save as PDF</button>
    <a class="btn alt" href="performance-data.html">View SOL Growth Charts</a>
    <a class="btn alt" href="student-impact.html">View Student Impact</a>
</div>

</body>
</html>
"""


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Scaffold a new Lauren-style HTML page.")
    p.add_argument("--name", required=True,
                   help="Filename stem. Will be kebab-cased. e.g. theatre-educator")
    p.add_argument("--title", required=True,
                   help="Human-readable page title, e.g. 'Theatre Educator Resume'")
    p.add_argument("--date", default=None,
                   help="Date in MM/DD/YYYY (defaults to today)")
    p.add_argument("--output-dir", default=".",
                   help="Where to write the file (default: current dir)")
    p.add_argument("--force", action="store_true",
                   help="Overwrite if the file already exists")
    return p.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    today = _dt.date.today()
    date = args.date or today.strftime("%m/%d/%Y")

    if not re.fullmatch(r"\d{2}/\d{2}/\d{4}", date):
        print(f"ERROR: --date must be MM/DD/YYYY (got {date!r})", file=sys.stderr)
        return 2

    stem = kebab(args.name)
    out_dir = Path(args.output_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{stem}.html"

    if out_path.exists() and not args.force:
        print(f"ERROR: {out_path} already exists. Use --force to overwrite.",
              file=sys.stderr)
        return 1

    html = TEMPLATE.format(title=args.title, date=date)
    out_path.write_text(html, encoding="utf-8", newline="\n")

    print(f"Wrote {out_path}")
    print("Next steps:")
    print("  1. Open the file and replace every [TODO ...] placeholder.")
    print("  2. Run check_page.py against it to verify style compliance.")
    print("  3. Commit with commit.ps1.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
