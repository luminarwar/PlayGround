# Phase 0 — Python for AI Engineering

> **In one line:** Go from *reading* Python to *writing* the small, tidy programs that every AI app is built from.
> **Prerequisites:** Basic Python syntax (variables, loops, if/else, lists, dicts).
> **Time:** ~3–4 weeks: a bridge lesson (0), 9 lessons and 1 project. Functions and OOP get the most time and the most practice.

## Phase map

```mermaid
flowchart LR
    L0[0 · Foundations<br/>read a function<br/>line by line] --> L1[1 · Functions<br/>in depth]
    L1 --> L2[2 · OOP 1<br/>classes & objects<br/>from zero]
    L2 --> L3[3 · OOP 2<br/>dunders, property,<br/>dataclasses]
    L3 --> L4[4 · OOP 3<br/>inheritance &<br/>composition]
    L4 --> L5[5 · Capstone<br/>errors, modules,<br/>chat_utils]
    L5 --> L6[6 · Git & GitHub]
    L6 --> L7[7 · venv, pip,<br/>.env & secrets]
    L7 --> L8[8 · HTTP, JSON,<br/>calling APIs]
    L8 --> L9[9 · async basics]
    L9 --> P[Project:<br/>CLI tool that calls<br/>a public API]
```

| # | Lesson | Practice | Status |
|---|---|---|---|
| 0 | Python foundations (bridge): read a function line by line | `practice/00-python-foundations.ipynb` | in progress |
| 1 | Functions in depth | `practice/01-functions.ipynb` | ready |
| 2 | OOP 1: classes and objects from zero | `practice/02-oop-classes-objects.ipynb` | to build |
| 3 | OOP 2: making classes feel like Python | `practice/03-oop-in-depth.ipynb` | to build |
| 4 | OOP 3: inheritance and composition | `practice/04-oop-inheritance-composition.ipynb` | to build |
| 5 | Capstone: functions, classes, errors, modules, type hints | `practice/05-writing-python.ipynb` | ready |
| 6 | Git & GitHub workflow | — | upcoming |
| 7 | Virtual envs, `pip`, `.env` and secrets | — | upcoming |
| 8 | HTTP, JSON and calling APIs with `httpx` | — | upcoming |
| 9 | `async` basics | — | upcoming |

Sections for lessons 6–9 get added here as we reach them.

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

Everything after this assumes you can read a small typed function fluently. This lesson builds that
up from the basics, using one real function as the target:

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

## How practice works in lessons 1–4

Functions and OOP are learned by doing many small reps, so these lessons are exercise-heavy
(20–30 exercises each). OOP is taught **from zero**: no class is used in an example before the
lesson that explains it.

| Mark | Exercise type | What you do |
|---|---|---|
| 🔮 | Predict | Guess the output in a comment, then run |
| ✏️ | Write | Fill in a `# TODO`; a ✅ check cell tells you if it's right |
| 🐛 | Bug hunt | Find and fix one small mistake |
| 🔁 | Refactor | Rewrite working but messy code (e.g. loose dicts → a class) |
| 🧠 | From memory | Rewrite something without scrolling up |
| ⭐ | Challenge | Optional and harder |

Each notebook goes **warm-up → core → challenge → extra reps**, and ends with a mini-build and
self-check questions. Examples start with everyday things (counters, bank accounts, to-do lists)
and move to AI-shaped data (chat messages, token budgets, fake model providers).

---

## Lesson 1: Functions in depth

Goal: write functions without thinking about the syntax, and know how to split a task into them.
45 exercises: 10 parts, a mini-build and 8 extra reps.

| Part | Topic | Example exercises |
|---|---|---|
| 1 | Why functions: stop repeating yourself | 🔁 turn 3 copy-pasted blocks into one function |
| 2 | Parameters: positional, keyword, defaults, the order rules | 🔮 which calls work and which raise errors |
| 3 | `return`: one value, several values (tuples + unpacking), `None`, early return | ✏️ `min_max(numbers)` returns both at once |
| 4 | Scope: local vs global, why functions shouldn't change globals | 🔮 "what does `x` print now?" |
| 5 | Functions + loops + collections: count, filter, transform, find | ✏️ `count_by_role(messages)`, `longest_message(messages)` |
| 6 | Small functions calling small functions; pure functions vs side effects | 🔁 split one 30-line function into four |
| 7 | Functions are values: pass a function in, `sorted(key=...)`, `lambda` | ✏️ sort messages by length, then by role |
| 8 | `*args` and `**kwargs`, enough to read SDK calls like `create(**params)` | 🔮 what's inside `args` and `kwargs` |
| 9 | Mutation traps: changing a list that was passed in, the mutable default bug | 🐛 a function that quietly edits the caller's list |
| 10 | Testing your own functions with `assert` | ✏️ write your own check cell for an earlier exercise |

