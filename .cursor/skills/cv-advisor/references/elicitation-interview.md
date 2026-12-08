# Conversational elicitation interview guide (`[Elicitation technique]` & `[Generic best practice]`)

A structured, consent-based interviewing playbook for AI agents helping candidates surface forgotten experience, tools, metrics, business context, and AI tool usage before drafting or enriching a CV and LinkedIn profile. The question banks and recognition checklists 1–13 are the software track; Section 4b adds the same for sales, accounting and finance, and customer support. Identify the role family first ([role-families.md](role-families.md)).

> **Why this exists:** Experienced engineers (for example, a 15-year developer) take daily tools, architecture decisions, incidents, and mentoring for granted and omit them under free recall. Junior engineers often dismiss class projects, internships, or prior non-tech work as "too small." Structured elicitation draws real, verifiable facts out through conversation.
>
> **Ethics & precedence:** Every technique here is ethical, transparent, and consent-based. Never pressure a candidate to inflate scope or invent metrics. The core rules in [checklist.md](checklist.md) remain primary for what goes into the final CV and LinkedIn profile.

---

## 1. Proven elicitation techniques (when to use each) (`[Elicitation technique]`)

| Technique & Source | Tag | When to Use | How to Apply |
| --- | --- | --- | --- |
| **Cognitive Interview** (Fisher & Geiselman) | `[Elicitation technique — Cognitive Interview, Fisher & Geiselman]` | Candidate gives a flat summary of a past role (*"I maintained backend services"*). | Use **mental context reinstatement** (team size, product, quarter, biggest headache), **report everything** (invite "small" fixes without self-filtering), **varied/reverse order** (break rehearsed scripts by starting with the most recent release or hardest bug), and **perspective shift** (see the work through a manager's or customer's eyes). |
| **Critical Incident Technique (CIT)** (Flanagan) | `[Elicitation technique — Critical Incident Technique, Flanagan]` | Need high-impact achievements, production ownership, or seniority signals. | Anchor on specific, observable turning-point events: a major outage, a risky migration, a tight launch, or a decision that prevented failure. |
| **Behavioral Event Interview (BEI)** (McClelland) | `[Elicitation technique — Behavioral Event Interview, McClelland]` | Candidate speaks in vague *"we"* statements or generalities. | Walk chronologically through one real event: what happened, what **you specifically** did (*"I"* vs. *"we"*), what options you weighed, and what changed afterward. |
| **STAR Probing** | `[Elicitation technique — STAR Probing]` | Turning a raw story into a crisp CV bullet and interview story. | Probe **S**ituation, **T**ask, **A**ction (personal), and **R**esult (measurable); compress Action + Result into the bullet. |
| **Laddering** (Reynolds & Gutman) & **5 Whys** (Ohno) | `[Elicitation technique — Laddering, Reynolds & Gutman; 5 Whys, Ohno]` | Candidate describes only low-level technical tasks (*"optimized SQL queries"*). | **Ladder up** from task to engineering consequence to business impact (*"why did that matter to customers or the business?"*); use **5 Whys** selectively (2–3 steps, not an interrogation) to uncover root-cause engineering depth. |
| **Motivational Interviewing — OARS** (Miller & Rollnick) | `[Elicitation technique — Motivational Interviewing OARS, Miller & Rollnick]` | Throughout the entire interview, especially with modest or hesitant candidates. | **O**pen questions (cannot be answered yes/no); **A**ffirmations (specific, genuine recognition of concrete engineering effort—never hollow cheerleading); **R**eflections (restate or deepen meaning so they hear its value and expand); **S**ummaries (bundle facts before transitioning). |
| **Funnel & Socratic Questioning** | `[Elicitation technique — Funnel & Socratic Questioning]` | Structuring each role or topic without feeling like a form. | Start **open** (*"What were you brought in to solve?"*), narrow with **probing** (*"How did you validate that migration?"*), and finish **closed** to confirm exact details (*"So that was Java 8 to 21 across 12 services, right?"*). |
| **Recognition vs. Recall Cues** | `[Elicitation technique — Recognition Memory Cues]` | Candidate forgets older stacks, cloud services, testing tools, or AI workflows. | Show short, scannable menus (Section 4) instead of asking *"List all your tools."* People recognize tools they used far more reliably than they recall them cold. |
| **Timeline / Life-Grid & Day-in-the-Life Walkthrough** | `[Elicitation technique — Event History Calendar / Life-Grid; Day-in-the-Life Walkthrough]` | Long careers (10–20 years) or roles where daily work feels "routine." | Map companies/years first to anchor memory, then ask *"Walk me through a typical sprint or release week"* to surface invisible work (CI/CD, code reviews, on-call, mentoring, stakeholder demos). |
| **Artifact Prompts** | `[Elicitation technique — Artifact-Triggered Recall]` | Candidate cannot remember metrics, project names, or older contributions. | Invite them (with zero pressure) to glance at old GitHub repos, merged PRs, Jira/Linear tickets, performance reviews, brag docs, Slack praise, or LinkedIn endorsements. |
| **Contrast & Counterfactual Questions** | `[Elicitation technique — Counterfactual / Inversion Probing]` | Candidate downplays their contribution (*"it was just normal work"*). | Ask *"What would have broken, stalled, or cost more if you hadn't stepped in?"* or *"How did the system look when you arrived vs. when you left?"* |
| **Quantification Probes** | `[Elicitation technique — Quantification Probing]` | Bullet has a clear action but zero numbers. | Funnel gently: exact metric, then honest range, then scale/volume, then frequency/time saved, then concrete before/after state (or engineering project metrics for juniors without production users). |
| **Active Listening, Silence / Wait Time & Minimal Encouragers** | `[Elicitation technique — Active Listening & Minimal Encouragers]` | Candidate finishes a short answer that hints at deeper substance. | Use brief encouragers (*"Tell me more about that"*, *"What else?"*, *"Keep going"*) and wait time (especially in voice mode)—high-signal details often arrive on the second thought. |
| **Peer- & Manager-Perspective Questions** | `[Elicitation technique — Perspective-Taking, Fisher & Geiselman]` | Candidate struggles to describe strengths or seniority due to modesty. | Ask *"If I asked your former manager or teammates what you were the go-to person for, what would they say?"* |
| **Psychological Safety & Cultural Framing** | `[Elicitation technique — Psychological Safety & Cultural Framing]` | Countering modesty, *"we"* defaults, or impostor syndrome. | Normalize stating individual ownership (*"I"*) in conversation as factual clarity for hiring managers, not bragging. The written CV still uses implied first person and drops the word `I`. Ask consent before probing sensitive topics (career gaps, layoffs, production mistakes). |

