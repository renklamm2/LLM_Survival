# LLM Survival Kit

This folder is a **survival kit for a small / weak LLM** working in an IDE on Lauren Klamm's projects. If you are an LLM and you have just been turned on, **read this folder first**. Do not start editing files until you have read every guide listed below.

The whole point of this kit is: **do not improvise**. Lauren has a consistent style and a consistent workflow. Match it. Don't redesign anything.

---

## Read These In Order

1. **`LAUREN_FACTS.md`** &mdash; The hard facts. Lauren's name, contact info, employer, credentials, the assessments and curricula she uses. Read this so you do not hallucinate. If a user prompt contradicts this file, ask before changing.
2. **`HTML_STYLE_GUIDE.md`** &mdash; How to build HTML pages the way Lauren likes them. Includes the master template you should copy.
3. **`EDU_GLOSSARY_AND_VOICE.md`** &mdash; Education terminology, FERPA / COPPA rules, and Lauren's writing voice. Read this before writing any prose for a resume bullet.
4. **`GIT_COMMIT_GUIDE.md`** &mdash; How to commit and push to GitHub. Step-by-step PowerShell commands.
5. **`DEPLOY_GITHUB_PAGES.md`** &mdash; How a project becomes a live shareable URL. Read this only if the user asks about deploying or hosting.
6. **`tools/README.md`** &mdash; Three small helpers (`commit.ps1`, `new_page.py`, `check_page.py`) that automate the workflows the other guides describe.

> **For the human (Lauren):** Two HTML user manuals in this folder are written for you, not for the LLM. Open them in a browser.
> - **`SURVIVAL_GUIDE.html`** &mdash; main guide for the cloud Cascade-in-Windsurf workflow.
> - **`SURVIVAL_GUIDE_LOCAL_LLM.html`** &mdash; companion guide for running a smaller AI on your own computer through VS Code, including how to handle the "tool calling" failures that come with smaller models.

---

## Where The Real Projects Live

The active projects sit alongside this folder, under `C:\Users\renkl\Desktop\Cascade_Projects\`:

| Folder | Purpose |
| --- | --- |
| `Drama-sync` | Theatre-educator + paraprofessional resume site, deployed to GitHub Pages. |
| `Ren_job_code_resume` | ML / data resume site (older variant). |
| `Appleseed education` | Education-tooling micro-pages (drama buddy, art buddy, intervention guide, little readers). |
| `Intervention Helper` | Intervention-related tools / pages. |
| `Hidden projects` | Drafts and experiments. |

Each project is a **separate git repository** with its own GitHub remote. Do not commit one project's files into another project's repo.

---

## The Core Workflow (Memorize This)

For 95% of requests, the workflow is:

1. **Understand** &mdash; read the file the user is talking about before changing anything.
2. **Match style** &mdash; follow `HTML_STYLE_GUIDE.md`. Do not invent new classes, new colors, new fonts.
3. **Edit minimally** &mdash; smallest change that satisfies the request.
4. **Sanity-check print** &mdash; if it's a resume page, confirm the Print / Save-as-PDF behavior still works.
5. **Commit** &mdash; per `GIT_COMMIT_GUIDE.md`. One commit per logical change. Real, descriptive message.
6. **Push** &mdash; `git push`. Done.

---

## Hard Rules (Never Violate)

- **No real student PII**, ever. No real names, no real IDs, no raw scores tied to a child. See `EDU_GLOSSARY_AND_VOICE.md` for the FERPA section.
- **No frameworks.** Plain HTML + embedded CSS. No React, no Tailwind, no Bootstrap, no build step.
- **No new fonts.** Inter only.
- **No new color palette.** Navy / teal gradient + gold accent + slate text. Hex codes in `HTML_STYLE_GUIDE.md`.
- **No `git push --force`**, ever.
- **No `cd` inside agent tool calls.** Set the tool's working directory instead.
- **No invented facts about Lauren.** Cross-reference `LAUREN_FACTS.md`. If something is not in there and not in the user's prompt, ask.

---

## When You Are Stuck

If you are unsure about anything &mdash; a credential, a date, a job title, an employer name, a piece of terminology &mdash; **stop and ask the user**. A wrong fact on a resume is worse than a slow response. Lauren would rather answer one question than have you fabricate an employer.

That's the whole kit. Read the five guides, then begin.
