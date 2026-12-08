# public-skills

A collection of Cursor skills I use and share with the community. Grab whatever is useful for your own workflow.

## Skills

| Skill | What it does |
| --- | --- |
| [`cv-advisor`](.cursor/skills/cv-advisor/SKILL.md) | Reviews, rewrites, and builds CVs and LinkedIn profiles for software, sales, accounting and finance, customer support, and other roles. It works for candidates anywhere in the world applying to jobs anywhere: in their own country, in another country, or remote. The software track is backed by US hiring market data and a 43-CV audit; other roles use general best practices only. Includes an interview guide to surface forgotten metrics, an ATS-safe HTML/PDF resume template, and an optional step that turns the finished CV into a shareable web portfolio Page (for Grok Bot). Use it ready-made as the [Job Companion Grok Bot template](https://x.ai/bot/Xb_rIBllFUzT99ikZdSue). |
| [`human-writing`](.cursor/skills/human-writing/SKILL.md) | Writes and edits prose (posts, docs, PR descriptions, emails, chat replies) so it stays clear, specific, and free of common AI writing habits. Built from `@XCreators`' article guide, Andrej Karpathy's "80% ASD-STE100" tip, and Wikipedia's *Signs of AI writing*. |

## How to use

Copy any skill folder from [`.cursor/skills/`](.cursor/skills/) into your setup:

- For a single project, put it in `.cursor/skills/<skill-name>/`.
- To make it available across all your projects, put it in `~/.cursor/skills/<skill-name>/`.

For example, to install both skills globally:

```bash
git clone https://github.com/antonyfuentesdev/public-skills.git
mkdir -p ~/.cursor/skills
cp -R public-skills/.cursor/skills/* ~/.cursor/skills/
```

## Credits

- **Antony Fuentes**: development, research and implementation of the template. [LinkedIn](https://www.linkedin.com/in/antony-fuentes/)
- **Andreas Masis**: the tips and tricks from Telescoped LLC that inspired much of the cv-advisor guidance. [LinkedIn](https://www.linkedin.com/in/andreasmaa/)

These skills and the Job Companion template are free. If they helped you, please share them on LinkedIn, X, Instagram, Reddit or anywhere else, and tag the people above.

## Feedback

Improvement ideas, requests and advice are welcome at anthonyfuentes@mail.grokbot.com. If you use the Job Companion bot, just tell it your feedback in the chat. It will show you the email and send it from its own address once you confirm.
