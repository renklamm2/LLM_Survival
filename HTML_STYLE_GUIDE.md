# How To Build HTML Pages The Way Lauren Likes Them

This guide is written for a **small / weak LLM** working in an IDE. Follow it literally. Copy the templates. Do not redesign things. Lauren has a consistent style across all her resume and impact pages, and your job is to match it, not invent.

---

## The Big Picture (Read This First)

Every HTML page Lauren ships follows these rules:

1. **Single file.** All HTML, CSS, and (if any) JS live in one `.html` file. No external CSS file is required for new pages, but `styles.css` may exist alongside the older pages.
2. **Embedded `<style>` block in the `<head>`.** Not inline styles on every tag. Not a separate stylesheet. One `<style>` block.
3. **Header comment with author + date + purpose.** Always. (See template.)
4. **Print-friendly.** Pages must look correct when the user clicks "Print / Save as PDF". That means a `@media print` block and a "no-print" class for buttons.
5. **One color palette.** Deep navy/teal background gradient in the header (`#0f2027 -> #1e3a5f -> #2c5364`), gold accent (`#fde68a`, `#facc15`, `#f59e0b`), slate text (`#1a1a2e`, `#334155`, `#475569`, `#64748b`), light slate background (`#f0f0f5`, `#f8fafc`).
6. **Inter font** from Google Fonts, with system fallbacks.
7. **Letter-size resume layout** (`max-width: 8.5in`) when it's a resume; full-width responsive when it's a data/impact page.
8. **Section comments inside the body** (`<!-- HEADER -->`, `<!-- SUMMARY -->`, etc.) so future edits are easy.
9. **No frameworks.** No React, no Tailwind, no Bootstrap, no build step. Plain HTML + CSS. Charts use inline SVG or Chart.js via CDN if needed.
10. **Cross-page links.** A resume links out to `performance-data.html` and `student-impact.html`. Keep that pattern.

---

## File Naming Convention

Use lowercase kebab-case: `theatre-educator.html`, `performance-data.html`, `student-impact.html`, `little-readers.html`. The landing page is always `index.html`.

---

## The Master Template

When asked to make a **new resume-style page**, start from this skeleton. Replace the bracketed `[...]` placeholders. Do not remove the comments.