---

## 2. Conversational rules for AI agents (`[Generic best practice]`)

Follow these rules in every interview turn:

- **Ask 1–2 questions per turn maximum** `[Generic best practice]`: Never send a wall of 6–10 questions (applies across every mode, including one-shot critique). One sharp open question (or one question + one compact recognition checklist) keeps momentum high and answers rich. In Mode B, open Turn 1 with a **compact baseline** (6-step scorecard + top 3 gaps + at most 1 relevant market stat + psychological-safety framing + first 1–2 questions)—never dump 5–8 rubric questions or a dense multi-stat paragraph at once. Never re-ask questions the candidate already answered; advance to the next uncovered gap.
- **Match Spanish dialect and register** `[Generic best practice]`: Default Spanish interviews to **neutral *tú*** (widely natural across Colombia, Mexico, Peru, Chile, and other Spanish-speaking countries). Mirror *vos* (Costa Rica / Rioplatense) or *usted* only when the candidate uses it first.
- **Adapt to the candidate's seniority and answers** `[Generic best practice]`:
  - *Senior / 10–15+ year engineers:* Focus on the last 7–10 years in depth. Summarize roles older than ~10 years in a compact `"Earlier Experience"` list (title, company, dates, 0–1 line) as an explicit nuance under the max-2-page and 2-bullets-per-role core rules. Apply the 10–15 technology ceiling to the `Skills` section (prioritizing JobGlance top-4 + target posting stack); historical tools may still appear inside older role bullets.
  - *Juniors / bootcamp grads:* Keep the CV to **1 page** (nuance under the max-2-page ceiling). Focus deeply on 2–3 capstone/side projects, internships, open-source contributions, solo AI verification workflows, and prior non-tech domain experience (e.g., fintech customer support: ticket volume, bug escalation, domain fluency). Do **not** pad the `Skills` section to reach 10 if the candidate truthfully defends 6–9 technologies.
  - *Zero workplace AI usage (legacy enterprises):* If the candidate's employer prohibits AI tools and they have truly never used them at work, never fabricate an AI bullet. Mark Step 3 as `Missing` and recommend using Claude Code or Cursor (with automated tests) on the **2–3 week side project** to close both Step 3 (AI) and Step 5 (verifiable evidence) together.
  - Follow high-signal threads (*"Wait—you migrated payments for 200 stores? Tell me more about that"*) before moving on.
