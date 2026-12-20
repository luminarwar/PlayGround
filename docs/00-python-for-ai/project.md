# Mini project: `hn-digest` — a CLI that pulls AI stories from Hacker News

> Build this **after lessons 1–9**. Each lesson adds one piece, so you can start the skeleton
> after lesson 5 (the capstone) and grow it. Final code lives in `projects/hn-digest/`.

## Goal
A command-line tool that searches Hacker News for a keyword (e.g. `"LLM"`, `"agents"`),
keeps the stories that pass your filters and saves a clean digest as JSON and Markdown.
It uses the free [HN Search API by Algolia](https://hn.algolia.com/api) — no API key needed.

```bash
python -m hn_digest "AI agents" --min-points 50 --limit 10 --out digests/
# Saved 10 stories → digests/2026-10-01-ai-agents.json and .md
```

```mermaid
flowchart LR
    CLI[argparse<br/>keyword, filters] --> F[fetch<br/>httpx GET]
    F --> P[parse JSON<br/>→ Story dataclasses]
    P --> FL[filter & sort]
    FL --> S[save<br/>.json + .md]
```

## Requirements
- [ ] **Structure** — a package, not one file:
      `hn_digest/__init__.py`, `__main__.py` (CLI), `client.py` (HTTP), `models.py` (`Story` dataclass), `storage.py` (save files)
- [ ] **Type hints** on every function
- [ ] **`Story` dataclass** with at least: `title`, `url`, `points`, `num_comments`, `author`, `created_at`
- [ ] **CLI** with `argparse`: positional `query`; options `--min-points`, `--limit`, `--out`
- [ ] **HTTP** with `httpx`, with a timeout set
- [ ] **Error handling** — network failure or bad response prints a clear message and exits with a non-zero code (no raw traceback for expected failures)
- [ ] Handles stories with **no URL** (Ask HN posts) — link to the HN thread instead
- [ ] **`requirements.txt`** pinned, and a short `README.md` with usage
- [ ] Committed to Git with meaningful commit messages (lesson 6)

## Stretch goals
- [ ] **async** — accept several queries (`"LLM" "RAG" "agents"`) and fetch them concurrently with `httpx.AsyncClient` + `asyncio.gather` (lesson 9). Time it vs. sequential.
- [ ] `--since 2d` option using the API's `numericFilters=created_at_i>…`
- [ ] Retry with backoff when a request fails
- [ ] A `--summarize` flag stub — we'll wire it to Claude in Phase 2
- [ ] A couple of `pytest` tests for the filter and Markdown functions

## Hints
<details><summary>Hint 1 — the API call</summary>

`GET https://hn.algolia.com/api/v1/search?query=LLM&tags=story&hitsPerPage=50`
The response JSON has a `hits` list. Open the URL in a browser first and look at one hit.
</details>

<details><summary>Hint 2 — package entry point</summary>

`python -m hn_digest` runs `hn_digest/__main__.py`. Put `main()` there and end the file with
`if __name__ == "__main__": main()`.
</details>

<details><summary>Hint 3 — dict → dataclass</summary>

Write a `@classmethod` `Story.from_hit(hit: dict) -> "Story"` so all the messy dict-reading
lives in one place.
</details>

<details><summary>Hint 4 — clean exits</summary>

Catch `httpx.HTTPError` in `main()`, print to `sys.stderr`, then `sys.exit(1)`.
</details>

## Self-check questions
1. Why should a function `return` a value rather than `print` it?
2. What does `str | None` mean as a return type, and does Python enforce it?
3. When would you pick a `@dataclass` over a regular class (or a plain dict)?
4. What's wrong with `def add_tag(tag, tags=[])`? How do you fix it?
5. What's the difference between running `python storage.py` and `import storage`?
6. Why must `.env` be in `.gitignore`, and how does your code read values from it?
7. What do HTTP status codes 200, 401, 404, 429 and 500 mean? Which ones are worth retrying?
8. You fetch 5 URLs and each takes 1 second. Roughly how long does it take sequentially vs. with `asyncio.gather`? Why?
9. What's the difference between `git add`, `git commit` and `git push`?
10. Why put a timeout on every HTTP request?
