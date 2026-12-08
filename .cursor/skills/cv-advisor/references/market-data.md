# Market data reference — US software engineering & CV audit (2026)

Verified statistics, sources, sample sizes, dates, and hiring-market context for US software engineering roles and the 43-CV audit.

> **Scope:** US software engineering roles only. Use these figures when the target is the US or a US-based remote role; for software roles aimed at another market, say once that the verified data is for the US market and calibrate on the target postings with no statistics. This skill has no verified market data for sales, accounting and finance, customer support, or other role families. Never apply these numbers to them; tell the user once that no verified data exists for their field and advise from the target posting and general best practices.

---

## 1. Data sources & sample sizes

- **4 public sources:** Indeed Hiring Lab (via FRED), Stack Overflow (2026), JobGlance (Nov 2026), and Dice (Oct 2025–Oct 2026).
- **15,133 software engineering job postings:** Telescoped internal dataset, **Sep–Oct 2026** (14,977 postings used for the specialties breakdown after excluding analysts and BI).
- **43 real CVs:** Randomly selected, anonymized CVs received by Telescoped between **2023 and 2026** (**37 senior profiles**). Always cite **43**.

---

## 2. US software job postings trend

**Source:** Software development job postings on Indeed US, monthly average · **FRED / Indeed Hiring Lab**, as of **6 Nov 2026**.
**Index:** February 2020 = 100.

| Milestone | Value | Context |
| --- | --- | --- |
| Baseline (Feb 2020) | 100 | Pre-pandemic starting point. |
| Mid-2020 dip *(visual chart estimate)* | ~65 | Lockdown uncertainty caused an immediate drop in open roles. |
| Peak (early 2022) | **2.3x Feb 2020** (~230 on chart) | Driven by pandemic digital transformation plus very low US interest rates / cheap capital. |
| Mid-2023 *(visual chart estimate)* | ~100 | Market correction brought postings back to pre-pandemic level, then continued falling (likely also involving AI efficiency gains). |
| Trough (*Mínimo*) | **H1 2025** (~62 visual chart estimate) | Lowest point in the cycle. |
| Current (as of 6 Nov 2026) | **19% below Feb 2020** (~81 visual chart estimate) | Slow recovery from the H1 2025 trough, still ~20% below Feb 2020 and dramatically below the 2022 peak. |

**Market context:**
- The market is changing: some companies have closed and salary levels have shifted.
- All market data here is for the **US market**.
- Comparing today to Feb 2020 shows a real ~19–20% drop; comparing to the 2022 peak explains why the shift feels so drastic to developers.

---

## 3. Seniority distribution & AI mentions

### Seniority breakdown
**Source:** **Indeed Hiring Lab**, US, **Q1 2026** (*T1 2026*).

| Experience Band | Share of Software Postings |
| --- | --- |
| **5+ years (senior)** | **69%** |
| **2–4 years** | **26%** |
| **Entry level (0–1 year)** | **4.5%** |

**Nuance for juniors:**
- 69% senior demand reflects **proportionality**: if a software engineering career lasts ~20 years (often longer), the first 5 years before "senior" represent ~25% of a career. Having ~30% of postings open to <5 years roughly matches the share of non-seniors in the workforce.

### AI mentions in active postings
**Source:** **JobGlance**, active US postings, **Nov 2026**.

- **Backend:** **55%** of backend postings mention AI — **more than Python (41%)**.
- **Frontend:** AI appears as often as JavaScript — **48% (AI)** vs. **46% (JavaScript)**.
- **Caveat on "AI" labels:** Many employers loosely label a role "AI engineer" when they simply want an engineer who uses coding assistants like Claude—so always distinguish using AI tools from building AI systems (see Section 6).

---

## 4. Where job postings come from — industry breakdown

**Source:** **Telescoped internal data**, **Sep–Oct 2026**.