**Mini-build — `textkit`:** a handful of text helpers (`clean`, `word_count`, `top_words`,
`estimate_tokens`, `chunk_text`). `chunk_text` returns in Phase 3: RAG starts by splitting
documents into chunks.

### 1.1 Key terms

| Term | Meaning |
|---|---|
| Positional / keyword argument | Filled by position (`f("RAG")`) / by name (`f(topic="RAG")`) |
| Tuple | An unchangeable sequence like `(7, 12)`; how `return a, b` hands back two values |
| Unpacking | `low, high = min_max(nums)`: one name per item of the tuple |
| Scope | Where a name can be seen; names made inside a function are local to that call |
| Pure function | Output depends only on inputs; changes nothing outside itself |
| Side effect | Printing, writing files, changing a passed-in list, calling an API |
| `lambda` | A one-line function with no name: `lambda m: len(m["content"])` |
| `key=` | A function `sorted`/`max`/`min` call on each item to decide the order |
| `*args` / `**kwargs` | In a `def`: collect extra positional args (tuple) / keyword args (dict). In a call: unpack |

### 1.2 Common pitfalls
- Forgetting `return`: the caller gets `None`. An `if` with a `return` but no fallback also returns `None`.
- A default parameter before a non-default one: `SyntaxError`.
- Expecting `x = ...` inside a function to change an outside `x`. It makes a new local instead.
- `sorted(items, key=len())`: pass the function (`len`), don't call it.
- Changing a list that was passed in (`.append`, `.insert`) when you meant to return a new one.
- `def f(items=[])`: one list shared across every call. Default to `None`.

## Lesson 2: OOP 1 — classes and objects from zero (plan)

Goal: understand what an object is, write a class with `__init__`, attributes and methods, and
read `self` without confusion. ~25 exercises.

```mermaid
flowchart LR
    C["class BankAccount<br/>(the blueprint)"] -->|"BankAccount('Asha', 500)"| O1["object 1<br/>owner='Asha'<br/>balance=500"]
    C -->|"BankAccount('Ravi', 0)"| O2["object 2<br/>owner='Ravi'<br/>balance=0"]
```

| Part | Topic | Example exercises |
|---|---|---|
| 1 | The problem: three accounts as loose dicts + functions gets messy | 🔁 spot what keeps going wrong in the dict version |
| 2 | You already use objects: `"hi".upper()`, `nums.append(4)`, `type()`, `dir()` | 🔮 which of these are methods? |
| 3 | Class = blueprint, object (instance) = the thing made from it | ✏️ make two objects, check `isinstance` |
| 4 | `__init__` and attributes: each object's starting data | ✏️ `Rectangle(width, height)` |
| 5 | `self` demystified: `acc.deposit(100)` is `BankAccount.deposit(acc, 100)` | 🔮 trace `self` through a method call |
| 6 | Methods that read state, change state or return new values | ✏️ `deposit`, `withdraw` (refuse overdrafts), `area`, `perimeter` |
| 7 | Every object has its own state; class attributes vs instance attributes | 🐛 the shared-list class attribute bug |
| 8 | Printing objects nicely: `__str__` and `__repr__` | ✏️ make `print(acc)` readable |
| 9 | Objects in lists, objects that hold lists | ✏️ `TodoList` of `Task` objects |

Exercise ladder: `Counter` → `Rectangle` → `BankAccount` → `Student` (grades, average) →
`TodoList` → `ChatMessage` → `TokenBudget`.

**Mini-build — `Deck` of flashcards:** `Flashcard` and `Deck` classes; add cards, run a quiz,
track your score.

## Lesson 3: OOP 2 — making classes feel like Python (plan)

Goal: make your objects work with `len()`, `==`, sorting and `for`, protect their data, and use
`@dataclass` once you know what it writes for you. ~20 exercises.

| Part | Topic | Example exercises |
|---|---|---|
| 1 | Dunder methods: `__len__`, `__eq__`, `__lt__`, `__contains__`, `__getitem__`, `__iter__` | ✏️ `len(playlist)`, `song in playlist`, `sorted(songs)` |
| 2 | Encapsulation: `_name` convention, validating in `__init__` | 🐛 an object that lets itself get into a broken state |
| 3 | `@property`: computed and read-only attributes | ✏️ `Rectangle.area` without brackets |
| 4 | `@classmethod` alternative constructors (`from_dict`) and `@staticmethod` | ✏️ `Story.from_hit(dict)`, used again in the Phase 0 project |
| 5 | `@dataclass`: write `__init__`/`__repr__`/`__eq__` by hand first, then let Python do it | 🔁 shrink a 25-line class to 6 lines |
| 6 | `field(default_factory=list)`, `frozen=True`, `__post_init__` validation | 🐛 dataclass with a shared default list |
| 7 | Choosing: dict vs dataclass vs regular class | 🔮 pick one for five scenarios, with a reason |

