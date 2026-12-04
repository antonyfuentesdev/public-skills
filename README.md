# public-skills

A collection of Cursor skills I use and share with the community. Grab whatever is useful for your own workflow.

## Skills

| Skill | What it does |
| --- | --- |
| [`cv-advisor`](.cursor/skills/cv-advisor/SKILL.md) | Reviews, rewrites, and builds software engineer CVs and LinkedIn profiles, especially for LATAM developers applying to US and remote roles. Backed by US hiring market data, a 43-CV audit, an interview guide to surface forgotten metrics, and an ATS-safe HTML/PDF resume template. |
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
