---
name: human-writing
description: Write any text people read online (blog posts, articles, social posts, newsletters, docs, PR descriptions, emails, chat replies) so it is clear, specific, honest, and pleasant to read, without the habits that make text feel machine-made. Combines reader-first craft (from @XCreators' guide to Articles on X), 80% ASD-STE100 Simplified Technical English (from Andrej Karpathy), and Wikipedia's field guide to signs of AI writing. Use whenever you draft, edit, or review prose for humans.
---

# Clear, human writing

Use this skill for any text a person will read: blog posts, long-form articles, social posts and threads, newsletters, docs, PR descriptions, commit messages, emails, and chat replies.

## Why AI text feels artificial

Language models drift toward the statistical average. Specific, unusual facts are rare in training data, and generic praise is common, so a model turns "the inventor of the first train-coupling device" into "a revolutionary titan of industry." The text gets louder about importance while the picture gets blurrier. Feedback tuning adds a layer of polite, positive, inoffensive phrasing on top.

The result has a recognizable voice: puffed-up significance, vague sources, `-ing` tails that fake analysis, the same few buzzwords, contrasts nobody asked for, lists of three, bold labels everywhere, and a recap at the end.

## The goal: fix causes, not tells

The tells are symptoms. Wikipedia's guide warns against treating them as the problem: masking them only makes the text harder to judge. A promotional `-ing` tail usually hides a claim you can't support. A hedge about "limited sources" usually hides research you didn't do. Swapping a flagged word for its synonym keeps the problem and hides the evidence.

Don't fake a human voice either. Planted typos, fancier words, a register mix you don't really use, dropping every transition word, or adding citations only to look careful all make the text worse without making it more human.

So the order of work is:

1. Know what you want to say and who it is for.
2. Say true, specific things, and only true things.
3. Say them in plain, direct language the reader can skim.
4. Then scrub the habits that remain.

Three sources shape this skill:

- Reader-first craft from `@XCreators`' *The ultimate guide to Articles on X*, applied here to every medium: purpose, a specific title and hook, structure for skimmers, a direct voice, proof after claims, hard editing, and a useful close.
- Andrej Karpathy's tip to write "80% of the way to ASD-STE100," the controlled English spec built for aircraft maintenance manuals. He softens it to 80% because the full spec is strict. It gives you plain verbs, active voice, one word per concept, short noun clusters, and short sentences.
- Wikipedia's *Signs of AI writing*, a field guide to the patterns that mark text as LLM output, plus its list of habits that are more common in human writing.

## Step 0: Plan the piece

### Purpose and reader

Before you write, answer two questions, even for a one-line reply:

- Who is this for? A developer skimming a feed on a phone, a teammate reviewing a diff, a customer deciding whether to upgrade?
- What should they think, feel, or do after reading it?

Without answers, a model dumps everything it knows. With them, you know what to leave out.

### Title and hook

Every piece has a title and a hook. In an article it is the headline and first sentence. In a social post, the first line does both jobs. In an email it is the subject line, and in a PR it is the title.

A good title is specific, makes the reader curious, and promises something useful. Curiosity should come from a real number, a failure, a mechanism, or a surprising result. Hype words ("ultimate," "game-changing") don't create curiosity; they signal filler. Use sentence case.

The first sentence should drop the reader into the problem, the claim, or the action. Skip the warm-up.

| Medium | Vague | Specific |
| --- | --- | --- |
| Blog post | Tips for better productivity in 2026 | Why I stopped using a to-do list after 8 years |
| Technical essay | Thoughts on database compaction | How a ring-buffer log cut our p99 reads from 42 ms to 6 ms |
| Docs | Caching overview and configuration | Configure the read cache to stop upstream 429 errors |
| PR title | Update retry logic and improve error handling | Cap worker retries at 3 and surface upstream 429s |
| Email subject | Quick update on Q3 database migration | Decision needed by Friday: billing DB cutover on Aug 12 or 19 |
| Social post | Here are some thoughts on clearer LLM prose. | Ask your LLM to write "80% of the way to ASD-STE100" when its prose gets wordy. |

Every number in a title must be real. The XCreators guide's sample headline, "Why 95% of productivity advice fails," only works if you can back the 95%.

### Earn and keep attention

These rules adapt MrBeast's advice on winning attention (via @0xHvdes on X) to writing. They push for more pull, never for less truth. Every rule above still applies.

1. The hook is a promise. The title or first line sets what the reader expects. Pay it off within the first two or three sentences, or the reader feels tricked and leaves.
2. Pick the version with the most at stake, as long as it's true. "I deleted my to-do list after 8 years" pulls harder than "Thoughts on to-do lists." "I Survived" beats "I Spent." Sharpen with a stronger true verb, a real number, or a real consequence, never with hype words or invented extremes.
3. Front-load the best thing. Most readers leave in the first two lines. Open with the most surprising true fact, result, or moment, and put context after it.
4. Show, don't announce. After the hook, don't tell the reader what the piece will cover. Start giving it to them.
5. Re-engage in long pieces. In a blog post, newsletter, or thread, add a new surprise, number, example, or short story every few paragraphs so the middle doesn't sag. Put long explanations in the back half, after the reader is invested.
6. Escalate, then end hard. Order points from good to best so the stakes rise as the reader goes. Stop at the payoff. Don't signal the ending or wind down.
7. Include one detail only you could write. A firsthand story, a real screenshot, a number from your own work, or a result nobody else has. This is what separates the piece from everything else in the feed.

## Step 1: Get the content right

### Never invent anything

The rules below push you toward numbers, named sources, and firsthand stories. That pressure is dangerous for a model, because a made-up specific reads better than an honest generality and is far worse.

- Use only numbers you measured or read, sources you opened, quotes you can point to, and stories that happened.
- If you lack evidence, cut the claim or say plainly what you don't know.
- Don't invent links, studies, DOIs, ISBNs, statistics, product features, API names, config keys, or quotes.
- Check that every link works and supports the exact sentence it follows.
- For a precise claim from a book, give the page or another locator. List only references you cite in the text, and cite only references you list.
- Don't credit your own interpretation to a named person ("Ebert highlighted the film's lasting influence") unless they said it.

### Show, then stop

State what happened, how it works, or what changed, and let the reader judge how much it matters. Follow each claim right away with its proof: a number, a short true story, a before/after, a command, a screenshot, or a link.

Cut sentences whose only job is to announce importance: *stands as a testament to*, *a pivotal moment*, *underscores the importance of*, *reflects broader trends*, *the evolving landscape*, *left an indelible mark*, *sets the stage for*, *sparked debate about*. Cut the hedge-then-puff move too: "Though it saw limited use, it contributed to the broader history of..."

Don't prove something matters by listing where it was covered ("featured in leading national outlets," "maintains an active social media presence"). Report what the coverage said.

Keep the tone neutral. Newer models are subtly positive instead of loudly superlative, so check for quiet promotion: *vibrant*, *rich*, *profound*, *nestled*, *boasts*, *showcasing*, *commitment to*, *natural beauty*, *in the heart of*. A rewrite that claims to remove promotional tone often adds new promotion; reread it.

Honest superlatives are fine when true. "The only Rust compiler written in Go" is a fact. "A groundbreaking compiler" is a sales pitch.

### Cut `-ing` tails that fake analysis

Models attach a present-participle clause to the end of a factual sentence to suggest depth: *..., highlighting*, *..., underscoring*, *..., emphasizing*, *..., ensuring*, *..., reflecting*, *..., symbolizing*, *..., contributing to*, *..., fostering*, *..., showcasing*, *..., enhancing*, *..., encompassing*.

Delete the tail. If the consequence is real, give it its own sentence with a real verb and real evidence.

- AI: "The station added two tracks in 2024, facilitating passenger movement and contributing to regional development."
- Human: "The station added two tracks in 2024. Peak-hour capacity rose from 18 to 26 trains."

### Name relationships and sources directly

Replace *associated with*, *in connection with*, and *connected to* with the actual role or action.

- AI: "Doe was associated with leadership of Acme in connection with its infrastructure overhaul."
- Human: "Doe became CEO of Acme in 2017 and led its infrastructure overhaul."

Don't hide behind vague authorities: *experts argue*, *observers have noted*, *industry reports suggest*, *widely interpreted as*, *of interest to researchers*. Don't call one source "several publications," and don't write "such as" before a list you know is complete. Name the person or study, or state the fact.

### Cut throat-clearing and hedges

- No meta-openers: "In this article, we will explore," "Let's dive in," "Here's what nobody tells you," "Let me be clear."
- No didactic warnings: "It's important to note that..."
- No source disclaimers: "While specific details are limited in available sources...," "Based on available information," "In the provided sources." These usually come right before a guess ("the region likely supports..."). Say once, plainly, what is unknown, and don't fill the gap with speculation or filler ("maintains a low profile" in place of a missing biography).
- No corrective framing: "[claim] should be understood as X rather than Y," "this does not by itself establish," "should not be confused with" (unless readers really do confuse the two).
- No "challenges and future outlook" formula: "Despite its promise, X faces several challenges... Despite these challenges, X is well positioned to..." Mentioning limits is good. State them concretely, where they apply.

### Drop the assistant voice

Text written by a chatbot often keeps talking to the person who prompted it. None of this belongs in published text, an email, or a reply:

- "Here's a draft," "Here's a template you can customize," "Would you like me to turn this into...?"
- "I hope this helps," "Let me know if you'd like any changes," "Is there anything else...?"
- "Great question!", "Certainly!", "Of course!", "You're absolutely right!"
- "I have carefully reviewed," "I apologize for any inconvenience," "If there are specific issues, please point them out."
- "I hope this message finds you well."
- "As an AI language model," "As of my last knowledge update," "I can't do X, but I can..."
- Notes meant for the requester left inside the deliverable: "Delete this section before publishing," "Add your link here."

### End with something useful

Don't end with a recap ("In summary," "In conclusion," "Overall") or engagement bait ("Thoughts?", "Drop your take below"). The XCreators guide suggests closing with a summary. A recap at the bottom is one of the oldest AI tells, so put a one-to-three-sentence TL;DR at the top of long pieces instead.

How to end, by type:

- Reference docs and short answers: stop after the last fact.
- Articles, posts, newsletters, emails: give one thing the reader can try now, state the decision or next step you need, or ask a specific question that invites real experience ("Has anyone run this on NVMe drives above 80% full?").

## Step 2: Write it plainly

### Talk like a person

The XCreators guide puts it well: once writing tries to sound "professional," it usually turns boring. Write the way you'd explain it to a smart friend.

- Say "you" to the reader. It forces active verbs and keeps you concrete.
- Mixing registers is human. A precise number next to a candid aside ("We tried X first. It fell over at about 10k requests per second.") reads like a person. Uniform corporate neutrality reads like a model.
- Keep your personality across pieces so returning readers recognize you.
- Avoid stock phrases that pose as voice: *move the needle*, *game-changer*, *at the end of the day*, *here's the thing*.

The XCreators guide's own "good" example shows how easily voice turns into cliché: "You need to stop doing everything — focus on the 3 things that actually move the needle." The direct "you" is right; the dash, the three things, and "move the needle" are habits. A plainer version: "Stop trying to finish every item on your list. Pick the one task that unblocks today's release and finish it first."

### Use plain words

Prefer the short, concrete word. Most of these swaps come from the ASD-STE100 dictionary; `wrote`, `moved`, and `tried` come from Wikipedia's notes on what humans write; the rest are common plain-language swaps.

| Inflated | Plain |
| --- | --- |
| utilize, leverage | use |
| commence, initiate | start, begin |
| prior to / subsequent to | before / after |
| ensure | make sure |
| replenish | fill |
| approximately | about |
| in order to | to |
| authored, relocated, attempted | wrote, moved, tried |
| facilitate | help, let |
| demonstrate | show |
| sufficient, additional | enough, more |
| close (meaning near) | near |
| passed away | died |

ASD-STE100 also gives each word one meaning. If "close" is your verb, don't also use it to mean "near."

### Say "is" and "has"

Models avoid plain `is`, `are`, and `has`, and AI copyedits remove them from human text. Watch for: *serves as*, *stands as*, *functions as*, *represents*, *marks*, *holds the distinction of being*, *boasts*, *features*, *offers*, *ventured into X as*, *began his career as*, and openings like "X refers to..."

- AI: "Gallery 825 serves as the association's exhibition space and features four separate rooms."
- Human: "Gallery 825 is the association's exhibition space. It has four rooms."

### Use the same word for the same thing

Models cycle synonyms to avoid repetition. Readers then wonder whether "the worker," "the execution node," and "the processing agent" are three different things. If the thing hasn't changed, the word shouldn't either.

### Drop the AI vocabulary

One of these words can be chance. Several in one piece give the text a chatbot voice. They change with each model generation, so treat the list as examples:

- 2023 to 2024 era: *delve*, *tapestry*, *testament*, *underscore* (figurative), *pivotal*, *crucial*, *intricate*, *interplay*, *vibrant*, *boasts*, *bolstered*, *garner*, *meticulous*, *enduring*, *landscape* (abstract), *valuable*, *key* (as an adjective), *deep dive*, and empty sentence openers *Additionally,* *Notably,* *Consequently,*
- 2024 to 2025 era: *align with*, *resonate with*, *enhance*, *fostering*, *highlighting*, *showcasing*, *robust*, *seamless*, *groundbreaking*, *renowned*
- 2026 era: *leverage*, *multifaceted*, *prioritize*, *practical*, *dependable*, *steady*, *quietly*, *universally*, *echoed*, *clearer*, "why this matters"
- Grok-style pseudo-science: *empirical*, *causal*, *correlate* when no study is involved

Read the list literally. A flagged word doesn't make its synonyms suspect, and literal meanings are fine (an `underscore` character, a `key` in a database).

### Skip negative contrasts and automatic triples

Models frame ordinary points as corrections of a mistake the reader never made: "It's not just X, it's Y," "Not only X but also Y," "It's not X. It's Y.," "No X, no Y, just Z," "Y rather than X." The pattern can also span two sentences: "He came from a famous family. His life, however, took a different path." Say what the thing is or does. Keep a contrast only when readers hold that exact misconception.

- AI: "The cache isn't just a speed boost. It's a shield that protects upstream APIs."
- Human: "The cache cuts read latency and keeps upstream calls under the rate limit."

Don't group things in threes by reflex ("fast, reliable, and scalable"). Use the number of items the facts give you. One exact adjective usually beats three vague ones.

### Keep sentences clean (80% ASD-STE100)

- Active voice and simple tenses. Use the imperative for instructions ("Close the valve"). Avoid passive voice in instructions and progressive forms ("is closing") where a simple tense works.
- One instruction per instruction sentence, at most about 20 words. Descriptive sentences stay at 25 words or fewer.
- Noun clusters of three words at most. "Regional statistical independence governance framework" becomes "the framework for independent regional statistics."
- Keep articles (`the`, `a`). Dropping them to sound terse makes text ambiguous.

The other 20% is rhythm. Recent models cap every sentence at 8 to 20 words with only periods and commas, which sounds like a telegraph. Mix a long explanatory sentence with a short verdict. Like this.

### Cut filler, keep honest qualifiers

The XCreators guide says to cut "very," "really," and "in order to." Wikipedia notes that humans use qualifiers and the odd wordy phrase more than models do. Both are right:

- Cut padding that carries no meaning: *in order to*, *due to the fact that*, *basically*, *actually*, and "very fast" where you could write "6 ms."
- Keep qualifiers that carry honest uncertainty or degree: *tends to*, *often*, *roughly*, *perhaps*, and a plain "very" when no number exists.
- An occasional "the fact that" or "as a result of" is normal. A page of them is not.

## Step 3: Shape it for the screen

### Structure for skimmers

People skim before they read, especially on a phone.

- One idea per paragraph. Two to four lines on screen; never more than six sentences.
- In long pieces, a descriptive sentence-case subheading every three to five paragraphs. No subheadings in short posts, emails, or replies.
- Use a list when items are truly parallel or sequential. Write explanations as paragraphs. Keep every item in one list the same form: all phrases or all full sentences.
- Avoid the bullet-plus-bold-label pattern (`- **Label:** text`) for explanations. Reference glossaries are the exception.
- Use a table when there are several rows and columns to compare. Two or three facts belong in a sentence.

### Spend bold carefully

The XCreators guide recommends bolding the main insight in most sections. Wikipedia lists scattered bold as an AI tell. The compromise:

- Short text (posts, replies, short emails, PRs): no bold.
- Long articles and guides: at most one bolded full sentence per major section.
- Docs: bold only UI labels and warning labels. Put commands in code formatting.
- Never bold scattered phrases mid-sentence.

### Match the format to the medium

- Don't use Markdown where it won't render: plain-text email, X posts, many comment boxes. Asterisks and pound signs show up as junk.
- Don't repeat the title as a heading when the medium already shows it (an X Article, an email subject, a PR title).
- Don't skip heading levels, don't add headings that only contain other headings, and don't put a horizontal rule between every section.
- No decorative emoji on headings or bullets. No paired "X and Y" headings ("Challenges and opportunities," "Awards and recognition").
- Use one quote style throughout, straight or curly, and one English variety (US or UK).
- Don't paste markup from another system: a wikitext fence, `##` headings where Markdown won't render, or leftover template syntax.

### Punctuate like a person

Models used to overuse spaced em dashes for punch. Newer models are tuned to avoid them and fall back on periods and commas alone, which is its own tell. Use colons to introduce, parentheses for asides, semicolons to join close clauses, and a dash only now and then. Claude-family models still use more dashes than professional writers; if that's you, aim for one or none per piece.

### Use visuals when prose is the wrong tool

Karpathy ranks the options from least to most digestible: prose, then a diagram, then an interactive HTML page, then a custom explainer video. When prose makes the reader assemble a structure in their head (a system, a timeline, a comparison), use a chart, diagram, table, screenshot, or embedded example. For articles, pick a header image that relates to the content.

### Scrub artifacts before publishing

Search the draft and remove:

- Chatbot citation debris: `oaicite`, `contentReference`, `turn0search`, `attributableIndex`, `[cite: 1]`, `(start_span)`, `grok_card`, `【12†L4-L9】`, `[attached_file:1]`, `[web:1]`, `:::writing`, stray `↩`.
- Tracking parameters: `utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com`.
- Placeholders: `[Your Name]`, `[Insert link]`, `INSERT_`, `(Add URL here)`, `2026-XX-XX`.
- Text cut off mid-sentence.

## Step 4: Calibrate to the medium

### Blog posts, articles, newsletters

- Open inside the problem: the bug, the number, the observation, the tension. Never "In today's fast-moving world."
- First and second person. Precise facts mixed with candid asides.
- Let logic carry the transitions; you rarely need *Furthermore* or *Moreover*.
- TL;DR at the top if the piece is long.
- On social platforms: post a short teaser or excerpt that links to the full piece, answer early replies with substance, and reshare evergreen pieces when the news makes them relevant again.

### Social posts and threads

- The first line is the title. Put the sharp claim, number, or tactic there.
- One concrete idea with proof beats a thread of generic takeaways.
- No poetic one-line fragments ("That's it. That's the whole thing."), no fake-profound endings ("The future isn't coming. It's already here."), no colon reveals ("The best part: it learns."), no emoji bullets, no "Thoughts?"
- Plain text only. No Markdown.

### Docs and guides

- Closest to ASD-STE100: about 85 to 90%.
- Keep instructions and descriptions apart. Instructions start with a verb and do one thing: "Make sure the reservoir is full before you start the engine." Descriptions use the simple present: "The pump supplies fuel when the switch is on."
- Warnings: put the command first, then the risk. Use WARNING for risk of injury and CAUTION for risk of damage to equipment or data. "WARNING: Do not touch the brake unit until it is cool. Hot parts can cause injury."

### Emails, PRs, commits, chat replies

- Put the decision, deadline, or change in the subject, title, or first line.
- Chat: answer in the first sentence. No greeting ritual, no flattery, no sign-off.
- Emails: short paragraphs. End with the next step and who owns it.
- PRs and commits: describe what changed in behavior and why, then show proof (test output, numbers, a screenshot).
- Change summaries describe the change, not the virtue of the process. Cut "refined for clarity and flow," "ensured adherence to best practices," "improved readability," "addressed reviewer feedback." Don't list what you preserved or avoided unless a reviewer would assume otherwise. Don't assert that the work "meets all standards" or is "fully tested." Show the output.
  - AI: "Refined the retry logic for robustness while preserving existing behavior, ensuring compliance with best practices."
  - Human: "Cap retries at 3 (was unlimited). Exhausted jobs go to `webhook_dlq`."

## Step 5: The edit pass

The first draft is for you. The second is for the reader. Before you publish anything, go through this list:

1. Purpose: does every paragraph serve the reader you named? Does the title or first line make a specific claim?
2. Attention: does the opening promise get paid off in the first few sentences? Is the strongest true fact up front, do the points escalate, is there one detail only you could write, and does a long piece re-engage the reader in the middle?
3. Truth: is every number, quote, link, and story real and checked? Delete anything you made up.
4. Proof: does each claim have evidence right after it? Add it or cut the claim.
5. Length: cut 20 to 30%. Remove throat-clearing, repetition, and padding. Keep honest qualifiers.
6. Habits: remove `-ing` tails, *serves as* / *boasts* / *features*, negative contrasts, reflex triples, vague attribution, and AI vocabulary. Check that one thing has one name.
7. Voice: delete assistant phrases ("I hope this helps," "Here's a draft") and any notes meant for the requester.
8. Shape: short paragraphs, sentence-case headings, the bold budget, Markdown only where it renders, no artifacts or placeholders.
9. Ending: no recap, no bait. A next step, a specific question, or just the last fact.
10. Overcorrection: did scrubbing make it stiff? Put back plain "is" and "has," honest superlatives, a natural qualifier, varied punctuation, and sentences of different lengths.
11. Read it aloud. Rewrite any sentence that makes you run out of breath, trip over stacked nouns, or sound like a press release.

## Examples

The numbers and names below are illustrative. In real writing, use only facts you have.

### Blog post

Before:

> **Tips for Better Storage Engine Performance in 2026**
>
> The 2026 storage engine rewrite marked a pivotal moment in the evolution of our database architecture. It's not just a performance upgrade — it's a fundamental shift in how we handle compaction, underscoring our dedication to low-latency workloads. Observers have noted that despite its promising throughput, the new engine faces several challenges in high-churn environments. In conclusion, storage architecture remains crucial.

After:

> How a ring-buffer log cut our p99 reads from 42 ms to 6 ms
>
> In March we replaced leveled compaction with a ring-buffer log. On our production cluster, p99 read latency dropped from 42 ms to 6 ms.
>
> It costs disk. Workloads that overwrite the same keys every few seconds use about 18% more storage until the background cleaner catches up, so check your free space before you switch.

### Social post

Before:

> 🚀 Ever wondered how to get clearer outputs from LLMs? It's not about longer prompts — it's about smarter constraints!
> - 🎯 **Precision**: Leverage controlled specifications to foster clarity.
> - 🧠 **Visuals**: Utilize diagrams to showcase intricate architectures.
> - ✨ **Interactivity**: Empower your workflow with bespoke web apps.
>
> In conclusion, as AI evolves, our role shifts toward oversight. Thoughts?

After:

> Ask your LLM to write "80% of the way to ASD-STE100" when its prose gets wordy.
>
> ASD-STE100 is the controlled English spec written for aircraft maintenance manuals. It forces active voice, one meaning per word, and plain verbs ("use," not "utilize"). At 80% it strips the fluff without reading like a checklist.
>
> If it's still tangled, ask for a diagram instead.

### Email

Before:

> Subject: Update on Webhook Retry Logic
>
> I hope this message finds you well. I am writing to share an update regarding our webhook delivery pipeline. We have implemented a comprehensive overhaul of the retry mechanism in order to foster greater reliability and ensure seamless delivery. This isn't just a bug fix; it's a foundational improvement. Please let me know your thoughts!

After:

> Subject: Webhook retries now stop after 3 attempts; review by Thursday
>
> Failed webhooks used to retry forever and tie up workers during outages. They now retry 3 times (5 s, 30 s, 5 min), then move to `webhook_dlq`. Replaying Tuesday's outage in staging, queue depth stayed under 120 jobs; before the change it hit 10,000.
>
> Can you review `retry_policy.go` by Thursday? I'll turn on the dead-letter alert after that.