```html
<!DOCTYPE html>
<!--
    [Page Title] - [Short purpose]
    Author: Lauren Klamm
    Date: [MM/DD/YYYY]
    Target Role: [e.g. Paraprofessional, Stafford County Public Schools]
    Notes: Single-file HTML styled to match institutional / professional
           aesthetic. Includes Print/Save-as-PDF button and links to
           supporting data pages.
-->
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lauren Klamm &mdash; [Page Title]</title>
    <style>
        /* Lauren Klamm | [MM/DD/YYYY] | [Page] stylesheet */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            color: #1a1a2e;
            background: #f0f0f5;
            line-height: 1.5;
            font-size: 14px;
        }

        .resume {
            max-width: 8.5in;
            margin: 20px auto;
            background: white;
            box-shadow: 0 4px 24px rgba(0,0,0,0.12);
            border-radius: 4px;
            overflow: hidden;
        }

        @media print {
            body { background: white; }
            .resume { box-shadow: none; margin: 0; max-width: 100%; }
            .no-print { display: none; }
            @page { margin: 0.4in; size: letter; }
        }

        /* Header - deep teal/navy with gold accent */
        .header {
            background: linear-gradient(135deg, #0f2027 0%, #1e3a5f 50%, #2c5364 100%);
            color: white;
            padding: 36px 48px 28px;
            position: relative;
            overflow: hidden;
        }
        .header::after {
            content: '';
            position: absolute;
            top: 0; right: 0;
            width: 220px; height: 100%;
            background: linear-gradient(135deg, transparent 40%, rgba(250,204,21,0.15) 100%);
        }
        .header h1 { font-size: 28px; font-weight: 700; letter-spacing: 1.5px; margin-bottom: 4px; }
        .header .title { font-size: 15px; font-weight: 400; color: #fde68a; letter-spacing: 0.5px; margin-bottom: 14px; }

        .contact-row { display: flex; gap: 24px; flex-wrap: wrap; font-size: 12.5px; color: #cbd5e1; }
        .contact-row span { display: flex; align-items: center; gap: 6px; }

        .credential-badge {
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
        }

        /* Body */
        .body { padding: 32px 48px 40px; }
        .section { margin-bottom: 26px; }
        .section-title {
            font-size: 13px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 2px;
            color: #1e3a5f;
            border-bottom: 2px solid #1e3a5f;
            padding-bottom: 6px;
            margin-bottom: 14px;
        }

        .summary { font-size: 13.5px; line-height: 1.65; color: #334155; }
        .summary strong { color: #1e3a5f; }

        /* Impact metric cards */
        .impact-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: 14px; }
        .impact-card { border: 1px solid #e2e8f0; border-left: 3px solid #1e3a5f; padding: 10px 12px; background: #f8fafc; }
        .impact-card .num { font-size: 18px; font-weight: 700; color: #1e3a5f; line-height: 1.1; }
        .impact-card .lbl { font-size: 11px; color: #475569; margin-top: 2px; line-height: 1.3; }

        /* Skills grid */
        .skills-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px 32px; }
        .skill-category h4 {
            font-size: 12px; font-weight: 600; color: #1e3a5f;
            margin-bottom: 3px; text-transform: uppercase; letter-spacing: 0.5px;
        }
        .skill-category p { font-size: 12.5px; color: #475569; line-height: 1.55; }

        /* Highlight blocks (signature contributions / projects) */
        .highlight { margin-bottom: 16px; padding-left: 14px; border-left: 3px solid #fde68a; }
        .highlight:hover { border-left-color: #f59e0b; }
        .highlight h4 { font-size: 13.5px; font-weight: 600; color: #1a1a2e; margin-bottom: 1px; }
        .highlight .tech { font-size: 11.5px; color: #6366f1; font-style: italic; margin-bottom: 4px; }
        .highlight ul { padding-left: 16px; font-size: 12.5px; color: #475569; }
        .highlight li { margin-bottom: 2px; }

        /* Experience / job blocks */
        .job { margin-bottom: 20px; page-break-inside: avoid; }
        .job-header { display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; margin-bottom: 2px; }
        .job h4 { font-size: 14px; font-weight: 600; color: #1a1a2e; }
        .job .dates { font-size: 12px; color: #64748b; font-weight: 500; }
        .job .company { font-size: 12.5px; color: #6366f1; font-weight: 500; margin-bottom: 6px; }
        .job ul { padding-left: 16px; font-size: 12.5px; color: #475569; }
        .job li { margin-bottom: 3px; }
        .job li strong { color: #1e293b; }

        /* Education grid */
        .edu-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px 32px; font-size: 12.5px; color: #475569; }
        .edu-item { display: flex; align-items: center; gap: 8px; }
        .edu-item .dot { width: 6px; height: 6px; background: #1e3a5f; border-radius: 50%; flex-shrink: 0; }

        /* Action buttons (Print + cross-page links) */
        .actions { display: flex; gap: 12px; justify-content: center; margin: 16px auto; flex-wrap: wrap; }
        .btn {
            padding: 10px 26px; background: #1e3a5f; color: white;
            border: none; border-radius: 6px; font-size: 14px; font-weight: 500;
            cursor: pointer; text-decoration: none; display: inline-block;
        }
        .btn:hover { background: #2d4a73; }
        .btn.alt { background: #047857; }
        .btn.alt:hover { background: #065f46; }

        a { color: inherit; text-decoration: none; }
        a.link { color: #1e3a5f; text-decoration: underline; text-decoration-color: rgba(30,58,95,0.4); font-weight: 500; }
        a.link:hover { text-decoration-color: #1e3a5f; }
        .header a { color: #fde68a; }
        .header a:hover { color: #fef3c7; text-decoration: underline; }
    </style>
</head>
<body>

<!-- ============================================================
     RESUME BODY
     Lauren Klamm | [MM/DD/YYYY]
     Section order: Summary -> Impact metrics -> Core Skills ->
     Signature Contributions -> Experience -> Education
     ============================================================ -->
<div class="resume">

    <!-- HEADER -->
    <div class="header">
        <h1>LAUREN M. KLAMM</h1>
        <div class="title">[Role] &nbsp;|&nbsp; [Specialty] &nbsp;|&nbsp; [Specialty]</div>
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
            <p class="summary">[2-4 sentence summary. Use <strong>bold</strong> on key phrases.]</p>

            <div class="impact-row">
                <div class="impact-card"><div class="num">[Stat]</div><div class="lbl">[Label]</div></div>
                <div class="impact-card"><div class="num">[Stat]</div><div class="lbl">[Label]</div></div>
                <div class="impact-card"><div class="num">[Stat]</div><div class="lbl">[Label]</div></div>
                <div class="impact-card"><div class="num">[Stat]</div><div class="lbl">[Label]</div></div>
            </div>
        </div>

        <!-- CORE COMPETENCIES -->
        <div class="section">
            <div class="section-title">Core Competencies</div>
            <div class="skills-grid">
                <div class="skill-category"><h4>[Category]</h4><p>[Comma-separated skills]</p></div>
                <div class="skill-category"><h4>[Category]</h4><p>[Comma-separated skills]</p></div>
                <div class="skill-category"><h4>[Category]</h4><p>[Comma-separated skills]</p></div>
                <div class="skill-category"><h4>[Category]</h4><p>[Comma-separated skills]</p></div>
            </div>
        </div>

        <!-- SIGNATURE CONTRIBUTIONS -->
        <div class="section">
            <div class="section-title">Signature Contributions</div>
            <div class="highlight">
                <h4>[Contribution Title]</h4>
                <div class="tech">[Tools / curricula / methods]</div>
                <ul>
                    <li>[Bullet with <strong>bolded outcome</strong>]</li>
                    <li>[Bullet]</li>
                </ul>
            </div>
        </div>

        <!-- EXPERIENCE -->
        <div class="section">
            <div class="section-title">Professional Experience</div>
            <div class="job">
                <div class="job-header">
                    <h4>[Job Title]</h4>
                    <span class="dates">[YYYY - YYYY or Present]</span>
                </div>
                <div class="company">[Employer] &mdash; [City, State]</div>
                <ul>
                    <li>[Action verb + measurable result]</li>
                </ul>
            </div>
        </div>

        <!-- EDUCATION -->
        <div class="section">
            <div class="section-title">Education &amp; Certifications</div>
            <div class="edu-grid">
                <div class="edu-item"><div class="dot"></div><span><strong>[Credential]</strong> &mdash; [Issuer, Year]</span></div>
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
```