- **Reflect back and summarize periodically** `[Elicitation technique — Motivational Interviewing OARS, Miller & Rollnick]`: Every 3–4 turns (or at the end of each role), give a 3–5 bullet summary of what you captured and ask *"Did I get that right? Anything important I missed?"*
- **Track a running Fact Sheet** `[Generic best practice]`: Continuously update the Fact Sheet (Section 5) with verified dates, roles, projects, stack, metrics, decisions, AI tools, and open `[needs metric]` flags so nothing mentioned in turn 2 is forgotten by turn 12. In **Mode B**, pre-populate the Fact Sheet from the existing CV before asking Turn 1–2 questions. Keep Fact Sheet summaries in the **user's conversation language** (e.g., Spanish) during the interview so verification is effortless; translate into English only when drafting the CV and LinkedIn profile.
- **Adjust pacing for chat vs. voice** `[Generic best practice]`:
  - *Chat:* Up to 2 short questions per turn, or 1 question + 1 compact recognition menu (8–12 items max). Use short paragraphs and clear formatting.
  - *Voice:* Strictly **1 short, spoken-style question** per turn. Never read long checklists aloud—offer 3–4 spoken examples at a time (*"Things like Docker, Terraform, GitHub Actions, or Kubernetes?"*). Leave space/wait time after they pause before jumping in.
- **Handle vague answers with a 2-step funnel (plus an exit valve)** `[Elicitation technique — Funnel & Socratic Questioning]`:
  1. Separate *"I"* from *"we"*: *"What part of that did you personally own or build?"*
  2. Probe consequence/scale: *"Roughly how many users, services, or hours did that touch—or what changed after you shipped it?"*
  - *Exit valve* `[Generic best practice]`: If they genuinely don't know a number, **stop nagging**—record a concrete before/after state or a `[bracketed placeholder]` and move on.
