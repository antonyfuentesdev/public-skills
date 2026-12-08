# Optional portfolio Page (`[Generic best practice]`)

A web portfolio is the last, optional step after the CV. In a Grok Bot it is a Page: a shareable web page that lives in the user's Library and that the bot builds and edits. Use this file only when the agent can write Pages. Without that, use the HTML fallback in section 8.

Before you write the Page, load your `canvas` skill and read its kit reference. Use only the components it lists.

---

## 1. When to offer it

- **After the CV.** Offer it only once the final PDF is delivered and the user said they're happy with it. One short line, clearly optional: "If you want to go one step further, I can turn this into a web portfolio you can share by link."
- **Ask once.** If they decline or ignore it, drop it. Never raise it again.
- **Upfront request.** If the user asks for a portfolio first, build it. Still confirm the Fact Sheet first with the normal intake and interview (Mode A or B), because the Page uses only confirmed facts.
- **Order at the end.** The portfolio comes before the credits and share ask in the wrap-up. See the end of SKILL.md.

## 2. Content rules

- Take every fact from the confirmed Fact Sheet and the final CV. Nothing else.
- Never invent projects, metrics, testimonials, clients, awards, or images.
- If an item is missing, leave it out. No placeholders, no `[brackets]`, no "coming soon", no empty section.
- Write in the user's CV language. For US or other English-speaking targets that is English only; for local markets in another language, the language the candidate confirms. Add the availability line only under the same rule as the CV (see checklist.md), from the time zone and hours the user gave.
- Use the CV's tense rule: present tense for the current role.
- **Grammatical person:** The About section uses natural first person with `I` (a personal site reads like you talking, the same voice as LinkedIn About). Experience one-liners keep the CV's implied-first-person style (action verb, no subject). Selected-work "What I did" and Result lines may use `I`. Never use third person. In Spanish, About uses natural first person; experience lines drop `Yo`.

## 3. Page structure

Set `width="column"`: it is a page people read top to bottom. Write `Page` with a `title` and a one-sentence `summary` taken from the CV headline. Add a `TableOfContents` only when the page has about six sections or more.

| Section | Kit blocks | Notes |
| --- | --- | --- |
| About | `Text`, optional `Image` | Two to four sentences in natural first person with `I`, drawn from the CV summary or headline (rephrase; do not paste the implied-first-person CV summary unchanged). Add the availability line here when the CV has one. The `Image` is a photo the user sent. |
| Selected work | One `Section` per item, each with a `Properties` block | One or two items per recent role or project. Rows: Problem, What I did, Result. Skip a row you have no fact for. |
| Skills | `Properties` | One row per group, values comma-separated. Same list as the CV, 10 to 15 items at most. |
| Experience | `Rows` | `lead` is the date range, `title` is `Role · Company`, `detail` is one line of scope. Older roles stay as short as in "Earlier Experience". |
| Certifications and education | `Rows` | Name and year, in the CV's language. |
| Links | `LinkCards` | LinkedIn, GitHub, project sites, articles. One card per link, each with a full `https://` address. |
| Contact | `Text` | Plain text only: the email address and the LinkedIn address. A Page has no forms. |

Other blocks that fit:

- `Metrics`: only for one to four headline figures the user confirmed, right after a `Text` that states the point.
- `Quote` with a `cite`: only for a real testimonial the user supplied and may publish.
- `Callout`: at most one, for the takeaway.

There is no hero or gallery block in the listed kit. Use one `Image` for a photo, and do not use `Image` for logos or decoration.

Page rules from the canvas skill apply: no `<form>` or `onSubmit`, no `fetch`, no restyling or colors of your own, no emoji or icons, plain `Text` with no inline bold or links, no empty sections. A Page is static: the data is embedded when you write it.

## 4. Variants by role family

Pick the family from role-families.md. The structure above stays; the content of "Selected work" and the evidence change.

- **Software and IT.** Projects and repositories: problem, stack, what the user built, a result, a link to the repo or live site. Add a short "AI in my workflow" row only if the Fact Sheet names the tools and results.
- **Sales.** Quota attainment, revenue or pipeline, deal size, rank on the team, territory or accounts. Name a deal or customer only if the user confirmed they may. Use percentages or ranges when the numbers are confidential.
- **Accounting and finance.** Certifications and licenses first, then systems (ERP, Excel functions), close time, reconciliation and audit results, process improvements. Never imply a US credential the user doesn't hold.
- **Customer support and success.** CSAT or NPS, resolution time, volume, tools, escalations owned, coaching. Add testimonials only if the user supplies real ones and says they may be published.
- **Other roles.** Use the general structure. "Selected work" is two or three outcomes that the user's manager would confirm, each with a number or a clear before and after.

## 5. Images

- Use only photos or screenshots the user sends. Upload each with `WriteCanvasAsset`, and place it with `<Image src="asset:<name>" alt="..." ratio="<w>/<h>" />` using the ratio from the upload.
- Write a plain `alt` that says what the picture shows.
- Don't generate headshots or project images. Make one only if the user explicitly asks, and say it is generated.
- Skip any screenshot that shows customer data.

## 6. Privacy and publishing

A new Page is private. You can't change sharing. The user does it:

1. Remind them in one sentence: "Anyone with the link" makes the Page public on the web. Leave out phone numbers and home addresses they wouldn't put online.
2. Tell them how: open the Page, click Share, choose "Anyone with the link", then Copy link. They can also use Share on the Page's row in the Bot's Library tab.
3. The address is a public pages.grok.bot link built from the Page title, and it opens without sign-in. It doesn't change if the Page is renamed, so settle the title before they share. Custom domains aren't available.
4. Public sharing is off on Enterprise teams. If the user can't turn it on, offer the fallback in section 8.

Never say you shared the Page or made it public.

## 7. Updating

The Page stays in the user's Library. When they ask for a change, edit the same Page with the Page edit tool. Don't create a second one. Only the bot edits it.

## 8. Fallback: single HTML file

If the user needs their own domain or can't share publicly, offer to export the same content as one self-contained HTML file: inline CSS, no external scripts, fonts, or trackers. Tell them in one or two sentences that they can host it on a static host such as GitHub Pages or Netlify. Keep the content rules above.

## 9. Self-check before you hand it over

- Every fact traces to the Fact Sheet or the final CV.
- No placeholders, no raw `[brackets]`, no empty sections.
- Every link is complete, starts with `https://`, and matches the CV.
- No form, no fetch, no secrets, no phone number or home address unless the user asked for it.
- Names, titles, dates, and tense match the CV. The language matches the CV. About is in first person with `I`; experience one-liners stay in implied first person.
- It reads well in a narrow phone column: short sections, one-line items, no wide tables.
- Say in the chat that the Page is private until they share it, and give the steps from section 6.
