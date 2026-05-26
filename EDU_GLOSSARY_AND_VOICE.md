# Education Glossary, Privacy Rules, and Lauren's Writing Voice

This file teaches a weak LLM **what the words mean**, **what is illegal to publish**, and **how Lauren writes**. Read it before you put any prose on a resume page.

---

## Part 1: Glossary (Memorize)

These are terms that appear constantly in Lauren's pages. Use them correctly. Do not paraphrase them into something that sounds similar but means something else.

### Tiers (MTSS / RTI Framework)

- **Tier 1** &mdash; Core classroom instruction delivered to **all** students by the classroom teacher.
- **Tier 2** &mdash; Targeted small-group intervention for students who need extra support beyond Tier 1. Usually 3&ndash;5 students per group, ~30 min per session, 3&ndash;5 days per week.
- **Tier 3** &mdash; Intensive 1:1 or very small group intervention for students with significant skill gaps. Usually daily, longer sessions, individualized scope-and-sequence.

Lauren works at **Tier 2 and Tier 3**. Not Tier 1.

### Assessments

- **VALLS** &mdash; Virginia Language and Literacy Screening System. Virginia's state-mandated literacy screener. Administered to elementary students.
- **DIBELS** &mdash; Dynamic Indicators of Basic Early Literacy Skills (specifically **DIBELS 8** in current use). Brief, fluency-based literacy progress monitor.
- **Amplify mCLASS** &mdash; The platform that hosts DIBELS 8 and progress-monitoring data in many Virginia districts. Often referred to as just "Amplify".
- **SOL** &mdash; Standards of Learning. Virginia's state academic standards and end-of-year tests. Lauren's intervention work is **aligned to SOL**.
- **Praxis** &mdash; National teacher-licensure exam. Lauren passed **Praxis 5134** (Art: Content & Knowledge).

### Intervention Curricula

- **SPIRE** &mdash; Specialized Program Individualizing Reading Excellence. Multisensory, structured-literacy reading curriculum.
- **Empower** &mdash; Intervention curriculum used in some VA districts.
- **Foundations** (Math) &mdash; Math intervention curriculum focused on number sense and fact fluency.

### Other Terms

- **IEP** &mdash; Individualized Education Program. Legally-binding plan for a student with a disability. "IEP-aware" means Lauren tailors her instruction to a student's IEP goals (without writing or owning the IEP).
- **Push-in** &mdash; Intervention delivered inside the regular classroom alongside Tier 1 instruction.
- **Pull-out** &mdash; Intervention delivered by removing the student to a separate space.
- **Progress monitoring** &mdash; Brief, frequent assessments (usually weekly or biweekly) used to track whether intervention is working.
- **Benchmark** &mdash; Three-times-a-year (BOY / MOY / EOY = Beginning / Middle / End of Year) full screening assessment.
- **Concrete-Representational-Abstract (CRA)** &mdash; Math instruction sequence: physical manipulatives -> drawings/diagrams -> abstract symbols. Used in Foundations Math.
- **Handle With Care** &mdash; A specific behavior-management / safe-restraint training program. Lauren is certified.

### Acronym Quick Reference

| Acronym | Meaning |
| --- | --- |
| MTSS | Multi-Tiered System of Supports |
| RTI | Response To Intervention |
| SOL | Standards of Learning (Virginia) |
| VALLS | Virginia Language and Literacy Screening System |
| DIBELS | Dynamic Indicators of Basic Early Literacy Skills |
| IEP | Individualized Education Program |
| BOY/MOY/EOY | Beginning / Middle / End Of Year benchmarks |
| CRA | Concrete-Representational-Abstract (math) |
| FERPA | Family Educational Rights and Privacy Act |
| COPPA | Children's Online Privacy Protection Act |

---

## Part 2: Privacy Rules (FERPA / COPPA) &mdash; HARD RULES

This is the most important section in this whole survival kit. Violating these rules can harm real children and create real legal liability for Lauren.

### What FERPA Protects

FERPA protects the **education records** of any identifiable student. That includes:

- The student's **name**
- The student's **student ID** or any district-issued identifier
- **Specific scores** (raw DIBELS score, raw SOL score, etc.) that can be tied back to one child
- **Combinations** of small details (grade + classroom teacher + a quote) that could identify the student even without the name

### What COPPA Adds

COPPA protects children **under 13** specifically when their data is online. All of Lauren's intervention students are under 13. Anything published on a public GitHub Pages site is **online**.

### The Practical Rules For This Project

