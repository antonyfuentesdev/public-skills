# General resume & LinkedIn best practices (`[Generic best practice]`)

Well-established resume, LinkedIn, and job-search practices that complement the core audit-backed rules in [checklist.md](checklist.md). Examples lean toward engineers; for sales, accounting and finance, customer support, and other roles see [role-families.md](role-families.md).

> **Precedence rule:** Every item in this file is a `[Generic best practice]`. Where a general practice could conflict with a core rule (such as page length or skill counts), **the core rule remains primary** and the nuance is noted explicitly. No unverified statistics are cited here.

---

## 1. Tailoring per job posting & master CV strategy

- **Maintain a Master CV alongside targeted versions** `[Generic best practice]`: Keep one private, comprehensive "master" document with every project, metric, and technical decision you have ever made. When applying, copy and trim it into a focused version for the posting—complementing the core recommendation to keep ~3 role-targeted CV versions ready.
- **Mirror exact job-posting terminology (truthfully)** `[Generic best practice]`: If a posting asks for `PostgreSQL` and `REST APIs` and you wrote `Postgres` and `web endpoints`, use the exact phrasing from the posting where it truthfully describes your work. **Nuance with core rule:** Keep the 10–15 defendable technologies guideline as primary; never stuff keywords you cannot defend in an interview.
- **Reorder bullets and skills per posting** `[Generic best practice]`: Within each role, move the 1–2 bullets most relevant to the target posting to the top of that role so a skimming recruiter sees the strongest match in the top third of page 1.

---

## 2. ATS-friendly formatting & parseability

- **Use a single-column layout** `[Generic best practice]`: Multi-column layouts, sidebars, and text boxes frequently scramble reading order when parsed by Applicant Tracking Systems (ATS).
- **Use standard section headings** `[Generic best practice]`: Stick to conventional headings (`Experience`, `Skills`, `Education`, `Projects`) rather than creative labels (`My Journey`, `Toolbox`) so both ATS parsers and hurried humans locate sections immediately.
- **Avoid tables, graphics, icons, and text inside images** `[Generic best practice]`: Do not place contact details, dates, or skills inside tables, SVG icons, or embedded images—parsers often drop or merge them. Keep essential contact info in the main document body rather than a Word/PDF header or footer.
- **Choose PDF by default; DOCX when requested** `[Generic best practice]`: Export a **text-selectable PDF** (generated from Google Docs, Word, LaTeX, or HTML—never a scanned image) to preserve layout across machines. Send `.docx` only if an application portal or agency recruiter explicitly asks for it.
- **Use a clean, searchable filename** `[Generic best practice]`: Name files clearly, e.g. `FirstName-LastName-Backend-Engineer.pdf`, avoiding generic names like `CV_final_v3.pdf` or `Resume.pdf`.
- **Run a plain-text parseability check** `[Generic best practice]`: Select all text in your exported PDF (`Ctrl+A` / `Cmd+A`), copy, and paste it into a plain-text editor. Verify that every section reads in the right order, contact info and dates appear intact, and no words are split or garbled.

---

## 3. Bullet-writing frameworks & quantifying without exact numbers

These frameworks complement the core bullet formula (*qué hizo + resultado medible*):

