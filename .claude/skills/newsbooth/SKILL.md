---
name: newsbooth
description: Research and write today's AI, startup and jobs news briefing (India + global) into newsbooth/YYYY-MM-DD.md. Run only when the user types /newsbooth.
disable-model-invocation: true
allowed-tools: WebSearch, WebFetch, Read, Write, Bash(date:*), Bash(ls:*)
---

# /newsbooth — daily briefing

Produce a well-researched 10–15 minute read (roughly 2,000–3,000 words) with 8–12 stories.

## Steps

1. **Date & dedupe.** Run `date +%F` for today's date. List `newsbooth/` and read the most recent 2–3 editions so you don't repeat stories (a real follow-up development is fine; say so).
2. **Research — the last ~48 hours** (up to 7 days if it's quiet). Run many WebSearch queries across:
   - **AI:** model / product releases, research breakthroughs, open-source, policy and regulation, big-tech moves.
   - **Startups & funding:** notable rounds, launches, acquisitions, shutdowns — global and India (e.g. Inc42, YourStory, Entrackr, TechCrunch).
   - **Jobs & careers:** hiring and layoff trends, skills in demand, notable openings or programs — India and global. Keep it general, not role-specific.
   Open the actual articles with WebFetch for anything you include. Prefer primary sources (official blogs, papers, filings) and reputable outlets. Every story needs at least one working source link; if you can't verify a claim, leave it out.
3. **Select** 8–12 stories by importance and relevance to someone learning AI engineering who is interested in startups and jobs. Balance the sections; include at least 2 India-focused stories.
4. **Write** `newsbooth/<YYYY-MM-DD>.md` using the format below. If the file exists, append a numbered suffix (`-2`).
5. **Reply in chat** with the top 3 headlines, the file path and one question worth discussing.

## Format

```markdown
# Newsbooth — <Weekday, DD Month YYYY>
> ⏱ ~<N> min read · <count> stories · Coverage: <date range>

## TL;DR
- <one line per story>

## 🤖 AI
### <Headline>
**What happened:** <3–6 sentences of facts: who, what, numbers.>
**Why it matters:** <2–4 sentences of context and implications.>
**For you:** <1–2 sentences — a skill to learn, something to try, or how it connects to the ROADMAP.>
Sources: [Outlet](url), [Outlet](url)

## 🚀 Startups & Funding
...

## 💼 Jobs & Careers
...

## 🔭 Worth watching
<2–4 short bullets: smaller signals and trends.>

## 💬 Discussion prompt
<One open question to talk through.>
```

## Rules
- Facts only from sources you actually read today; never pad with knowledge from memory.
- Mark speculation or rumours clearly as such.
- Plain, jargon-light language; briefly explain any new term the first time it appears.