---

## Style Rules (The "Do / Don't" Cheat Sheet)

### Typography

- **Font:** Inter (Google Fonts) with `-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif` fallback. Always.
- **Body size:** `14px`. Section titles `13px` uppercase with `letter-spacing: 2px`. H1 in header is `28px`.
- **Line-height:** `1.5` body, `1.65` summary paragraphs.
- **Use `&mdash;`** for em-dashes, **`&ndash;`** for en-dashes (date ranges), **`&rarr;`** for right arrows in links, **`&middot;`** for separators. Spell entities out in HTML; don't paste raw unicode.

### Color Palette (Memorize)

| Use | Hex |
|---|---|
| Header gradient | `#0f2027 -> #1e3a5f -> #2c5364` |
| Primary navy (titles, borders, accents) | `#1e3a5f` |
| Gold accent (subtitle, highlight border, header links) | `#fde68a` / `#fef3c7` / `#facc15` / `#f59e0b` |
| Body text | `#1a1a2e` (heading) / `#334155` (summary) / `#475569` (lists) |
| Muted / dates | `#64748b` |
| Card background | `#f8fafc` |
| Page background | `#f0f0f5` |
| Indigo (company name, tech tag) | `#6366f1` |
| Green badge (credentials) | `rgba(34,197,94,...)` / text `#86efac` |
| Green CTA button (`.btn.alt`) | `#047857` hover `#065f46` |

### Layout

- **Resume pages:** centered card, `max-width: 8.5in`, white background, soft shadow.
- **Data / impact pages:** can be wider, but keep the same header style and color palette.
- **Padding inside `.body`:** `32px 48px 40px`. Inside `.header`: `36px 48px 28px`. Don't change these casually.
- **Spacing between sections:** `margin-bottom: 26px` on `.section`.