## Lesson 4: OOP 3 — inheritance and composition (plan)

Goal: reuse code with inheritance, swap parts with polymorphism, and read the class-based code in
real AI libraries. ~20 exercises.

```mermaid
classDiagram
    class FakeModel {
        +name: str
        +generate(prompt) str
    }
    class EchoModel
    class ShoutModel
    class ChatBot {
        +model: FakeModel
        +history: list
        +ask(text) str
    }
    FakeModel <|-- EchoModel : is-a
    FakeModel <|-- ShoutModel : is-a
    ChatBot o-- FakeModel : has-a
```

| Part | Topic | Example exercises |
|---|---|---|
| 1 | Inheritance ("is-a"): base class and subclass | ✏️ `SavingsAccount(BankAccount)` that adds interest |
| 2 | Overriding methods and `super().__init__()` | 🐛 subclass that forgot `super().__init__()` |
| 3 | Polymorphism: same method name, different classes | ✏️ `EchoModel`, `ShoutModel`; one loop calls `.generate()` on each |
| 4 | Abstract base classes (light): forcing subclasses to implement a method | 🔮 what happens when you instantiate the base |
| 5 | Custom exceptions are classes: `class RateLimitError(Exception)` | ✏️ raise and catch your own error |
| 6 | Composition ("has-a"), and why it is often the better choice | 🔁 swap a `ChatBot`'s model without touching `ChatBot` |
| 7 | Reading real library code | 🔮 explain each line of `client.messages.create(...)`, `class Net(nn.Module)` with `super().__init__()` and `forward`, `class Invoice(BaseModel)` |

**Mini-build — multi-provider chatbot:** a `ChatBot` that works with any fake model. This becomes
real in Phase 2, when one of the "models" calls Claude.

---

## Lesson 5 — Capstone: functions, classes, errors, modules, type hints

> Lessons 1–4 teach functions and OOP in depth. This lesson pulls them together with errors and
> modules, using the chat-message format. Sections 5.3 and 5.5 are quick recaps by now.

### 5.1 Intuition

Think of a kitchen:

| Python | Kitchen |
|---|---|
| **Function** | A recipe step: ingredients in, dish out. Does one job. |
| **Type hints** | The label on each container: "flour (kg)", not "stuff". |
| **Class** | A station (e.g. the grill) that keeps its own state (temperature, what's cooking) and has its own actions. |
| **Module** (`.py` file) | A recipe book you can hand to another cook: `from desserts import tiramisu`. |

Reading code means following someone else's recipe. Writing code means *deciding where to
cut the recipe into steps*. That decision is the actual skill.

### 5.2 The shape of AI data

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

### 5.3 Functions — one job, clear inputs, clear output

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

### 5.4 Type hints — labels, not rules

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

### 5.5 Classes — data + behaviour together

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

### 5.6 Errors — fail loudly and early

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

### 5.7 Modules — splitting code into files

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

### 5.8 Key terms

| Term | Meaning |
|---|---|
| Type hint | Annotation like `x: int` or `-> str`; documents intent, not enforced at runtime |
| `dataclass` | Decorator that auto-generates `__init__`, `__repr__`, `__eq__` for data-holding classes |
| Dunder method | "Double underscore" method like `__len__` that hooks into Python built-ins |
| Module | A single `.py` file you can import |
| Package | A folder of modules with an `__init__.py` |
| `__name__ == "__main__"` | True only when a file is run directly, not imported |
| Mutable default | A list/dict used as a default argument — shared across calls; a classic bug |

### 5.9 Common pitfalls
- Functions that `print` instead of `return`.
- `def f(x=[])` — mutable default argument.
- One giant 200-line function. If you scroll to read it, split it.
- `except Exception: pass` — hides the real bug.
- Circular imports (`a.py` imports `b.py` which imports `a.py`) — usually means the shared
  piece belongs in a third module.

### 5.10 Further resources
- [Python docs — dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [Python docs — typing](https://docs.python.org/3/library/typing.html) (skim; you need ~10% of it)
- [Real Python — Python type checking guide](https://realpython.com/python-type-checking/)
- [Real Python — Python modules and packages](https://realpython.com/python-modules-packages/)
