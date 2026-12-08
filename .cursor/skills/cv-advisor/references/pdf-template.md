# Evidence-based PDF resume template (`[Generic best practice]`)

Guidance for turning a verified Candidate Fact Sheet into a polished, ATS-parseable 1 to 2 page PDF resume using [templates/resume-template.html](../templates/resume-template.html).

> **Files in `templates/`:**
> - [templates/resume-template.html](../templates/resume-template.html) — editable single-column HTML + CSS source with `{placeholder}` tokens and `OPTIONAL` / `REPEAT` block markers.
> - [templates/resume-template.pdf](../templates/resume-template.pdf) — rendered reference PDF showing all placeholder positions.
> - [templates/example-filled.pdf](../templates/example-filled.pdf) — rendered 2-page example built from fictional sample data (`Sofia Elena Vargas Mendoza`) demonstrating quantified bullets, named AI tooling with verification, 15 defendable skills, and clean `pdftotext` reading order.

---

## 1. Evidence behind the layout (`[Generic best practice]`)

Every formatting decision in `resume-template.html` is grounded in published eye-tracking studies, ATS vendor documentation, empirical resume-format studies, or widely adopted engineering templates:

| Formatting decision | Evidence | Source |
| --- | --- | --- |
| **Prominent name, bold role titles, clear section headers, F/E-pattern left scan** | Recruiters spend an average of **7.4 seconds** on an initial screen (up from 6 seconds in 2012). Top-performing resumes use simple layouts, bold job titles, clear section headers, clear fonts, and short bulleted accomplishments aligned to F-pattern and E-pattern scanning; cluttered multi-column layouts perform worst. | [Ladders Eye-Tracking Study (2018, PDF)](https://www.theladders.com/static/images/basicSite/pdfs/TheLadders-EyeTracking-StudyC2.pdf) · [Ladders summary](https://www.theladders.com/career-advice/why-do-recruiters-spend-only-7-4-seconds-on-resumes) |
| **Single-column layout; no tables, text boxes, sidebars, photos, icons, or skill bars** | ATS parsers frequently scramble reading order or drop fields inside tables, columns, text boxes, graphics, photos, or images. Keep file size under 2.5 MB and avoid letter-spaced words (`E X P E R I E N C E`). | [Greenhouse Support: Unsuccessful resume parse](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse) · [Workday Developers: Resume REST API](https://developer.workday.com/documentation/GUID-f07adb7f-630e-42a2-9de9-a39652e34ec5-enHYPHENus/ResumeRESTAPI) · [Virginia Tech Career Services: ATS-friendly resumes](https://career.vt.edu/resources/applicant-tracking-systems-ats-friendly-resumes/) |
| **Contact details in main body, never in PDF/Word header or footer** | ATS parsers often ignore document header and footer regions; name and contact lines belong at the top of the main body (`<main>`), with zero `@page` margin-box text. | [Greenhouse Support](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse) · [Workday Developers](https://developer.workday.com/documentation/GUID-f07adb7f-630e-42a2-9de9-a39652e34ec5-enHYPHENus/ResumeRESTAPI) · [Indeed Career Advice: ATS & AI resume scanners](https://www.indeed.com/career-advice/resumes-cover-letters/resume-ai) |
| **Selectable Unicode PDF text (never scanned/image PDF) + standard sans-serif font** | Parsers extract selectable text from PDF/DOCX/HTML and fail on image-only files. Standard clean fonts (`Inter`, `Liberation Sans`, `Helvetica Neue`, `Arial`) keep glyphs legible for humans and extractable for parsers. | [Lever Help: Understanding resume parsing](https://help.lever.co/hc/en-us/articles/20087345054749-Understanding-resume-parsing) · [Indeed Career Advice](https://www.indeed.com/career-advice/resumes-cover-letters/resume-ai) · [US Dept. of Labor VETS: Resume Essentials Guide (Feb 2026, PDF)](https://www.dol.gov/sites/dolgov/files/VETS/files/ResumeEssentials_PG_Interactive_Feb2026.pdf) |
| **Reverse-chronological format + standard section headings** | In Schullery, Ickes, & Schullery (2009), **71%** of employers preferred the standard chronological format. Berg & Smith (2020, *Journal of Business Strategies*, 45 business professionals and 21 interviews) found chronological resumes ranked significantly higher than functional resumes (*p* = 0.000328), with 14 of 16 interviewed reviewers reacting negatively to functional layout. In a 99-resume ATS benchmark (PMC 2025), chronological resumes averaged **88.06%** parse rate (combination **87.50%**) vs. **55.33%** for functional resumes. | [Schullery, Ickes, & Schullery (2009), *Business Communication Quarterly*](https://journals.sagepub.com/doi/10.1177/1080569909334015) · [Berg & Smith (2020), *Journal of Business Strategies*](https://doi.org/10.54155/jbs.37.1.55-80) · [PMC (2025): 99-resume ATS study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12645492/) |
| **1 to 2 pages (hard cap at 2)** | Ladders (2018, a vendor eye-tracking study) reported that engaged recruiters spend as much time on page 2 as page 1 when page 1 is compelling, while subsequent pages perform less strongly; the hard 2-page cap is also backed by the skill's 43-CV audit in [checklist.md](checklist.md). ResumeGo's 2018 simulation (482 hiring professionals, 7,712 picks) favored two-page resumes 2.3x overall (1.4x entry-level), though two-page versions carried ~2x the word count (700-850 vs. 350-500 words), meaning relevant detail drives the gain rather than padding. | [Ladders Eye-Tracking Study (2018)](https://www.theladders.com/static/images/basicSite/pdfs/TheLadders-EyeTracking-StudyC2.pdf) · [ResumeGo (2018): One or two page resumes](https://www.resumego.net/research/one-or-two-page-resumes/) · [Methodological review (dsyn.studio)](https://dsyn.studio/blog/one-or-two-page-resume-resumego-study) |
| **Single-column engineering structure (Harvard MCS + Jake's Resume conventions)** | Combines the restrained hierarchy, whitespace, and clear dividers of Harvard College's Mignone Center for Career Success template with the software-engineering section model (`Skills`, `Experience`, `Projects`, `Education`) popularized by Jake's Resume, rendered via self-contained HTML + CSS so any Linux box or agent can produce deterministic PDFs without a LaTeX toolchain. | [Harvard FAS Mignone Center for Career Success: Bullet Point Resume Template](https://careerservices.fas.harvard.edu/resources/bullet-point-resume-template/) · [Jake's Resume (`jakegut/resume`, MIT)](https://github.com/jakegut/resume) |

### Visual polish within ATS constraints (`[Generic best practice]`)
- **Typography & spacing:** `Inter` with standard sans-serif fallbacks (`Liberation Sans`, `Helvetica Neue`, `Arial`), `9.4pt` body at `1.42` line-height, `0.52in` / `0.58in` US Letter margins, `break-after: avoid` on section and entry headers, and `break-inside: avoid` on individual bullets so long roles can split cleanly across pages without orphaning headers.
- **Restrained color accent:** Deep slate-navy (`#0F2942`) for the name and section headers, muted steel-blue (`#1E4E79`) for the headline, company names, accent rules, links, and bullet markers, and dark charcoal (`#1F2937`) for body copy on a pure white background. No colored boxes, shading fills, or background graphics.
- **Plain-text reading order:** Every section places dates inline or on a dedicated left-aligned metadata subline (no two-column flex splits) so `pdftotext` never misclassifies right-aligned dates as a second column, even on short titles.

---

## 2. Where external research conflicts with skill rules (`[Core rule]` & `[Generic best practice]`)

When general resume advice conflicts with `cv-advisor` rules in [checklist.md](checklist.md) and [general-best-practices.md](general-best-practices.md), **follow the skill**:

1. **Phone number in header:** Indeed, Virginia Tech, and Workday examples include a phone number. **Skill rule wins (`[Core rule]`):** The default header omits phone numbers (keep city and country, the availability line for US remote targets, professional email, LinkedIn URL, and verifiable evidence links). `{phone}` exists in the template as an `OPTIONAL` block only when the candidate explicitly wants it or an employer portal requires it; drop it by default.
2. **Top summary / objective:** Ladders (2018) notes that top-performing resumes often include a brief overview at the top of page 1. **Skill rule wins (`[Inferred from sample CV]`):** Never include a generic buzzword objective paragraph. `{summary}` is `OPTIONAL`: keep it only when it delivers 2 to 3 concrete lines of specialty, business domain, quantified proof, and AI workflow; otherwise delete the section.
3. **1 page vs. 2 pages for juniors:** ResumeGo's 2018 simulation favored 2 pages even for entry-level roles (1.4x, confounded by 2x word count). **Skill rule wins:** Hard ceiling of **max 2 pages** (`[Core rule]`), and prefer **1 page** for candidates under ~5 years of experience (`[Generic best practice]`) rather than padding thin content.
4. **Section order (`Experience` vs. `Education`):** Student originals of Harvard MCS and Jake's Resume place `Education` first. **Skill rule wins (`[Core rule]` + `[Generic best practice]`):** Place `Skills` and `Experience` before `Education` for working professionals; move `Projects` (and `Education` if recent) above `Experience` only for juniors/career changers without formal engineering roles.
5. **Bullets vs. single-paragraph job descriptions:** Workday's REST API guidelines mention single-paragraph job descriptions, while Ladders eye-tracking and the skill (`[Core rule]`) require short, scannable, left-aligned accomplishment bullets (at least 2 role-specific bullets per role). **Skill + eye-tracking win:** Use standard `<ul><li>` bullets.
6. **Clickable links:** Virginia Tech cautions against hyperlinks/colored text; **Skill rule wins (`[Core rule]`):** Include clickable links to LinkedIn, GitHub, portfolio, talks, or case studies, and always display the visible URL text (e.g., `github.com/handle`, never `"Click here"` or icons) so plain-text extraction preserves every link.

---

## 3. Placeholder reference (`[Generic best practice]`)

Every placeholder in [templates/resume-template.html](../templates/resume-template.html) uses single-brace `{snake_case}` syntax. Map each token directly from the verified Candidate Fact Sheet (Section 5 of [elicitation-interview.md](elicitation-interview.md)).

| Section | Placeholder | Required / Optional | Notes & formatting |
| --- | --- | --- | --- |
| **Header** | `{name}` | Required | Candidate full name in Title Case. |
| **Header** | `{headline}` | Required | One focused target specialty + 2-3 core technologies or a segment (e.g., `Senior Backend Engineer · Node.js, TypeScript, AWS`; `Account Executive · SaaS · Mid-Market`). |
| **Header** | `{location}` | Required | City, Country only (e.g., `San José, Costa Rica`). The time zone goes in `{availability}`. |
| **Header** | `{availability}` | Optional (US remote targets only) | One line from the time zone and hours the candidate gave you (e.g., `Open to remote · UTC-6, overlaps US Central/Eastern hours`). Never invent hours. Drop `OPTIONAL: availability` for local or non-US targets. |
| **Header** | `{email}` | Required | Professional email address (also used in `mailto:{email}`). |
| **Header** | `{phone}` | Optional (omit by default) | Drop the `OPTIONAL: phone` block unless candidate requests it. |
| **Header** | `{linkedin_url}` | Required | Complete LinkedIn URL **without `https://`** (e.g., `linkedin.com/in/handle`); the template prepends `https://` in `href`. |
| **Header** | `{github_url}` | Optional (engineers) | Recommended verifiable evidence URL **without `https://`** (e.g., `github.com/handle`); drop `OPTIONAL: github_url` if none. |
| **Header** | `{portfolio_url}` | Optional | Personal site, talks, articles, case study, or (other families) a public work sample URL **without `https://`**; drop `OPTIONAL: portfolio_url` if none. |
| **Summary** | `{summary}` | Optional | 2-3 concrete lines in implied first person (no `I`/`my`/`me`, no third person), e.g. `Senior SDET with 10+ years building test automation…`. Specialty, domain, quantified proof, AI workflow. Drop `OPTIONAL: summary` if not needed; never write a generic objective. |
| **Skills** | `{skill_category}` | Required (repeatable) | Group label (e.g., `Core`, `Cloud & DevOps`, `Testing & AI`; other families `CRM & Sales Tools`, `ERP & Reporting`, `Support Platforms`). |
| **Skills** | `{skill_list}` | Required (repeatable) | Comma-separated exact recruiter-searchable spellings; keep total to 10-15 defendable technologies across all groups (6-9 is fine for juniors); other families list the role's tools and credentials, with Excel functions named. |
| **Experience** | `{role_title}` | Required (repeatable) | Full, non-abbreviated job title (e.g., `Senior Backend Engineer`, not `Sr. Eng.`). |
| **Experience** | `{company}` | Required (repeatable) | Employer name. |
| **Experience** | `{company_context}` | Optional (inside role) | Brief industry/domain label (e.g., `Fintech / Payments`, `Retail E-Commerce`); remove the parenthetical span if redundant. |
| **Experience** | `{role_dates}` | Required (repeatable) | One consistent date format across the entire resume (e.g., `Mar 2023 – Present` on English CVs for US roles; other markets follow their own conventions as the candidate confirms). |
| **Experience** | `{role_location}` | Optional (inside role) | E.g., `Remote (US Eastern overlap)` or `San José, Costa Rica`; drop `OPTIONAL: role_location` if omitted. |
| **Experience** | `{role_bullet}` | Required (repeatable) | 2-5 role-specific bullets per role: **what you did + measurable result**, AI tool + verification + outcome, seniority signals. Implied first person: start with an action verb, no subject, no `I`/`my`/`me`, no third person. Present tense for every bullet in the current role (`Present`), past tense for ended roles. |
| **Earlier Experience** | `{earlier_role_title}` | Optional (repeatable) | Compact 1-line title for roles >10 years old to stay within 2 pages. |
| **Earlier Experience** | `{earlier_company}` | Optional (repeatable) | Employer name for compact older role. |
| **Earlier Experience** | `{earlier_role_dates}` | Optional (repeatable) | Year range (e.g., `2016 – 2018`). |
| **Projects** | `{project_name}` | Optional (repeatable) | Side project, capstone, open-source repo, or written case study name. |
| **Projects** | `{project_tech}` | Optional (repeatable) | Core technologies used in the project. |
| **Projects** | `{project_dates}` | Optional (repeatable) | Year or month/year (e.g., `2026`). |
| **Projects** | `{project_url}` | Optional (inside project) | Live demo or GitHub repo URL **without `https://`**; drop `OPTIONAL: project_url` if none. |
| **Projects** | `{project_bullet}` | Optional (repeatable) | Problem solved, architecture/tests/AI verification, observable proof. |
| **Education** | `{degree}` | Required (repeatable) | University degree or bootcamp in the CV's language: its English equivalent on an English CV (`Bachelor's in Computer Engineering`); no second line in another language, no upgraded level; omit high school. |
| **Education** | `{institution}` | Required (repeatable) | University or institution name. |
| **Education** | `{education_dates}` | Optional (inside education) | Year range (e.g., `2013 – 2017`). If there is no confirmed date, drop `OPTIONAL: education_dates`: the `·` separator is inside that block and goes with it. |
| **Education** | `{education_detail}` | Optional (inside education) | Honors, relevant concentration, or strong recent GPA; drop `OPTIONAL: education_detail` if unused. |
| **Certifications** | `{certification_name}` | Optional (repeatable) | Current, role-relevant certification only (technical, or professional such as CPA, CMA, Salesforce), held and in the CV's language (omit old/irrelevant courses). |
| **Certifications** | `{certification_issuer}` | Optional (repeatable) | Issuing organization (e.g., `Amazon Web Services`). |
| **Certifications** | `{certification_year}` | Optional (inside certification) | Year earned (e.g., `2025`). If unknown, drop `OPTIONAL: certification_year` with its `·` separator. |
| **Languages** | `{languages}` | Optional | Concise language line (e.g., `Spanish (Native) · English (Fluent, C1)`). Drop `OPTIONAL: languages` if unused. |

---

## 4. Repeatable and optional block conventions (`[Generic best practice]`)

The HTML source marks every optional or repeatable region with explicit comments so the agent can edit the HTML cleanly without breaking layout:

- **Optional blocks (`<!-- OPTIONAL: name --> ... <!-- END OPTIONAL: name -->`):** If the candidate has no verified data for that field or section (for example, `phone`, `portfolio_url`, `earlier_experience`, `certifications`, `education_detail`), delete the entire comment-delimited block. Every `<span class="sep">` that belongs to an optional field sits inside that field's block, so it goes with it (`phone`, `github_url`, `portfolio_url`, `role_location`, `education_dates`, `certification_year`, `project_url`). Never leave an empty heading, dangling middot, or blank bullet.
- **Repeatable blocks (`<!-- REPEAT: name --> ... <!-- END REPEAT: name -->`):** Duplicate the marked HTML block once per verified item (`skill_group`, `role`, `role_bullet`, `earlier_role`, `project`, `project_bullet`, `education`, `certification`), preserving the exact classes and nesting. Remove the HTML comments in the final filled HTML if desired.
- **Section reordering for juniors:** If the candidate has no formal engineering roles yet, move the `Projects` `<section>` above `Experience` (and `Education` near the top if recent) while keeping the same CSS classes.

---

## 5. Filling, rendering, and self-checking the PDF (`[Generic best practice]`)

Once the conversational interview or review is complete and the Candidate Fact Sheet is confirmed:

1. **Copy and fill the HTML from verified facts only:** Start from [templates/resume-template.html](../templates/resume-template.html), replace every kept `{placeholder}` with confirmed facts from the Fact Sheet, duplicate `REPEAT` blocks as needed, and delete unused `OPTIONAL` blocks. Never invent metrics, dates, employers, or technologies. If a real number is still pending confirmation from the candidate, pause and confirm it before rendering the final PDF (or keep an explicit `[bracketed]` note in the draft rather than shipping raw `{placeholder}` braces).
2. **Escape HTML entities safely:** Escape `&` as `&amp;`, `<` as `&lt;`, and `>` as `&gt;` in prose (e.g., `Cloud &amp; DevOps`, `&lt;50ms p95`). Keep `<title>` updated to `{name} — {headline}` and use a clean output filename like `FirstName-LastName-Target-Role.pdf`.
3. **Render HTML to PDF with whatever local tool is available:**
   - **WeasyPrint (fast, deterministic):** `weasyprint filled-resume.html FirstName-LastName-Role.pdf` (or Python `weasyprint.HTML(...).write_pdf(...)`).
   - **Headless Chromium / Chrome / Playwright:** `chromium --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=FirstName-LastName-Role.pdf file:///path/to/filled-resume.html` (or Playwright `page.pdf(format="Letter", print_background=True)`).
4. **Verify the generated PDF before handing it to the candidate:**
   - **Page count (`pdfinfo`):** Must be **1 to 2 pages** (prefer 1 page for <5 years; never 3+ pages, and avoid a stray 2-3 line spill onto page 2).
   - **Plain-text reading order (`pdftotext output.pdf -`):** Verify every section, role, date, and bullet reads top-to-bottom in the exact intended order with selectable text and zero garbled characters.
   - **Zero leftover placeholders:** Confirm `pdftotext output.pdf -` contains zero `{...}` template braces and zero unconfirmed `[brackets]`.
   - **No stray separators or second-language lines:** `pdftotext output.pdf - | grep -nE '^\s*·|·\s*$'` must print nothing (an education entry with no date must not end in `·`), and no degree or title may carry a second line in another language under it.
   - **No invented data:** Cross-check every metric, date, company name, and technology against the verified Fact Sheet.
   - **Grammatical person:** Summary and bullets are implied first person (no `I`/`my`/`me`, no third person).
   - **Links & visual check:** Confirm LinkedIn/GitHub/portfolio URLs are complete and clickable, file size is well under 2.5 MB, and (when an image renderer like `pdftoppm` is available) inspect the rendered PNG pages for clean margins, alignment, and page balance.
