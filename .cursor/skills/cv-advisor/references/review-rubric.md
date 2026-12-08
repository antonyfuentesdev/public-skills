# CV & LinkedIn review rubric and output template

Use this rubric and output template when auditing a candidate's CV and/or LinkedIn profile. Respond in the user's language (English or Spanish), keeping all findings concrete and citing only verified data from [market-data.md](market-data.md) (software track only; for other role families say once that you have no verified market data and cite none). Pick the role family first and read [role-families.md](role-families.md): rows 3, 5, and 6 below flex by family, and the other rows apply to everyone.

---

## 1. Scoring rubric (6-step checklist)

Rate each item from the canonical 6-step checklist in [SKILL.md](../SKILL.md#the-6-step-cv-review-checklist) (*"Revise su CV en 6 pasos"*) as **Pass**, **Needs Work**, or **Missing**:

| # | Dimension | Pass | Needs Work | Missing |
| --- | --- | --- | --- | --- |
| 1 | **One specialty** (*Una especialidad*) | Single clear title and framing matching one target role + company type. | Mostly aligned, but mixes secondary roles or vague phrasing. | Multi-role soup (`Full Stack \| Data \| Cloud \| Ninja`) or no clear target. |
| 2 | **Measurable results** (*Resultados medibles*) | Most/all experience bullets follow **what you did + measurable result** with real numbers. | Some bullets have numbers, but several remain task/duty descriptions. | Zero or almost zero numbers; reads like a job description. |
| 3 | **AI & tools by name & result** (*IA con nombre y resultado*) | Names specific AI tools (Level 1) and/or AI systems (Level 2) with verification/guardrails and measurable outcome. Other families: names the work systems (CRM, ERP, ticketing) with a result; AI only if really used. | Mentions AI or tools vaguely ("modern tools", "AI-assisted") without name, verification, or result. | No mention of AI tools or projects despite using them (other families: no named tools at all). |
| 4 | **Length & defendable stack** (*2 páginas; 10–15 tecnologías*) | Max 2 pages; 10–15 defendable technologies (other families: only the tools and credentials the target role asks for) spelled exactly as recruiters search; high-demand skills first; no filler. | 2 pages, but stack is bloated (>15), misaligned, has minor typos, or includes filler. | 3+ pages, 25+ technologies, misspelled tech names, or Office/OS filler on a software CV. |
| 5 | **Verifiable evidence** (*Evidencia verificable*) | Working links to GitHub, talks, articles, or a case study (or a solid side project). Other families: complete LinkedIn with written recommendations, certifications with name and year, references ready when asked. | Link exists but is empty, outdated, or uncurated (other families: LinkedIn thin or no recommendations). | No GitHub, portfolio, talks, articles, or case study (other families: no LinkedIn, certifications, or recommendations to check). |
| 6 | **Seniority signals** (*Decisiones, alcance y producción*) | Shows technical decisions with trade-offs, system scope, production reliability/ownership, and mentoring/leadership (other families: scope of accounts, team, budget, or volume; process changes owned; people trained). | Implies seniority via title or years only, with sparse scope/decision detail. | Pure task execution with zero decisions, scope, production impact, or mentoring (flag especially for 5+ yr roles). |

---

## 2. Structural, profile & LinkedIn audit checklist

Mark each item **OK** or **Fix** during the review. Full rules, examples, and cultural norms live in [checklist.md](checklist.md#structural--profile-formatting-rules) and [checklist.md](checklist.md#5-linkedin-profile-adaptation-guide).

### Structure (*La estructura*)
- [ ] **Language & length:** One language per CV (no Spanglish, no second line in another language under a degree, title, or company). 100% English for US or other English-speaking targets, with degrees written as their English equivalent; for local markets in another language, the language the candidate confirms. ≤ 2 pages.
- [ ] **Personal data:** City, timezone, professional email (`[Inferred from sample CV]`), working LinkedIn URL only (no photo, national ID, age, marital status, nationality, street address; phone omitted by default unless the candidate asks for it or a portal requires it).
- [ ] **Section order, roles & person:** Work experience before education (when appropriate for the viewer); 2 role-specific, non-duplicated bullets per role; one consistent date format; every bullet in the current role in the present tense and ended roles in the past tense; summary and bullets in implied first person (no `I`/`my`/`me`, no third person); no education or certification line with a dangling `·` where a date is missing.
- [ ] **Stack, soft skills & filler:** 10–15 exact-spelled technologies (no Office/OS filler on software CVs, no skill bars `[Generic best practice]`; other families list the role's tools and credentials, Excel included when the role needs it); no standalone soft-skills list; references, high school, old/irrelevant courses, hobbies, and generic objective paragraph (`[Inferred from sample CV]`) removed.

### Profile (*El perfil*)
- [ ] **Focused title & stack order:** Single role title + core stack; market-demanded skills first (cloud, CI/CD, APIs, testing).
- [ ] **Seniority & evidence:** Decisions with trade-offs, scope, production ownership/rollbacks, mentoring; working GitHub, talks, articles, or case study.
- [ ] **Domain & delivery detail:** Business/industry context surfaced explicitly; concrete test types, CI pipeline work, and regression/incident metrics.

### LinkedIn alignment (when LinkedIn is provided)
- [ ] **Specialty & timeline alignment** `[Core rule]`: Matches the CV's primary specialty and timeline (no red flags on click-through).
- [ ] **Headline & About** `[Adapted from core rules]`: Focused specialty + core stack in resume style (no `I`, no third person); About is natural first person with `I` and leads with domain, quantified proof, AI usage, and evidence links.
- [ ] **Experience, Skills & Featured** `[Adapted from core rules]`: Quantified achievements with seniority/AI/domain context; exact recruiter spellings with top area skills pinned; verifiable evidence featured.

### Optional complementary checks (`[Generic best practice]` — see [general-best-practices.md](general-best-practices.md))
- [ ] **ATS & parseability** `[Generic best practice]`: Single column, standard headings, no tables/graphics/text-in-images, text-selectable PDF, clean filename, passes plain-text copy-paste check.
- [ ] **Target-market positioning** `[Generic best practice]`: for US remote targets, one availability line built from the candidate's own time zone and hours (`Open to remote · UTC-6, overlaps US Central/Eastern hours`); clear English level, US date/number formats (`35.5%`, `10,000`), contractor/EOR clarity when relevant; for local markets, that market's language and conventions as the candidate confirms.
- [ ] **GitHub & portfolio hygiene (engineers)** `[Generic best practice]`: 4–6 relevant pinned repos with scannable READMEs/demos; consistent titles/dates across CV, LinkedIn, and GitHub.
- [ ] **LinkedIn recruiter-search extras** `[Generic best practice]`: Custom URL, `Open to Work` (recruiters-only if employed), banner, 2–3 specific recommendations, `Connect` as primary button, Contact Info filled.
- [ ] **Final pre-send QA & ethical AI check** `[Generic best practice]`: Consistent verb tense (present for current role, past for prior roles), grammatical person (implied first person on the CV; LinkedIn About with `I`), all links click-tested, zero fabricated metrics or AI-slop phrasing.

---

## 3. Agent output template

Fill in this template for every full one-shot CV review (omit the LinkedIn section only if the user did not share a LinkedIn profile, and instead add a short reminder to align it). End the report with **at most 1–2** highest-leverage questions (never a 5+ question list) and cite **at most 1** profile-relevant market statistic on the first reply (all canonical audit rates stay in [checklist.md](checklist.md#2-the-5-frequent-errors--detection--fix-playbook) and [market-data.md](market-data.md)):

```markdown
# CV Review: {Candidate Name / Target Role}

**Target:** {Specialty} · {Target Company Type & Industry}
**Overall verdict:** {1–2 direct sentences on readiness and biggest lever to improve}

## 1. 6-Step Checklist Scorecard
| # | Step | Status | Key Finding |
| --- | --- | --- | --- |
| 1 | One specialty | {Pass / Needs Work / Missing} | {Specific finding} |
| 2 | Measurable results | {Pass / Needs Work / Missing} | {Count of bullets with numbers vs. total} |
| 3 | AI & tools (name + result) | {Pass / Needs Work / Missing} | {Level 1 / Level 2 present or missing; other families: tools named or not} |
| 4 | Length & stack (≤2p, 10–15 techs) | {Pass / Needs Work / Missing} | {Page count, tech count, typos found} |
| 5 | Verifiable evidence | {Pass / Needs Work / Missing} | {GitHub / talks / articles / case study status; other families: LinkedIn, recommendations, certifications} |
| 6 | Seniority signals | {Pass / Needs Work / Missing} | {Decisions, trade-offs, scope, production, mentoring} |

## 2. Market-Fit Calibration
*(Cite at most 1 profile-relevant statistic from market-data.md on the first reply; do not dump multiple market rates.)*
- **Specialty & demand:** {How target role aligns with US market demand (when the target is the US or a US-based remote role)—backend vs. frontend, Data/DevOps/Architecture, Product Engineer angle. For other markets, no statistic: calibrate on the target postings.}
- **Top-skill alignment:** {Comparison against JobGlance top-4 skills for this area; highlight gaps or buried strengths.}
- **Company-type fit:** {Tailoring for startup vs. IT consultancy vs. large enterprise vs. older company.}
- **Industry leverage:** {Domain experience to highlight for non-software/non-consultancy employers.}
*(Other role families: replace this whole section with one line, "No verified US market data for this role family; calibrated on the target posting and standard resume practice," and cite no statistic.)*

## 3. 5 Frequent Errors Audit
*(Audit criteria and canonical 43-CV rates live in checklist.md §2; report Detected / Clear without dumping all audit percentages.)*
- **Tasks vs. achievements:** {Detected / Clear — specifics}
- **Verifiable evidence:** {Detected / Clear — specifics}
- **Misspelled technologies:** {Detected / Clear — exact typos found}
- **Length & tech bloat:** {Detected / Clear — pages + tech count}
- **Lack of focus:** {Detected / Clear — current title vs. recommended title}
- **AI visibility gap:** {Detected / Clear}
- **Grammatical person** *(not an audit-rate error)*: {OK / Fix — third person or explicit I/my/me on the CV; LinkedIn About not in first person}

## 4. Structural & Profile Fixes
### Structure
- {Concrete fix 1: personal data, language, date format, empty roles, filler, soft skills list, section order}
### Profile
- {Concrete fix 1: title, stack order, seniority signals, business context, testing detail}

## 5. Bullet Rewrites (Before → After)
> Use `[brackets]` anywhere a real metric is missing—never invent numbers.

1. **Before:** "{Original bullet}"
   **After:** "{Rewritten bullet: what you did + measurable result / tool + verification + outcome}"
   **Ask candidate:** {Specific question to replace any `[bracketed]` metric}

2. **Before:** "{Original bullet}"
   **After:** "{Rewritten bullet}"

*(Include 3–6 highest-impact rewrites, including at least one AI-tool bullet and one testing/production/seniority bullet where applicable.)*

## 6. LinkedIn Alignment
*(If profile provided, audit Headline, About, Experience, Skills, Featured; otherwise give a concrete alignment checklist.)*
- **Direct alignment check** `[Core rule]`: {Does LinkedIn match the CV's primary specialty and timeline?}
- **Suggested Headline** `[Adapted from core rules]`: `{Specialty} · {Core Stack}`
- **Key LinkedIn updates** `[Adapted from core rules]`: {Bullets}

## 7. Pre-Application & Interview Readiness
- **Ready / Missing:** {Verifiable evidence (or 2–3 week side project if work code is private), AI project + how output was verified, tailored CV versions (~3), aligned LinkedIn.}
- **Interview prep focus:** {3–5 quantified achievement stories, system design (interviews in English for US and other English-speaking roles), explaining the business behind every project.}

## 8. Prioritized Action Plan (Top 3–5 Moves)
1. {Highest-impact fix}
2. {Second-highest-impact fix}
3. {Third-highest-impact fix}

## 9. Optional Complementary Notes (`[Generic best practice]`)
*(Include only items relevant to this candidate—ATS/parseability, target-market positioning (US-remote availability line, local-market conventions), non-linear career framing, GitHub README hygiene, LinkedIn recruiter-search extras, short application note/referral tips, or final pre-send QA. Keep every item labeled `[Generic best practice]`.)*
- {Optional item} `[Generic best practice]`

## 10. Optional Elicitation Next Steps / Before-vs.-After Score (Mode B) (`[Elicitation technique]` `[Generic best practice]`)
*(When running Mode B end-to-end: list the first 1–2 gap-targeted questions from [elicitation-interview.md](elicitation-interview.md) to begin surfacing missing metrics, unnamed AI tools, or forgotten tech; after enriching the CV, include a compact Before → After 6-Step Checklist comparison.)*
```

---

## 4. Calibration notes & ready-to-use draft templates (`[Generic best practice]`)

### Seniority & edge-case rubric calibration (`[Generic best practice]`)
- **10+ year roles (15-year engineers)** `[Generic best practice]`: To fit cleanly on max 2 pages, roles older than ~10 years may be grouped under a compact `Earlier Experience` list (`Title — Company, YYYY–YYYY`, 0–1 line) as a documented nuance under the 2-bullets-per-role rule.
- **10–15 technology guideline** `[Generic best practice]`: Apply 10–15 as a ceiling for the `Skills` section (prioritizing JobGlance top-4 + target posting stack); older/secondary tools may remain inside historical role bullets. For juniors, **6–9 defendable technologies is a `Pass`**—never pad to reach 10.
- **Step 6 (`Seniority signals`) for juniors (<2 yrs)** `[Generic best practice]`: Evaluate **engineering ownership signals** (technical trade-offs in projects, automated testing/live deployment, customer/domain empathy from prior work) rather than mentoring or multi-team leadership.
- **Step 3 (`AI usage`) when workplace AI is prohibited** `[Generic best practice]`: Score `Missing`, never fabricate, and recommend using Claude Code or Cursor with automated tests on the **2–3 week side project** to close both Step 3 (AI) and Step 5 (verifiable evidence) together.

### Mode B before and after scorecard template (`[Generic best practice]`)
```markdown
| # | 6-Step Checklist Item | Before | After | What Changed |
| --- | --- | --- | --- | --- |
| 1 | One specialty | {Status} | {Status} | {Change} |
| 2 | Measurable results | {Status} | {Status} | {Change} |
| 3 | AI usage (name + result) | {Status} | {Status} | {Change} |
| 4 | Length & stack (≤2p, ≤10–15 Skills) | {Status} | {Status} | {Change} |
| 5 | Verifiable evidence | {Status} | {Status} | {Change} |
| 6 | Seniority / ownership signals | {Status} | {Status} | {Change} |
```

### ATS-friendly CV draft skeleton (`[Generic best practice]`)
*(Single-column, plain text/Markdown ready to paste into Docs/Word/LaTeX. For juniors with no formal engineering roles, place `Projects` above `Experience` and keep to 1 page.)*
```markdown
# {Full Name}
**{Single Target Title · Core Stack}**
{City, Country} · {email} · {linkedin.com/in/handle} · {github.com/handle (engineers; drop if none)}
{Open to remote · UTC-X, overlaps US ... hours — US remote targets only, from the candidate's own time zone and hours}

## Summary *(optional; only if it carries concrete proof)*
{Implied first person, no I/my/me, no third person: specialty + domain + quantified proof + AI workflow}

## Skills
- **Core:** {Top market-demanded technologies for target role, exact recruiter spelling, up to 10–15 total}
- **Cloud / DevOps / Testing / AI:** {Defendable tools only}
*(Other families: group the role's tools and credentials, e.g., `CRM & Sales Tools`, `ERP & Reporting`, `Support Platforms`.)*

## Experience
### {Role Title} — {Company} ({Industry/Domain}) | {Mon YYYY – Present}
- {Action verb in implied first person, no subject (present tense in the current role) + what you did + measurable result / business context}
- {AI tool named + what you did + verification/guardrails + measurable result}
- {Seniority signal: decision with trade-offs, production ownership, or mentoring}

### Earlier Experience *(optional, for roles >10 years old)*
- {Title} — {Company} | {YYYY – YYYY}

## Projects *(lead here for juniors, or include 2–3 week side project if work code is private)*
### {Project Name} | {Live URL} · {GitHub URL}
- {Problem solved, architecture/stack, tests/AI verification, and observable/quantified proof}

## Education & Languages
- **{Degree / Bootcamp, in the CV's language: English equivalent on an English CV}** — {Institution} | {YYYY – YYYY, or omit the date and the separator}
- **Languages:** {Spanish (Native) · English (Level)}
```

### Ready-to-paste LinkedIn draft block (`[Generic best practice]`)
```markdown
- **Headline** `[Adapted from core rules]`: `{Primary Specialty} · {2–4 Core Technologies or Segment}`
- **About** `[Adapted from core rules]`: {3–5 plain sentences in natural first person with I: specialty + domain context + 2–3 quantified results + AI tool usage/verification + verifiable evidence link}
- **Experience** `[Adapted from core rules]`: {Consistent titles/companies/dates matching CV, with implied-first-person achievement bullets (action verb, no subject, same tense rule as the CV)}
- **Skills (top pinned, exact spelling)** `[Adapted from core rules]`: {Up to 10–15 defendable skills}
- **Featured** `[Adapted from core rules]` `[Generic best practice]`: {Pinned GitHub repos, live demo, talk, article, or case study; other families: certifications, awards, work sample, recommendations}
```
