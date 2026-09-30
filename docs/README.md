# docs — Learning Hub

One folder per topic, numbered in the order we learn them:

```
docs/
├── 01-llm-basics/
│   ├── notes.md        # theory, diagrams, key terms, resources
│   ├── practice/       # Jupyter notebooks (01-xxx.ipynb, 02-xxx.ipynb …)
│   └── project.md      # mini project spec + self-check questions
└── 02-…/
```

## Starting a new topic
```bash
cp -r docs/_template docs/NN-topic-name
```
Or just say "let's learn X" and Claude sets it up.

## Workflow
1. **Read** `notes.md`. Ask questions freely; answers that help get added back to the notes.
2. **Practice** in `practice/`. Notebooks come with `# TODO` cells to fill in; Claude reviews the attempt.
3. **Build** the mini project in `project.md`. Good ones move to `projects/`.
4. **Self-check**: answer the questions without looking.
5. **Log** a line in `journal.md` and tick the box in `ROADMAP.md`.