| Industry | Share of Postings |
| --- | --- |
| Software & internet (*Software e internet*) | **21%** |
| IT consultancies (*Consultoras de IT*) | **17%** |
| Defense & government (*Defensa y gobierno*) | **14%** |
| Banks & insurance (*Bancos y seguros*) | **13%** |
| Manufacturing & hardware (*Manufactura y hardware*) | **9%** |
| Healthcare & pharma (*Salud y farma*) | **8%** |
| Other industries (*Otras industrias*) | **18%** |

**Hiring implication:**
- Software & internet (21%) + IT consultancies (17%) = **38%** (~40%).
- **62% (~60%)** of hiring companies are NOT software/internet or IT consultancy firms (and **79%** are not pure software/internet companies)—they are petrochemical, pharmaceutical, medical, financial, education, retail, and other traditional industries.
- Domain/industry experience is a frequent hiring-manager differentiator (e.g., financial industry experience for a US bank role). Candidates should surface it explicitly.

---

## 5. Most requested specialties

**Source:** % of **14,977 postings**, excluding analysts and BI · **Telescoped internal data**, **Sep–Oct 2026**.

| Specialty | Share of Postings |
| --- | --- |
| Software development — backend, frontend, full stack, general (*Desarrollo de software*) | **29%** |
| Data (*Datos*) | **15%** |
| DevOps / Cloud (*DevOps / Nube*) | **14%** |
| Security & architecture (*Seguridad y arquitectura*) | **11%** |
| Team leadership (*Liderazgo de equipos*) | **10%** |
| AI / Machine learning (*IA / Machine learning*) | **8%** |
| Systems / Embedded (*Sistemas / Embebidos*) | **6%** |
| Mobile (*Móvil*) | **2%** |
| QA / Testing (*QA / Pruebas*) | **2%** |
| Other (*Otras*) | **3%** |

**Nuances & sub-breakdowns:**
- **Backend vs. Frontend:** Backend is estimated at **~9%** of all postings vs. **Frontend ~3%**. The market leans heavily toward backend because AI tools (e.g., Lovable, Claude) generate frontend pages and UIs fairly well, while backend is harder to automate.
- **Full-stack with AI:** Before AI, full-stack developers lacked time to go deep into both ends and stayed generalists; with AI, full-stack engineers can operate effectively in specialized frontend or backend work, and companies increasingly value broader profiles over narrow coders.
- **Design/architecture shift (Data 15%, DevOps/Cloud 14%, Security & Architecture 11%):** These areas focus on design, architecture, pipelines, data quality, and infrastructure efficiency—understanding the whole system, not only writing code.
- **Team leadership (10%):** Team Leads across any technical area.
- **AI / ML (8%):** In the vast majority of cases companies are NOT asking for model fine-tuning—they want engineers who can build MCPs and agentic systems that improve development and product workflows.
- **Small categories (Mobile 2%, QA 2%):** Small share of postings, but also a smaller share of the developer population.
- **Rising profile — Product Engineer (*Ingeniero de producto*):** Growing fast across Telescoped job descriptions. Develops like a full-stack engineer, but goes further: talks to customers, understands user/business needs, and explains/defends the product *"as if it were their baby."* Because AI speeds up pure coding, companies value engineers who use that bandwidth at a product/business level.

---

## 6. Most mentioned skills by area & AI levels

% of postings in each area whose description mentions the skill · **US, 2026**.
**Sources:** **JobGlance**, US postings, **Nov 2026** (sample sizes below) · **Dice**, **Oct 2025 to Oct 2026**.

| Area | Sample Size (JobGlance, Nov 2026) | Top 4 Mentioned Skills |
| --- | --- | --- |
| **Backend** | n = 1,992 | API design (*Diseño de APIs*) **59%**, AWS **44%**, Python **41%**, Kubernetes **38%** |
| **Frontend** | n = 380 | React **71%**, TypeScript **61%**, JavaScript **46%**, CSS **44%** |
| **Data** (*Datos*) | n = 12,857 | Python **73%**, SQL **65%**, Data quality (*Calidad de datos*) **40%**, ETL **39%** |
| **DevOps / Cloud** (*DevOps / Nube*) | n = 5,965 | CI/CD **69%**, Python **65%**, Kubernetes **63%**, Terraform **60%** |

