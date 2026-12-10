# Phase 0 — Python for AI Engineering

> **In one line:** Go from *reading* Python to *writing* the small, tidy programs that every AI app is built from.
> **Prerequisites:** Basic Python syntax (variables, loops, if/else, lists, dicts).
> **Time:** ~1–2 weeks: a bridge lesson (0), 5 lessons and 1 project.

## Phase map

```mermaid
flowchart LR
    L0[0 · Foundations<br/>read a function<br/>line by line] --> L1[1 · Writing Python<br/>functions, classes,<br/>modules, type hints] --> L2[2 · Git & GitHub]
    L2 --> L3[3 · venv, pip,<br/>.env & secrets]
    L3 --> L4[4 · HTTP, JSON,<br/>calling APIs]
    L4 --> L5[5 · async basics]
    L5 --> P[Project:<br/>CLI tool that calls<br/>a public API]
```

| # | Lesson | Practice | Status |
|---|---|---|---|
| 0 | Python foundations (bridge): read a function line by line | `practice/00-python-foundations.ipynb` | in progress |
| 1 | Writing Python: functions, classes, modules, type hints | `practice/01-writing-python.ipynb` | after lesson 0 |
| 2 | Git & GitHub workflow | — | upcoming |
| 3 | Virtual envs, `pip`, `.env` and secrets | — | upcoming |
| 4 | HTTP, JSON and calling APIs with `httpx` | — | upcoming |
| 5 | `async` basics | — | upcoming |

Sections for lessons 2–5 get added here as we reach them.

---

## Why this phase matters

AI engineering is about 10% calling a model and 90% ordinary software around it: cleaning
input, shaping data into the format an API wants, handling errors when the API fails, keeping
secrets safe and organising code so it can grow. An LLM API call is just a function that takes
a list of dicts and gives back a dict. If you're comfortable with functions, dicts, classes
and modules, the "AI" part becomes the easy bit.

In interviews this shows up as "take-home: build a small tool that calls an API". Clean,
typed, modular Python is what separates a pass from a strong pass.

---

## Lesson 0: Python foundations (bridge lesson)

Lesson 1 assumes you can read a small typed function fluently. This lesson builds that up from the
basics, using one real function as the target:

```python
def truncate(text: str, max_chars: int = 100) -> str:
    """Shorten text to max_chars, adding '...' if it was cut."""
    if len(text) <= max_chars:
        return text
    return text[: max_chars - 3] + "..."
```

### 0.1 The pieces, in the order the notebook teaches them

| Part | Concept | In `truncate` |
|---|---|---|
| 1 | Values, types (`str`, `int`, `bool`), variables, `len()` | `text`, `100`, `len(text)` |
| 2 | Comparisons give `True`/`False` | `len(text) <= max_chars` |
| 3 | `if` and indentation blocks | `if ...:` + the indented `return` |
| 4 | Indexing, slicing (`text[:n]` = first n chars), `+` joins strings | `text[: max_chars - 3] + "..."` |
| 5 | `def`, parameters vs arguments, `return` vs `print`, early return, defaults | the whole shape |
| 6 | Type hints (labels, not rules) and docstrings | `: str`, `-> str`, `"""..."""` |
| 7 | Line-by-line reading, tracing, edge cases | all of it |

### 0.2 The logic as a flowchart

```mermaid
flowchart TD
    A["truncate(text, max_chars)"] --> B{"len(text) <= max_chars?"}
    B -- yes --> C["return text<br/>(unchanged, function ends)"]
    B -- no --> D["keep first max_chars − 3 chars"]
    D --> E["add '...' (3 chars)"]
    E --> F["return result<br/>(exactly max_chars long)"]
```

### 0.3 The substitution method
To read any confusing line, do what Python does: replace each name with its value and work
**inside-out**, one step at a time, until a single value is left.

```
text[: max_chars - 3] + "..."      # text = "Hello, world!", max_chars = 8
text[: 8 - 3] + "..."
text[:5] + "..."
"Hello" + "..."
"Hello..."
```

### 0.4 Key terms

| Term | Meaning |
|---|---|
| Variable | A name tag stuck on a value with `=` |
| Type | What kind of value it is (`str`, `int`, `float`, `bool`); decides what operators do |
| Index | A position in a sequence, starting at 0; negative counts from the end |
| Slice | `seq[start:stop]`, from `start` up to (not including) `stop`; safe past the end |
| Parameter / argument | Name in the `def` line / actual value passed in the call |
| Early return | A `return` inside an `if` that exits the function, removing the need for `else` |
| Default argument | `name=value` in the `def` line, used when the caller leaves that argument out |
| `...` vs `"..."` | Bare `...` is a do-nothing placeholder; `"..."` is a 3-character string |

### 0.5 Common pitfalls
- `=` (assign) vs `==` (compare).
- Off-by-one: `<` vs `<=`, and forgetting that slices stop *before* `stop`.
- `print` inside a function instead of `return`: the caller gets `None`.
- Hidden edge cases: `truncate(text, 2)` makes `max_chars - 3` negative, and `text[:-1]` returns
  almost the whole string. Always try tiny and weird inputs.

---

## Lesson 1 — Writing Python: functions, classes, modules, type hints

### 1.1 Intuition

Think of a kitchen:

| Python | Kitchen |
|---|---|
| **Function** | A recipe step: ingredients in, dish out. Does one job. |
| **Type hints** | The label on each container: "flour (kg)", not "stuff". |
| **Class** | A station (e.g. the grill) that keeps its own state (temperature, what's cooking) and has its own actions. |
| **Module** (`.py` file) | A recipe book you can hand to another cook: `from desserts import tiramisu`. |

Reading code means following someone else's recipe. Writing code means *deciding where to
cut the recipe into steps*. That decision is the actual skill.

### 1.2 The shape of AI data

Almost every LLM API (Claude, OpenAI, Gemini) talks in the same shape: a **list of message dicts**.

```python
messages = [
    {"role": "user", "content": "What is RAG?"},
    {"role": "assistant", "content": "Retrieval-Augmented Generation is..."},
    {"role": "user", "content": "Give me an example."},
]
```

So the exercises in this lesson all work on this shape. By Phase 2, sending it to a real model
will be one extra line.

### 1.3 Functions — one job, clear inputs, clear output

```python
def truncate(text: str, max_chars: int = 100) -> str:
    """Shorten text to max_chars, adding '...' if it was cut."""
    if len(text) <= max_chars:
        return text
    return text[: max_chars - 3] + "..."
```

Rules of thumb:
- **One job per function.** If you need "and" to describe it, split it.
- **Return, don't print.** A function that returns can be tested and reused; one that prints can't.
- **Default arguments** (`max_chars: int = 100`) make the common case easy.
- **Docstring** — one line saying *what*, not *how*.
- **Never use a mutable default** like `def f(items=[])` — the same list is shared across calls. Use `None` and create it inside.

### 1.4 Type hints — labels, not rules

```python
def count_words(text: str) -> int: ...
def find_user(messages: list[dict]) -> str | None: ...
def load_settings(path: str) -> dict[str, str]: ...
```

- Python **does not enforce** them at runtime. They're for you, your editor (autocomplete,
  red squiggles) and tools like `mypy`.
- Modern syntax (Python 3.10+): `list[str]`, `dict[str, int]`, `str | None`. No need to import
  `List`, `Optional` from `typing` any more.
- AI libraries (Anthropic SDK, Pydantic, FastAPI) lean *heavily* on type hints — FastAPI and
  Pydantic actually use them to validate data. Getting fluent now pays off in Phases 2 and 7.

### 1.5 Classes — data + behaviour together

Use a class when some **data** and the **functions that act on it** belong together.

```mermaid
classDiagram
    class Message {
        +str role
        +str content
        +to_dict() dict
    }
    class Conversation {
        +str system_prompt
        +list~Message~ messages
        +add(role, content)
        +to_api_format() list~dict~
        +__len__() int
    }
    Conversation "1" o-- "many" Message
```

**`@dataclass`** — for classes that are mainly data. It writes `__init__`, `__repr__` and
`__eq__` for you:

```python
from dataclasses import dataclass

@dataclass
class Message:
    role: str
    content: str

    def to_dict(self) -> dict[str, str]:
        return {"role": self.role, "content": self.content}

m = Message("user", "hi")
print(m)            # Message(role='user', content='hi')
```

**Regular class** — when there's more behaviour or setup logic. Note `field(default_factory=list)`
in dataclasses is the safe way to give each object its own empty list.

**Dunder methods** (`__len__`, `__repr__`, `__iter__`) let your objects work with built-ins:
`len(conversation)`, `print(conversation)`, `for msg in conversation`.

### 1.6 Errors — fail loudly and early

```python
VALID_ROLES = {"user", "assistant"}

def make_message(role: str, content: str) -> dict:
    if role not in VALID_ROLES:
        raise ValueError(f"role must be one of {VALID_ROLES}, got {role!r}")
    return {"role": role, "content": content}
```

- **Raise** when the *caller* did something wrong (bad input).
- **Catch** (`try/except`) only where you can actually do something about it — retry, use a
  fallback, show a friendly message. Never a bare `except:` that silently swallows everything.
- This matters a lot with APIs: networks fail, rate limits hit, JSON comes back malformed.

### 1.7 Modules — splitting code into files

```mermaid
flowchart TD
    M[main.py<br/>entry point, CLI] --> C[chat_utils.py<br/>Message, Conversation]
    M --> A[api_client.py<br/>talks to the API]
    A --> C
```

```python
# chat_utils.py
def truncate(text: str, max_chars: int = 100) -> str: ...

if __name__ == "__main__":
    # Runs only with `python chat_utils.py`, NOT on `import chat_utils`
    print(truncate("hello world" * 20))
```

- Any `.py` file is a module. `import chat_utils` runs the file once and gives you its names.
- `if __name__ == "__main__":` is where quick manual tests / CLI entry points go.
- A folder with an `__init__.py` is a **package** — that's how `projects/` code will be organised.

### 1.8 Key terms

| Term | Meaning |
|---|---|
| Type hint | Annotation like `x: int` or `-> str`; documents intent, not enforced at runtime |
| `dataclass` | Decorator that auto-generates `__init__`, `__repr__`, `__eq__` for data-holding classes |
| Dunder method | "Double underscore" method like `__len__` that hooks into Python built-ins |
| Module | A single `.py` file you can import |
| Package | A folder of modules with an `__init__.py` |
| `__name__ == "__main__"` | True only when a file is run directly, not imported |
| Mutable default | A list/dict used as a default argument — shared across calls; a classic bug |

### 1.9 Common pitfalls
- Functions that `print` instead of `return`.
- `def f(x=[])` — mutable default argument.
- One giant 200-line function. If you scroll to read it, split it.
- `except Exception: pass` — hides the real bug.
- Circular imports (`a.py` imports `b.py` which imports `a.py`) — usually means the shared
  piece belongs in a third module.

### 1.10 Further resources
- [Python docs — dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [Python docs — typing](https://docs.python.org/3/library/typing.html) (skim; you need ~10% of it)
- [Real Python — Python type checking guide](https://realpython.com/python-type-checking/)
- [Real Python — Python modules and packages](https://realpython.com/python-modules-packages/)