### Print Behavior (Required)

- Always include the `@media print` block from the template.
- Always wrap any button or interactive control in `class="no-print"` so it disappears in the PDF.
- Use `page-break-inside: avoid` on `.job` blocks so a job doesn't split across pages.
- The print button is always: `<button class="btn" onclick="window.print()">Print / Save as PDF</button>`.

### Content Patterns

- **Section order on a resume:** Summary -> Impact Metrics -> Core Competencies -> Signature Contributions -> Professional Experience -> Education & Certifications.
- **Bullet writing:** action verb first, **bold the measurable outcome**, keep to one sentence. Example: `Designed and delivered <strong>individualized scope-and-sequence</strong> for Tier 3 readers...`
- **Cross-link** to `performance-data.html` and `student-impact.html` from the resume header AND from the action-buttons row at the bottom.

### Charts / Data Visualizations

- **FERPA / COPPA discipline:** **Never** include real student names, real student IDs, or raw scores that could identify a child. Use normalized indices (`Student A`, `Student B`) or aggregate trends only. This is non-negotiable. (See commit `f3405d6 Genericize charts for FERPA/COPPA compliance`.)
- **Use inline SVG** for simple bar/line charts when possible (no JS dependency). If you need real charts, Chart.js via CDN is acceptable.
- Chart colors should reuse the navy / gold / indigo palette above. Don't introduce new hues.

---

## What NOT To Do

- **Do not** add Tailwind, Bootstrap, React, Vue, or any build tool. Plain HTML.
- **Do not** import a second font. Inter only.
- **Do not** add hero images, stock photography, or emoji decorations.
- **Do not** invent new color schemes (no purples, pinks, neons, dark mode toggles unless asked).
- **Do not** put styles in `style="..."` attributes scattered through the markup. Put them in the `<style>` block.
- **Do not** remove the dated header comment.
- **Do not** remove the `<!-- HEADER -->`, `<!-- SUMMARY -->`, etc. section comments.
- **Do not** include real student PII, ever.
- **Do not** rename `index.html`.
- **Do not** delete `.nojekyll` (it's required for GitHub Pages).

---

## Workflow For Editing An Existing Page

1. **Read the file first.** Understand the existing structure before changing anything.
2. **Match the existing class names** (`.section`, `.section-title`, `.highlight`, `.job`, `.impact-card`, etc.). Don't invent new ones unless the user asks.
3. **Add new content inside the existing section structure.** If you need a new section, copy an existing `<div class="section">...</div>` block and modify it.
4. **Test mentally for print.** Ask: "If the user clicks Print / Save as PDF, will this look right? Does anything overflow? Are buttons hidden via `no-print`?"
5. **Update the date in the header comment** if you make a meaningful content change.
6. **Then commit** following `GIT_COMMIT_GUIDE.md`.

---

## Workflow For A Brand New Page

1. Copy the **Master Template** above into a new file with a kebab-case name.
2. Fill in the bracketed `[...]` placeholders with real content.
3. Update the title, the header comment, the page `<title>`, and the dated stylesheet comment.
4. Make sure cross-page links (`performance-data.html`, `student-impact.html`) either point to real files or are removed if not relevant.
5. Open the file in a browser to eyeball it. Click the Print button to confirm it formats correctly as a PDF.
6. Commit per `GIT_COMMIT_GUIDE.md`.

---

## Final Sanity Checklist Before You Say "Done"

- [ ] One single `.html` file, embedded `<style>`, no external framework.
- [ ] Header comment with author, date, purpose.
- [ ] Inter font imported, with system fallback.
- [ ] Navy/teal gradient header with gold accent subtitle.
- [ ] Section comments (`<!-- HEADER -->`, etc.) preserved.
- [ ] `@media print` block present; `.no-print` on buttons.
- [ ] Page-break-inside avoid on `.job` blocks.
- [ ] No real student PII anywhere.
- [ ] Cross-links to sibling pages where appropriate.
- [ ] File name is lowercase-kebab-case.
- [ ] Opens cleanly in a browser AND prints cleanly to PDF.

If every box is checked, the page is ready. Commit it.