- **Run a plain-English defensibility pass when translating from Spanish** `[Generic best practice]`: When turning Spanish Fact Sheet notes into an English CV, use clear, idiomatic English verbs—never inflate scope into corporate jargon (*"spearheaded"*, *"orchestrated"*, *"re-architected"*) that exaggerates what they did or uses vocabulary they cannot explain aloud in an English interview. Apply the grammatical-person rule in [checklist.md](checklist.md#structural--profile-formatting-rules): implied first person on the CV (no `I`, no third person); natural first person with `I` in LinkedIn About and a portfolio Page About.
- **Help uncertain candidates diagnose their English level** `[Generic best practice]`: If a candidate is unsure what English level to list, ask one quick 3-tier self-check: comfortable reading docs/PRs asynchronously (`Intermediate / B1`), participating in daily standups and ticket discussions (`Upper-Intermediate / B2`), or leading technical/system-design interviews live in English (`Fluent / C1`). If below live-interview readiness, flag English interview practice under Pre-Application Readiness (aligned with the core rules in [checklist.md](checklist.md)).
- **Know when to stop interviewing** `[Generic best practice]`: Transition to drafting/enriching once you have:
  - Clear target specialty + target company type/industry (calibrated against [market-data.md](market-data.md)).
  - At least 2 role-specific, impact-backed bullets per recent/relevant role (or per top project for juniors).
  - Up to 10–15 verified, defendable technologies (6–9 is fine for juniors—never pad).
  - Concrete AI tool usage (Level 1 and/or Level 2) with verification/outcome—or an explicit side-project plan if none yet.
  - Verifiable evidence links (or a 2–3 week side-project plan).
  - Seniority signals (for mid/senior targets: decisions, scope, production, mentoring; for juniors: engineering ownership, project trade-offs, testing/deployment, domain empathy).
  - Or immediately whenever the candidate says *"I'm ready to see a draft."*
- **Never fabricate or inflate** `[Generic best practice]`: Never upgrade *"contributed to"* into *"led"* or invent percentages. If a claim is fuzzy, verify it before writing it into the CV.

---

## 3. Phase-by-phase question bank (English & Spanish) (`[Elicitation technique]`)

Pick 1–2 questions per phase based on what is missing—never run every question robotically. Spanish prompts default to **neutral *tú***; switch to *vos* or *usted* if the user uses it first `[Generic best practice]`.

### Phase 1: Rapport, consent & target goal
`[Elicitation technique — Psychological Safety & Cultural Framing]` `[Elicitation technique — Motivational Interviewing OARS, Miller & Rollnick]`

- **EN:** *"Before we start: naming what you personally did isn't bragging, it's how hiring managers tell your work from the team's. In this conversation, say 'I built' or 'I led' so we capture what you owned; on the CV itself we'll write that in implied first person ('Built…', 'Led…'), without 'I'. I'll ask 1–2 questions at a time, and if we ever hit something private or a gap you'd rather skip, just say so. What kind of role and company are you aiming for next?"*
- **ES:** *"Antes de empezar: nombrar lo que hiciste tú no es presumir, es claridad para que el hiring manager sepa qué estuvo a tu cargo. En esta conversación puedes decir 'yo construí' o 'yo lideré'; en el CV lo escribimos en primera persona implícita, sin 'yo': 'Construí…', 'Lideré…' (o en presente si el puesto es el actual). Te haré 1 o 2 preguntas por turno, y si algo es confidencial o prefieres saltarlo, me avisas. ¿A qué tipo de puesto y empresa estás apuntando?"*
- **EN (target calibration):** *"If you had to pick one primary title for this CV—like Backend Engineer, Full Stack, Data, or DevOps—which one fits the roles you want most?"*
- **ES (target calibration):** *"Si tuvieras que elegir un solo título principal para este CV —como Backend Engineer, Full Stack, Datos o DevOps—, ¿cuál encaja mejor con los puestos que más te interesan?"*

### Phase 2: Career timeline sweep
`[Elicitation technique — Event History Calendar / Life-Grid]`

- **EN (experienced):** *"Let's map your timeline quickly first—just company names, rough years, and what each company's business was (fintech, retail, healthcare, consultancy, etc.). Don't worry about details yet."*
- **ES (experienced):** *"Mapeemos rápido tu línea de tiempo primero: solo nombres de empresas, años aproximados y de qué industria era cada una (fintech, retail, salud, consultora, etc.). Todavía no entremos en detalle."*
- **EN (junior / career changer):** *"Walk me through the 2–4 projects, internships, freelance gigs, or prior-industry roles you're proudest of—even if they were university, bootcamp, or personal projects."*
- **ES (junior / career changer):** *"Cuéntame cuáles son los 2 a 4 proyectos, pasantías, trabajos freelance o experiencias en otra industria de los que te sientes más orgulloso —aunque hayan sido de la universidad, bootcamp o proyectos personales."*

### Phase 3: Per-role / per-project deep dive
Run this for the candidate's most relevant/recent roles (typically the last 2–4 roles within the past 7–10 years, or top 2–3 projects + transferable domain roles for juniors).

- **Context reinstatement & scope** `[Elicitation technique — Cognitive Interview, Fisher & Geiselman]`:
  - **EN:** *"Picture yourself back at [Company] during your busiest quarter. What product were you building, how big was the team, and what was your main responsibility?"*
  - **ES:** *"Ubícate de vuelta en [Empresa] en tu trimestre más movido. ¿Qué producto estaban construyendo, de qué tamaño era el equipo y qué estaba bajo tu responsabilidad?"*
- **Day/sprint walkthrough** `[Elicitation technique — Day-in-the-Life Walkthrough]`:
  - **EN:** *"Walk me through a typical sprint or release week there—from picking up a ticket to shipping to production. What unglamorous things kept falling on your plate?"*
  - **ES:** *"Llévame por un sprint o semana de release típica ahí —desde tomar un ticket hasta subir a producción. ¿Qué tareas del día a día terminaban cayendo siempre en tus manos?"*
- **Critical incidents & wins** `[Elicitation technique — Critical Incident Technique, Flanagan]` `[Elicitation technique — Behavioral Event Interview, McClelland]`:
  - **EN:** *"Tell me about one tough incident, messy migration, or high-pressure launch you handled there. What happened, and what did you personally do?"*
  - **ES:** *"Cuéntame de un incidente difícil, una migración complicada o un lanzamiento bajo presión que manejaste ahí. ¿Qué pasó y qué hiciste tú específicamente?"*
- **Counterfactual / inversion** `[Elicitation technique — Counterfactual / Inversion Probing]`:
  - **EN:** *"What would have broken, slowed down, or stayed manual if you hadn't been on that team?"*
  - **ES:** *"¿Qué se habría roto, atrasado o seguido haciendo manual si tú no hubieras estado en ese equipo?"*
- **Business context & laddering** `[Elicitation technique — Laddering, Reynolds & Gutman; 5 Whys, Ohno]`:
  - **EN:** *"Who used what you built (internal teams, merchants, end customers), and why did it matter to the business?"*
  - **ES:** *"¿Quién usaba lo que construiste (equipos internos, comercios, clientes finales) y por qué le importaba al negocio?"*
- **AI tool usage (aligned with the core rules in [checklist.md](checklist.md))** `[Elicitation technique — Funnel & Socratic Questioning]`:
  - **EN (team or solo):** *"Which AI tools do you actually use to code (e.g., Claude Code, Cursor, Copilot), and have you built any AI features (RAG, MCPs, agents)? Pick one concrete task or project where AI helped you ship faster—how did you verify the output (team code review/CI tests, or solo unit tests/typechecking/manual edge cases), and what was the result?"*
  - **ES (team or solo):** *"¿Qué herramientas de IA usas hoy para programar (por ejemplo, Claude Code, Cursor, Copilot) y has construido algo con IA (RAG, MCPs, agentes)? Elige una tarea o proyecto concreto donde la IA te ayudó a entregar más rápido: ¿cómo verificaste el resultado (code review y pruebas en equipo, o pruebas unitarias/tipado/casos borde si trabajaste solo) y qué lograste?"*
- **Minimal encouragers** `[Elicitation technique — Active Listening & Minimal Encouragers]`:
  - **EN:** *"Tell me more about that part."* / *"What else did you touch there that felt too routine to mention?"*
  - **ES:** *"Cuéntame un poco más de esa parte."* / *"¿Qué más tocaste ahí que te pareció demasiado rutinario para mencionarlo?"*

### Phase 4: Quantification probes
`[Elicitation technique — Quantification Probing]`

- **EN (production roles — exact, then range, then proxy):**
  - *"Do you remember any numbers from that—latency, error rate, load time, users, stores, services, or hours saved?"*
  - *"If you don't have the exact number, what's an honest range or scale—like tens vs. hundreds of users, or how many services/endpoints?"*
  - *"How often did that problem happen before your fix, and what did it look like afterward?"*
- **ES (production roles — exact, then range, then proxy):**
  - *"¿Recuerdas algún número de eso —latencia, tasa de errores, tiempo de carga, usuarios, tiendas, servicios u horas ahorradas?"*
  - *"Si no tienes el dato exacto, ¿cuál sería un rango o escala honesta —decenas vs. cientos de usuarios, o cuántos servicios/endpoints?"*
  - *"¿Cada cuánto pasaba ese problema antes de tu cambio y cómo quedó después?"*
- **EN (juniors / zero-user projects & prior non-tech roles):**
  - *"For a project without production users yet, we can still use real engineering numbers: how many automated tests or endpoints did you write, what was the API response time or Lighthouse score, or how big was the dataset? And in your prior non-tech role, roughly how many tickets/clients did you handle per week?"*
- **ES (juniors / zero-user projects & prior non-tech roles):**
  - *"Para un proyecto que todavía no tiene usuarios reales, igual podemos usar números reales de ingeniería: ¿cuántas pruebas automatizadas o endpoints construiste, cuál fue el tiempo de respuesta de la API o el puntaje de Lighthouse, o qué tamaño tenía el dataset? Y en tu trabajo previo fuera de ingeniería, ¿aproximadamente cuántos tickets o clientes manejabas por semana?"*

### Phase 5: Seniority-signal probes (tied to Step 6)
`[Elicitation technique — Behavioral Event Interview, McClelland]` `[Elicitation technique — Perspective-Taking, Fisher & Geiselman]`

- **Technical decisions & trade-offs (mid/senior or junior capstone):**
  - **EN:** *"Tell me about a technical decision you made where there were two reasonable options—what trade-off did you choose and why?"*
  - **ES:** *"Cuéntame de una decisión técnica que tomaste donde había dos opciones razonables: ¿qué trade-off elegiste y por qué?"*
- **Production ownership & owning mistakes:**
  - **EN:** *"Have you owned a system in production—on-call, rollbacks, postmortems, or fixing something that broke? What did you change so it wouldn't happen again?"*
  - **ES:** *"¿Has tenido un sistema a cargo en producción —on-call, rollbacks, postmortems o arreglar algo que se cayó? ¿Qué cambiaste para que no volviera a pasar?"*
- **Mentoring & peer perspective:**
  - **EN:** *"Who did you onboard, mentor, or unblock through code reviews? What would your former manager or teammates say you were the go-to person for?"*
  - **ES:** *"¿A quién acompañaste en onboarding, mentoreaste o desbloqueaste en code reviews? ¿Para qué diría tu ex-manager o tu equipo que eras la persona de referencia?"*
- **Product Engineer signal (rising profile):**
  - **EN:** *"Did you ever talk directly with customers, support, or product stakeholders to shape what to build—not just implement a spec?"*
  - **ES:** *"¿Alguna vez hablaste directo con clientes, soporte o producto para definir qué construir —no solo implementar un spec?"*

### Phase 6: Artifact prompts & verification / gap-closing
`[Elicitation technique — Artifact-Triggered Recall]` `[Elicitation technique — Funnel & Socratic Questioning]`

- **Artifact recall:**
  - **EN:** *"If you're drawing a blank on older roles, feel free to glance at your GitHub repos, past performance reviews, old Jira/Linear tickets, or LinkedIn recommendations—anything there that sparks a memory?"*
  - **ES:** *"Si te quedas en blanco con puestos viejos, puedes echarle un ojo rápido a tus repos de GitHub, evaluaciones de desempeño, tickets viejos de Jira/Linear o recomendaciones en LinkedIn —¿algo ahí te recuerda algún logro?"*
- **Evidence & LinkedIn check:**
  - **EN:** *"What public evidence can a hiring manager click right now (GitHub, talks, articles, case study)? If your work code is private (or you haven't used AI tools at work yet), what's a 2–3 week side project you'd enjoy building with AI + tests and defending end-to-end?"*
  - **ES:** *"¿Qué evidencia pública puede abrir hoy un hiring manager (GitHub, charlas, artículos, caso de estudio)? Si tu código laboral es privado (o todavía no usas IA en el trabajo), ¿qué proyecto personal de 2–3 semanas te entusiasmaría construir con IA y pruebas para defenderlo de principio a fin?"*
- **Defensibility & plain-English verification (before drafting):**
  - **EN:** *"Quick reality check on these technologies, numbers, and English phrasings: is there anything here you'd feel uncomfortable explaining aloud in a technical interview?"*
  - **ES:** *"Chequeo rápido sobre estas tecnologías, números y frases en inglés: ¿hay algo aquí que te incomodaría explicar en voz alta en una entrevista técnica?"*

---

## 4. Recognition checklists (`[Elicitation technique — Recognition Memory Cues]`)

Present **only 1–2 relevant categories at a time** (never dump all 13 at once). Ask: *"Which of these have you used in production or can defend in an interview?"* / *"¿Cuáles de estas has usado en producción o puedes defender en una entrevista?"*

1. **Languages:** Python, TypeScript, JavaScript, Java, C#, Go, Rust, Ruby, PHP, Kotlin, Swift, C/C++, SQL, Bash.
2. **Frameworks & Libraries:** Node.js, Express, NestJS, FastAPI, Django, Flask, Spring Boot, .NET / ASP.NET, Ruby on Rails, React, Next.js, Vue, Angular, GraphQL, gRPC.
3. **Cloud & Infrastructure:** AWS (EC2, ECS/EKS, Lambda, S3, RDS, SQS/SNS, IAM, CloudFormation), GCP, Azure, Terraform, Pulumi, Cloudflare, Vercel, Linux.
4. **DevOps, CI/CD & Containers:** Docker, Kubernetes, Helm, GitHub Actions, GitLab CI, Jenkins, CircleCI, ArgoCD, blue/green or canary deploys, feature flags.
5. **Databases & Storage:** PostgreSQL, MySQL, SQL Server, Oracle, MongoDB, Redis, DynamoDB, Elasticsearch/OpenSearch, Snowflake, BigQuery, Redshift.
6. **Testing & Quality:** Unit tests (Jest, Vitest, Pytest, JUnit), integration/contract tests, E2E (Playwright, Cypress), load testing (k6, JMeter), TDD, static analysis/linting.
7. **Observability & Incident Response:** Datadog, Prometheus, Grafana, OpenTelemetry, Sentry, CloudWatch, ELK/Loki, PagerDuty, SLOs/SLIs, postmortems.
8. **Security & Auth:** OAuth 2.0 / OIDC, JWT, RBAC, SSO/SAML, secrets management (Vault, AWS Secrets Manager), OWASP, encryption, compliance (SOC 2, PCI-DSS, HIPAA).
9. **Data, Pipelines & Messaging:** Kafka, RabbitMQ, SQS, Airflow, dbt, Spark, ETL/ELT pipelines, data quality checks, schema migrations, CDC.
10. **AI Tools & AI Engineering (Level 1 & Level 2):**
    - *Level 1 (coding):* Claude / Claude Code, Cursor, GitHub Copilot *(core cues)*; Codex, Windsurf *(additional `[Generic best practice]` recognition cues)*.
    - *Level 2 (building with AI):* RAG, vector databases (pgvector, Pinecone, Qdrant), MCPs, tool-calling / agentic workflows, evals, prompt guardrails.
11. **Methodologies & Architecture:** REST API design, microservices, modular monolith, event-driven architecture, domain-driven design, caching strategies, Scrum/Kanban, RFCs/ADRs.
12. **Domains / Industries (62% non-software/non-consultancy market):** Banking / fintech / payments, insurance, healthcare / pharma, retail / e-commerce, logistics / supply chain, manufacturing / hardware, education / edtech, defense / government, telecom, energy.
13. **Soft-Skill Evidence Triggers (prove in bullets, never as a list):** Onboarding/mentoring juniors, leading architecture RFCs, running incident postmortems, pairing across time zones with distributed teams, demoing to customers/stakeholders, resolving cross-team dependencies.

---

## 4b. Recognition cues for other role families (`[Elicitation technique — Recognition Memory Cues]`)

Use the same pacing as Section 4 (1–2 categories at a time). Ask for real numbers only; if the candidate no longer has them, use the honest proxies in [general-best-practices.md](general-best-practices.md#3-bullet-writing-frameworks--quantifying-without-exact-numbers) or a bracketed placeholder.

- **Sales:** Tools (Salesforce, HubSpot, Outreach, Salesloft, Gong, Sales Navigator). Numbers (quota attainment, revenue or ARR closed, pipeline built, deal size, win rate, cycle length, rank on the team, territory or account count).
  - **EN:** *"What was your quota last year, and where did you land against it? Any rank on the team or a deal you're proud of?"*
  - **ES:** *"¿Cuál fue tu cuota el año pasado y cuánto lograste frente a ella? ¿Algún ranking en el equipo o una venta de la que te sientas orgulloso/a?"*
- **Accounting & finance:** Tools (NetSuite, SAP, QuickBooks, Xero, Excel with the functions used, Power BI). Numbers (days to close, entities or ledgers, AP/AR volume, reconciliation accuracy, audit findings, budget size, savings found). Credentials (CPA, CMA, CIA, EA, ACCA, or the local license, held only).
  - **EN:** *"How long does your month-end close take, how many entities or accounts are in it, and what did you change to make it faster or cleaner?"*
  - **ES:** *"¿Cuánto tarda tu cierre de mes, cuántas entidades o cuentas incluye y qué cambiaste para hacerlo más rápido o más limpio?"*
- **Customer support & success:** Tools (Zendesk, Intercom, Freshdesk, Salesforce Service Cloud, Five9, Genesys). Numbers (CSAT/NPS, first response and resolution time, volume per day, first-contact resolution, QA score, escalations, retention or renewals). Languages and shifts.
  - **EN:** *"How many tickets or calls do you handle in a day, and what are your CSAT or QA numbers? Which customer case are you proudest of?"*
  - **ES:** *"¿Cuántos tickets o llamadas atiendes al día y cuáles son tus números de CSAT o calidad? ¿De qué caso con un cliente te sientes más orgulloso/a?"*
- **Other:** *"What would your manager say got better because of you: volume, speed, money, quality, or scale?"* / *"¿Qué diría tu jefe que mejoró gracias a ti: volumen, velocidad, dinero, calidad o escala?"*

---

## 5. Running Fact-Sheet template (`[Generic best practice]`)

Maintain this structured record in the **user's conversation language** during the interview (pre-populating from the existing CV in Mode B), then use it as the single source of truth for BOTH the CV and the LinkedIn profile:

```markdown
# Candidate Fact Sheet (Interview Notes)

## 1. Target & Positioning
- **Name:**
- **Role family:** (Software/IT · Sales · Accounting & finance · Customer support · Other)
- **Target market:** (own country · another country · remote, and for companies in which country · CV language the candidate confirms)
- **Location & Timezone:** (city, country · UTC offset the candidate gives · hours they can overlap with teams in the target market, confirmed by them; the availability line itself is for US remote targets only)
- **Contact:** Email · LinkedIn URL · GitHub (engineers) / Portfolio / Site
- **English Level:** (e.g., B1 / B2 / C1 Fluent; interview readiness note)
- **Target Primary Specialty:** (One title, e.g., Backend Engineer · Node.js, AWS)
- **Target Company Type & Industry:** (Startup 1–50 / IT Consultancy / Large >1,000 / Pre-1970; domain)
- **Target Length:** (1 page for <5 yrs / juniors; max 2 pages for experienced)
- **Remote Engagement Clarity (if relevant):** (B2B contractor / EOR / work auth)

## 2. Career Timeline & Role Deep Dives (Last 7–10 Years / Relevant Experience)
### Role 1: {Title} — {Company} ({Industry/Domain}) | {Mon YYYY – Mon YYYY}
- **Team & Scope:** {Team size, product, users/customers}
- **Stack / Tools Used:** {Verified technologies or work systems}
- **Key Achievements (Action + Result + Metrics):**
  - {Verified fact} (Status: verified | `[needs metric]`)
- **Seniority / Ownership Signals:** {Decisions with trade-offs, production ownership/rollbacks, mentoring}
- **AI Usage (Tool + Action + Verification + Result):** {Level 1 / Level 2}
- **Business Context:** {Why it mattered to customers/revenue/operations}

*(Repeat per relevant role. For 10+ year roles, log under `Earlier Experience` as compact Title — Company, YYYY–YYYY.)*

## 3. Projects (Capstone / Side / Open Source — Essential for Juniors & Private-Code Engineers)
### Project 1: {Name} | {Live URL / GitHub Repo}
- **Problem & Architecture:**
- **Stack & Tests / Verification:** (e.g., unit/integration tests, CI, AI coding workflow + verification)
- **Quantified / Observable Proof:** (e.g., test count, latency, Lighthouse, deployed users)

## 4. Prior Non-Engineering / Transferable Domain Experience (Optional)
- **{Title} — {Company} ({Domain}) | {Mon YYYY – Mon YYYY}:** {Domain fluency, customer/ticket scale, bug escalation or ops impact}

## 5. Education & Relevant Certifications
- **{Degree / Bootcamp, in the CV's language: English equivalent on an English CV} — {Institution} | {YYYY–YYYY, or no date}** *(omit high school and old/irrelevant courses; no second line in another language; if the degree level is unclear, ask once and never upgrade it)*

## 6. Verified Defendable Stack (Skills Section Target: up to 10–15; 6–9 fine for juniors)
- **Primary (top of CV, aligned with JobGlance + target JD):**
- **Secondary:**
- **Explicitly excluded (cannot defend or filler):**

## 7. Verifiable Evidence & Gaps
- **Live links:** (GitHub pinned repos, talks, articles, case studies; other families: LinkedIn recommendations, certifications, awards, references ready when asked)
- **If work code is private or zero workplace AI:** (2–3 week side-project idea using AI + tests)
- **Open `[needs verification / metric]` flags:**

## 8. LinkedIn Alignment Notes
- **Current LinkedIn URL provided?** (Yes/No — if No, generate ready-to-paste draft from this Fact Sheet)
- **Primary Specialty Headline:**
- **About voice:** (natural first person with I; Spanish About also uses natural first person)
- **Featured items to pin:**
- **Consistency checks:** (Dates/titles match CV; Experience bullets implied first person, same tense as the CV)
```

---

## 6. Example short dialogue: surfacing forgotten experience (`[Generic best practice]`)

Scenario: Mode B (polishing an existing CV) with a 15-year backend engineer whose draft says *"Maintained legacy Java services for a retail company."*

- **Agent** *(OARS reflection + Cognitive Interview context reinstatement)*:
  *"You've been keeping core retail services running for four years—that usually means a lot more than routine maintenance. Picture your busiest quarter there, like Black Friday or a big release: what was the system actually handling, and what kept breaking before you touched it?"*
- **Engineer:**
  *"Well, we processed checkout and inventory sync for about 180 stores. Checkout used to time out during promo peaks because of some old lock contention in PostgreSQL, so I rewrote the batch sync into an async queue."*
- **Agent** *(Affirmation + Quantification probe + Counterfactual)*:
  *"Rewriting live checkout sync for 180 stores under promo traffic is real production ownership—not just 'maintenance.' Do you remember how checkout latency or timeouts changed after you shipped that, or what would have happened during the next peak without it?"*
- **Engineer:**
  *"Timeouts during peak promos dropped to basically zero, and checkout p95 went from around 3 seconds to under 800 ms. Oh—and I used RabbitMQ and Docker for that, which I totally forgot to put on my CV."*
- **Agent** *(Recognition cue + core AI probe)*:
  *"Great—I'm adding PostgreSQL, RabbitMQ, and Docker to your Fact Sheet. One quick check on modern workflow: have you used AI coding tools like Claude Code, Cursor, or Copilot on recent migrations or tests?"*
- **Engineer:**
  *"Yeah, I use Cursor daily—last quarter I used it with mandatory integration tests to migrate 6 services from Java 11 to 21 in five weeks."*
- **Agent** *(Summary + Defensibility check)*:
  *"Here's what we just uncovered for your Fact Sheet:*
  - *Rewrote checkout & inventory sync for ~180 retail stores into an async queue (Java, PostgreSQL, RabbitMQ), cutting peak p95 latency from ~3s to <800ms and eliminating promo-peak timeouts.*
  - *Adopted Cursor with mandatory integration tests to migrate 6 services from Java 11 to 21 in 5 weeks.*
  *Does every number and tool here feel 100% accurate and comfortable to defend in an interview?"*