**Cross-area highlight:**
- **Python** ranks in the top 4 across **Backend (41%)**, **Data (73%)**, and **DevOps/Cloud (65%)**.

### AI adoption levels
- **Two primary categories (*"IA: dos cosas distintas"*):** **Using AI to code** (Claude, Copilot) vs. **Building with AI** (agents, RAG). Postings asking for **both tripled in one year** (Dice, Oct 2025 to Oct 2026). Show whichever applies to your role (*"Muestre la que aplica a su puesto"*).
- **Three-level breakdown:**
  1. **Level 1 — Using AI to code (Claude, Cursor, Copilot):** Indispensable for *every* engineer to maintain peer-level productivity, even if some engineers feel friction adopting new tools.
  2. **Level 2 — Building with AI (RAG architectures, vector databases, MCPs, agentic systems):** What most companies currently mean by "AI Engineer" simply because it goes deeper than prompt/assistant usage.
  3. **Level 3 — Model-level AI engineering (working on models, fine-tuning):** Advanced, may require data science study, and represents a small minority of postings.

---

## 7. What each company type looks for

**Source:** Software engineering postings with known size, sector, and founding year · **Telescoped internal data**, **Sep–Oct 2026**.

| Company Type | Sample Size | Key Metric(s) | Why |
| --- | --- | --- | --- |
| **IT Consultancies** (*Consultoras de IT*) | 1,647 postings | **73%** of postings specifying years ask for **5+ years** — the sector that seeks seniors most. | Clients hire consultants to solve problems without spending time teaching them how. |
| **Startups (1–50 people)** | 1,110 postings | **68%** (~70%) of postings are for **coding (IC), not leadership**. **36%** do not specify years of experience. | Small teams that must move fast; they want engineers who roll up their sleeves and build, not managers for tiny teams. |
| **Large companies (>1,000 people)** | 5,541 postings | **50%** of postings are **leadership**: **39% technical leadership** (lead, staff, architect) and **11% people managers** (*jefes de equipo*). | Mostly technical leadership—e.g., being the department's go-to reference on AWS—not half the org managing the other half. |
| **Older vs. younger companies** (junior friendliness) | Known founding year | **17%** of postings from companies founded **before 1970** accept **0–2 years**, vs. **10%** for companies founded **since 2015** (1.7x / nearly double). | Older companies have established processes and slower-changing internal dynamics, so they can afford to train juniors—unlike fast-changing startups. |

---

## 8. 43-CV audit summary

**Sample:** **43 real CVs** (**37 senior**) randomly selected and anonymized from CVs received by Telescoped (**2023–2026**).

### Quantified results rate
- Only **33% (33 out of 100)** show at least one result with numbers (example benchmark: increasing PR efficiency/speed by **15%**).

### 5 frequent errors
- The 5 audited error rates (**74%** tasks vs. achievements, **70%** no verifiable evidence, **58%** misspelled technologies, **51%** 3+ pages / **44%** 25+ technologies, **40%** unfocused multi-role title) and their canonical detection/fix playbooks live in [checklist.md](checklist.md#2-the-5-frequent-errors--detection--fix-playbook).

### The AI visibility gap
- Only **3 of 43 CVs** (~7%) mention AI coding tools.
- Meanwhile, **66%** of survey respondents use AI coding assistants or agents (**Stack Overflow 2026**).
- Roughly half of backend (**55%**) and data postings ask for them (JobGlance, Nov 2026).
- **Strategic opportunity:** If only 3 of 43 CVs in a strong engineering community mention AI tools, most CVs in the wider market are even weaker—making it a huge opportunity to stand out simply by adapting and presenting your real work clearly.