- **Action Verb + Scope + Result** `[Generic best practice]`: Start every bullet with a concrete action verb, state the technical/business scope, and end with the outcome (e.g., *"Architected idempotent webhook ingestion for 40+ merchant integrations, eliminating duplicate billing retries"*).
- **Google's XYZ formula** `[Generic best practice]` *(attributed to former Google SVP of People Operations Laszlo Bock)*: *"Accomplished [X] as measured by [Y], by doing [Z]."* Keeps the impact front and center.
- **STAR for drafting and interview stories** `[Generic best practice]`: Use **Situation, Task, Action, Result** to flesh out the 3–5 interview achievement stories, then compress Action + Result into 1–2 lines for the CV bullet.
- **Use strong, concrete verbs** `[Generic best practice]`: Replace weak duty openers (`Responsible for`, `Helped with`, `Worked on`, `Assisted`) with specific verbs: engineering (`Build`, `Design`, `Migrate`, `Reduce`, `Automate`, `Lead`, `Mentor`, `Debug`, `Cut`), sales (`Close`, `Prospect`, `Negotiate`, `Expand`), accounting (`Reconcile`, `Close`, `Audit`, `Forecast`), support (`Resolve`, `Escalate`, `Coach`, `Retain`).
- **Implied first person, no subject** `[Generic best practice]`: Drop `I`, `my`, and `me` from every CV bullet, and never write third person. Start with the action verb. The full rule, Spanish forms, and sources are in [checklist.md](checklist.md#structural--profile-formatting-rules).
- **Match the tense to the role** `[Generic best practice]`: Current role in the present tense for every bullet, ended roles in the past tense (the verbs above are shown in the present). Rule and examples live in [checklist.md](checklist.md#structural--profile-formatting-rules).
- **How to quantify honestly when exact numbers aren't available** `[Generic best practice]`: If you no longer have access to internal dashboards, never fabricate a percentage. Instead use honest, defensible proxies:
  - **Approximate ranges:** *"~200–300 daily active stores"*, *"10+ microservices."*
  - **Scale and scope:** team size, number of endpoints/repos/clients, data volume, user count.
  - **Frequency and cadence:** *"cut weekly manual reconciliation from ~4 hours to an automated daily job."*
  - **Before/after states:** *"replaced manual Friday deployments with automated CI/CD pipelines and rollback checks."*

---

## 4. Target-market positioning: US remote roles and local markets (all role families)

- **Match the CV to the target market** `[Generic best practice]`: Ask where the job is (the candidate's own country, another country, or remote, and for companies in which country). For local markets, follow that market's language and conventions as the candidate confirms them. The US-specific points below apply when the target is the US or a US-based remote role.
- **Add an availability line when you target US remote work** `[Generic best practice]`: US remote hiring managers care about real-time collaboration hours. Keep the location line to city and country, and add one separate line under the contact lines, e.g. `Open to remote · UTC-6, overlaps US Central/Eastern hours` or `Open to remote · UTC-5, overlaps US Eastern hours`. Use the time zone and hours the candidate gives you, claim only the overlap that follows from them, and never invent hours. Leave the line out for local or non-US targets.
- **State English proficiency clearly and honestly** `[Generic best practice]`: Use recognizable labels (`English: Fluent (C1)` or `Professional Working Proficiency`) rather than vague or self-diminishing labels. If your entire CV is in clean English and you interview fluently in English, keep the language line concise and accurate.
- **Clarify remote engagement / work-authorization model when helpful** `[Generic best practice]`: If applying from another country to US companies, or to companies in any other country, be transparent when asked (or in a brief note/header if appropriate) about contractor/B2B or Employer-of-Record (EOR) readiness, and never imply work authorization in that country that you do not hold.
- **Use US date and number conventions** `[Generic best practice]`: On English CVs for US roles (for other markets, use the conventions of that market as the candidate confirms), format dates as `Mar 2022 – Present` (not `03/2022` or `Actualidad`), use a **period for decimals** (`35.5%`, `99.9%`) and a **comma for thousands** (`10,000`), not Spanish `35,5%` / `10.000`.
- **US personal-data norms** `[Generic best practice]`: Omit photo, national ID, date of birth/age, marital status, and full street address on US CVs (reinforces the core rule in [checklist.md](checklist.md)). For local markets, follow that market's conventions as the candidate confirms them.

---

## 5. Non-linear career situations

- **Career gaps** `[Generic best practice]`: For gaps longer than ~6 months, add a brief, neutral one-line label if helpful (e.g., `Career Sabbatical / Independent Study`, `Caregiving Leave`) and highlight any courses, open-source work, or side projects completed—do not apologize or over-explain.
- **Career changers** `[Generic best practice]`: Connect prior industry experience (finance, healthcare, operations, education) directly to software roles in those verticals—pairing with the market finding that 62% of postings come from non-software/non-consultancy industries. Lead with technical projects and transferable business context.
- **Juniors & bootcamp graduates** `[Generic best practice]`:
  - **Length nuance with core rule:** The primary ceiling is max 2 pages; for candidates with under ~5 years of experience or recent graduates, **1 page** is generally stronger than stretching thin content onto 2 pages.
  - **Section order nuance:** If you lack professional engineering experience, place `Projects` and `Education` near the top; once you have professional roles, put `Experience` first.
  - Treat capstone/side projects like engineering work: state architecture, stack, tests, and live deployment links.
- **Freelancers & contractors** `[Generic best practice]`: Group multiple short client projects under a single umbrella heading (e.g., `Independent Backend Consultant · Self-Employed, Jan 2021 – Dec 2023`) with 3–5 quantified client-outcome bullets instead of cluttering the timeline with 6 tiny stints.
- **Multiple short stints** `[Generic best practice]`: If short tenures resulted from fixed-term contracts, layoffs, or startup closures, add a concise parenthetical tag (e.g., `(Contract)`, `(Company acquired)`, `(Startup wound down)`) so reviewers do not assume unexplained attrition.

---

## 6. GitHub, portfolio & cross-platform hygiene (engineers and other technical roles)

*Sales, accounting, and support candidates skip the GitHub items: use LinkedIn recommendations, certifications, and awards instead (see [role-families.md](role-families.md)). The cross-platform consistency point applies to everyone.*

- **Curate your pinned GitHub repositories** `[Generic best practice]`: Pin 4–6 repositories that match your target specialty (including any 2–3 week side project built to compensate for proprietary work code). Unpin tutorial forks, empty repos, or unrelated experiments.
- **Write scannable READMEs** `[Generic best practice]`: Each pinned repo should have a clear README covering: (1) problem solved, (2) architecture overview or diagram, (3) tech stack, (4) how to run/test locally, and (5) screenshots, demo GIF, or a working live URL.
- **Keep a lightweight personal site (optional)** `[Generic best practice]`: Useful if you publish technical case studies, architecture write-ups, or talk slides that do not fit neatly in a GitHub repo. Keep it fast, clean, and linked from both CV and LinkedIn.
- **Maintain cross-platform consistency** `[Generic best practice]`: Ensure your name, primary specialty, employment dates, company names, and core technologies match across your CV, LinkedIn, and GitHub profile bio—supporting the primary LinkedIn alignment check when hiring managers click through.

---

## 7. LinkedIn extras (recruiter search & profile polish)

These complement the core LinkedIn alignment rule and the adapted LinkedIn guide in [checklist.md](checklist.md#5-linkedin-profile-adaptation-guide):

- **Optimize for LinkedIn Recruiter search** `[Generic best practice]`: Recruiters filter by headline keywords, current/past titles, location, and Skills. Include your primary role title and top defendable technologies in your Headline and Skills section without violating the primary-specialty focus.
- **About uses `I`; Headline and Experience keep resume style** `[Generic best practice]`: Write About in natural first person with `I`, as LinkedIn's Talent Blog recommends (see the About section in [checklist.md](checklist.md#5-linkedin-profile-adaptation-guide)). Keep the Headline and Experience entries in implied first person, like the CV.
- **Configure `Open to Work` deliberately** `[Generic best practice]`: Use the **"Recruiters only"** setting if you are currently employed and want discreet inbound reach; reserve the public green `#OpenToWork` frame for when you want your broader network to see you are actively searching. Specify target titles and remote work preferences accurately.
- **Claim a clean custom LinkedIn URL** `[Generic best practice]`: Edit your public profile URL to `linkedin.com/in/firstname-lastname` (removing random trailing numbers) before pasting it into your CV header.
- **Add a simple, relevant banner image** `[Generic best practice]`: Replace the default gray banner with a clean, minimal graphic (or subtle specialty/stack tagline) that looks polished without visual clutter.
- **Curate the `Featured` section** `[Generic best practice]`: Pin 2–4 high-signal items—your best GitHub repo, live demo, technical article, talk recording, or case study.
- **Request 2–3 specific written recommendations** `[Generic best practice]`: Ask a former manager, tech lead, or senior peer to mention a concrete project, technical decision, or collaboration outcome rather than generic praise.
- **Show light, authentic role-relevant activity** `[Generic best practice]`: Occasional concise posts or thoughtful comments about problems you solved (engineering trade-offs and AI workflows for engineers; deals, closes, or customer cases for other roles, with confidential details removed) reinforce credibility when a hiring manager inspects your profile.
- **Creator Mode caveat** `[Generic best practice]`: LinkedIn retired the standalone Creator Mode toggle in 2024 and moved creator tools and the primary `Follow` vs. `Connect` button into standard profile settings. For active job seekers, keeping **`Connect`** (rather than `Follow`) as the primary button generally reduces friction for recruiters and hiring managers reaching out.
- **Complete the `Contact Info` section** `[Generic best practice]`: Add your professional email, personal site/portfolio, and GitHub URL if you are an engineer, so recruiters can reach you without hitting InMail limits.

---

## 8. Cover letters, short application notes & referrals

- **Prefer a short application note when optional** `[Generic best practice]`: Unless a company explicitly requires a formal cover letter, a 3–5 sentence note in the application box or recruiter message outperforms a long generic letter: (1) target role + why this company/domain, (2) 1–2 relevant quantified achievements, (3) core stack + time-zone fit.
- **Use normal first person** `[Generic best practice]`: Cover letters, application notes, and outreach messages use ordinary first person with `I` (`I led the checkout migration at…`), not implied first person and not third person.
- **Make referrals effortless to forward** `[Generic best practice]`: When asking a contact for a referral, send the exact job link, a 3-sentence forwardable blurb highlighting your closest matching experience, and your tailored CV—never a vague *"can you refer me?"*

---

## 9. Final pre-send QA checklist

Run this pass before exporting and submitting any CV `[Generic best practice]`:

- [ ] **Spelling & grammar:** Zero typos in prose or technology names (`JavaScript`, `PostgreSQL`, `TypeScript`, `Kubernetes`). `[Generic best practice]`
- [ ] **Consistent verb tense:** Every bullet in the current role in the present tense (ongoing duties and finished wins alike); past tense for all completed roles; no mixing inside one role. `[Generic best practice]`
- [ ] **Grammatical person:** Summary and bullets in implied first person (no `I`/`my`/`me`, no third person). If you are also sending a LinkedIn update, About is in natural first person with `I`. `[Generic best practice]`
- [ ] **One language, credentials in the CV's language:** No second line in another language under a degree, title, or company; no `·` left behind where a date was deleted. `[Generic best practice]`
- [ ] **Consistent dates & formatting:** Identical date format (`Mar 2022 – Nov 2022`), bullet style, spacing, and alignment throughout. `[Generic best practice]`
- [ ] **Clickable links verified:** Test every link in the exported PDF (LinkedIn, GitHub, email `mailto:`, portfolio, talks, demos). `[Generic best practice]`
- [ ] **File & parseability verified:** Clean filename, opens cleanly on another viewer/device, and passes the plain-text copy-paste check. `[Generic best practice]`
- [ ] **Second-pass review:** Reviewed by a trusted peer/mentor or through a structured AI critique pass (checking clarity, specificity, and alignment with the target posting). `[Generic best practice]`

---

## 10. Ethical AI use when polishing

- **Never fabricate experience, tools, or metrics** `[Generic best practice]`: Every technology, scope claim, and number added during an AI-assisted rewrite must be 100% truthful and defensible in a live technical or behavioral interview.
- **Scrub generic AI-slop phrasing** `[Generic best practice]`: Remove inflated buzzwords (*"spearheaded transformative, cutting-edge solutions"*, *"leveraged synergies"*, *"passionate results-driven innovator"*) that make a resume read like mass-generated spam—reinforcing the market reality that AI now floods hiring managers with thousands of generic resumes.
- **Verify every edited bullet against reality** `[Generic best practice]`: Treat AI drafts as starting suggestions; the candidate must read every final bullet aloud and confirm they can explain the architecture, trade-offs, and exact numbers behind it.