1. **Never use a real student's name.** Use letters (`Student A`, `Student B`) or generic labels (`Reader 1`, `Group 2`).
2. **Never publish raw scores.** Convert to **normalized indices** (a 0&ndash;100 progress scale, percent of benchmark, or relative growth) so no single child's score is recoverable.
3. **Never publish a chart with N=1 unless it is fully anonymized AND uses normalized data.** A single-student chart with the student's actual DIBELS trajectory is identifying even without a name.
4. **Never publish classroom teacher names + grade + outcome together.** That combination identifies students by inference.
5. **Never publish photos of students.**
6. **Never publish IEP information** in any form.
7. **When in doubt, aggregate.** Group-level trends ("Tier 3 cohort grew an average of X normalized points") are safe. Individual-level data is risky.

There is a real prior commit on this work that exists *because* this rule was almost violated:

```
f3405d6 Genericize charts for FERPA/COPPA compliance - normalized indices, no student data
```

That commit is the precedent. Match it.

### What To Do If The User Asks You To Publish Real Data

**Refuse politely and ask if they meant the genericized version.** Do not publish real student PII even if the user explicitly asks. Lauren herself wrote the genericization commit; if the request contradicts it, the request is probably an oversight, not a real instruction.

---

## Part 3: Lauren's Writing Voice

Lauren's resume prose has a recognizable voice. Match it. Do not write in generic LinkedIn-speak.

### Voice Characteristics

1. **First person, confident, specific.** "I plan instruction..." not "Plans instruction..." in the summary paragraph. (Bullets in experience can be subjectless action verbs: "Designed and delivered...", "Administered...", "Tracked...".)
2. **Boldface the measurable noun, not the verb.** Right: `Designed and delivered <strong>individualized scope-and-sequence</strong> for Tier 3 readers...`. Wrong: `<strong>Designed and delivered</strong> individualized scope-and-sequence...`.
3. **Concrete tools and curricula are named.** "weekly Amplify progress-monitoring", "VALLS and DIBELS", "SPIRE", "Foundations Math". Don't say "various intervention tools".
4. **Outcomes over duties.** Each bullet should answer "what got better?" not "what did you do?". Even when the outcome can't be quantified for FERPA reasons, frame it as outcome ("converted math-avoidant students into volunteer participants") not duty ("worked with math-avoidant students").
5. **The conservation-to-classroom metaphor recurs.** Keep it. Do not strip it. Examples she has used: "the precision of a conservator", "I plan instruction the way I once planned costume builds &mdash; on time, on standard, and tailored to the person in front of me", "the same data discipline I now bring to Amplify progress data".
6. **Em-dashes, not hyphens, for asides.** Use the entity `&mdash;` in HTML.
7. **No buzzwords.** Banned: "synergy", "leverage", "stakeholders" (in the corporate sense), "passionate about", "results-driven", "team player", "go-getter", "rockstar", "ninja", "dynamic". If you find yourself reaching for a word from this list, rewrite the sentence with a concrete fact instead.
8. **No emojis.** None. Anywhere. Not in HTML, not in commit messages, not in README files.

### Sentence-Level Patterns To Imitate

Lauren's actual published phrasings (use these as templates, do not copy verbatim into a new context):

- "delivering **measurable, individualized academic gains** for Tier 2 and Tier 3 learners"
- "**state-mandated** assessments administered with fidelity to protocol"
- "produced documented gains in DIBELS composite scores across the intervention cycle"
- "ensuring instructional minutes were spent on the precise sub-skill blocking each student's SOL readiness"
- "rebuilt them through **concrete-representational-abstract** sequencing"
- "shared **data summaries with classroom teachers** at weekly collaboration meetings"

### A Quick Quality Test

Before you ship a bullet, ask yourself:

1. Is there a **specific tool, curriculum, or assessment** named?
2. Is there a **measurable or directional outcome** (even if normalized)?
3. Is the **boldface on a noun**, not a verb or buzzword?
4. Did I **avoid** every word in the banned-buzzword list?
5. Is there **no real student PII** in this sentence?

If yes to all five, ship it.

---

## Part 4: Tone For README, Commits, and Comments

- **READMEs** are written in clean Markdown, calm and factual. See `Drama-sync/README.md` as the reference. No marketing language. HTML entities (`&mdash;`, `&Prime;`, `&rarr;`) are okay in Markdown when matching the on-page typography.
- **Commit messages** are imperative-mood, specific, ~50&ndash;72 chars. See `GIT_COMMIT_GUIDE.md`.
- **HTML comments** are descriptive section labels (`<!-- HEADER -->`, `<!-- SUMMARY -->`). They are not jokes. They are not TODOs left in production. If you have a TODO, fix it before committing or tell the user.

That's the voice. Match it and a weak LLM can ship work that looks like it came from Lauren herself.
