import streamlit as st
from custom_functions import *

display_banner()
display_logo()

st.header('CURATED | 🐍 PYTHON 101 - From Zero to Hero')

st.markdown("""
Never written a line of code? Perfect. This page is a **step-by-step roadmap** that takes you from installing Python
to building and shipping real projects. Work through the levels in order - each one builds on the last.

**How to use this page**
1. Pick a level from the tabs below (start at **Level 0** if you're new).
2. Read the goals, study the examples, then watch/read the linked resources.
3. Answer the quick check, build the mini project, and tick off the checklist.
4. Move on only when you can do every item on the checklist *without looking things up*.
""")

# ---------------------------------------------------------------------------
# Roadmap content
# ---------------------------------------------------------------------------
LEVELS = [
    {
        "tab": "0️⃣ Setup",
        "title": "Level 0 - Set up your toolkit",
        "intro": "Before writing code, get comfortable with the tools every programmer uses daily: Python itself, a code editor, the terminal and Git.",
        "goals": [
            "Install Python 3 and run `python --version` from a terminal",
            "Install a code editor (VS Code recommended) with the Python extension",
            "Navigate folders in the terminal (`cd`, `ls`/`dir`, `mkdir`)",
            "Write and run a `hello.py` script",
            "Create a Git repository, make a commit and push it to GitHub",
        ],
        "code": '# hello.py\nprint("Hello, world!")\n\n# Run it from your terminal:\n# $ python hello.py\n# Hello, world!',
        "quiz": {
            "question": "You edited `hello.py` and want Git to remember this version. Which sequence is correct?",
            "options": ["git push then git add", "git add hello.py then git commit -m \"msg\"", "git commit then git init", "git clone hello.py"],
            "answer": 1,
            "explain": "`git add` stages the change, `git commit` records it. `git push` then sends commits to GitHub.",
        },
        "project": "Create a GitHub repository called `python-journey`. Every exercise you write from now on goes in there - by the end it becomes your portfolio.",
        "resources": [
            ("Download Python", "https://www.python.org/downloads/"),
            ("Python in VS Code - getting started", "https://code.visualstudio.com/docs/python/python-tutorial"),
            ("Pro Git book (free)", "https://git-scm.com/book/en/v2"),
        ],
    },
    {
        "tab": "1️⃣ Basics",
        "title": "Level 1 - Thinking in code",
        "intro": "Learn the building blocks every program is made of: values, variables, decisions and repetition.",
        "goals": [
            "Use variables and the core types: `int`, `float`, `str`, `bool`",
            "Read input with `input()` and convert it with `int()` / `float()`",
            "Format output with f-strings",
            "Make decisions with `if` / `elif` / `else` and boolean logic (`and`, `or`, `not`)",
            "Repeat work with `for`, `while`, `range()`, `break` and `continue`",
        ],
        "code": 'age = int(input("How old are you? "))\n\nif age >= 18:\n    print(f"You are an adult, {age} years young!")\nelse:\n    print(f"{18 - age} years until you are an adult.")\n\nfor i in range(1, 4):\n    print(f"Countdown... {i}")',
        "quiz": {
            "question": "What does `print(7 // 2, 7 % 2)` output?",
            "options": ["3.5 1", "3 1", "3 3.5", "4 1"],
            "answer": 1,
            "explain": "`//` is floor (integer) division and `%` is the remainder.",
        },
        "project": "**Number guessing game** - the computer picks a random number (`import random`) between 1 and 100; the user guesses until correct and is told \"higher\" or \"lower\" each time. Bonus: count the attempts.",
        "resources": [
            ("CS50P - Lectures 0-2 (below on this page)", "https://cs50.harvard.edu/python/"),
            ("Official Python tutorial (chapters 1-4)", "https://docs.python.org/3/tutorial/"),
            ("Python Tutor - visualise your code step by step", "https://pythontutor.com/"),
        ],
    },
    {
        "tab": "2️⃣ Data & Functions",
        "title": "Level 2 - Data structures and functions",
        "intro": "Real programs juggle collections of data and break work into reusable pieces. This level is where you start writing *real* code.",
        "goals": [
            "Use `list`, `tuple`, `dict` and `set` - and know when to pick each",
            "Slice and index sequences (`items[1:3]`, `text[::-1]`)",
            "Write functions with parameters, default values and `return`",
            "Understand scope (local vs global variables)",
            "Write list and dict comprehensions",
        ],
        "code": 'def word_count(text: str) -> dict:\n    counts = {}\n    for word in text.lower().split():\n        counts[word] = counts.get(word, 0) + 1\n    return counts\n\nprint(word_count("the cat and the hat"))\n# {\'the\': 2, \'cat\': 1, \'and\': 1, \'hat\': 1}\n\nsquares = [n * n for n in range(5)]   # [0, 1, 4, 9, 16]\nevens = {n for n in range(10) if n % 2 == 0}',
        "quiz": {
            "question": "You need to check, very quickly, whether a username has already been taken among a million users. Which structure is best?",
            "options": ["list", "tuple", "set", "str"],
            "answer": 2,
            "explain": "Membership checks (`x in s`) on a `set` are on average O(1); on a list they are O(n).",
        },
        "project": "**Contact book (in memory)** - a menu-driven program to add, search, list and delete contacts stored in a `dict`. Each action is its own function.",
        "resources": [
            ("Python tutorial - Data Structures", "https://docs.python.org/3/tutorial/datastructures.html"),
            ("Python tutorial - Defining Functions", "https://docs.python.org/3/tutorial/controlflow.html#defining-functions"),
            ("Exercism Python track (free, mentored exercises)", "https://exercism.org/tracks/python"),
        ],
    },
    {
        "tab": "3️⃣ Real-world",
        "title": "Level 3 - Files, errors, modules and packages",
        "intro": "Make programs that survive the real world: read and write files, handle bad input gracefully, and use the huge ecosystem of libraries.",
        "goals": [
            "Read/write text, CSV and JSON files using `with open(...)`",
            "Handle errors with `try` / `except` / `else` / `finally` and raise your own",
            "Split code into modules and use `if __name__ == \"__main__\":`",
            "Create a virtual environment (`python -m venv .venv`) and install packages with `pip`",
            "Use the standard library: `pathlib`, `datetime`, `random`, `collections`",
            "Call a web API with `requests`",
        ],
        "code": 'import json\nfrom pathlib import Path\n\ndef load_contacts(path: Path) -> dict:\n    try:\n        return json.loads(path.read_text())\n    except FileNotFoundError:\n        return {}\n    except json.JSONDecodeError as err:\n        raise ValueError(f"{path} is corrupted: {err}") from err\n\nif __name__ == "__main__":\n    contacts = load_contacts(Path("contacts.json"))\n    print(f"Loaded {len(contacts)} contacts")',
        "quiz": {
            "question": "Why should you open files with `with open(...) as f:`?",
            "options": ["It makes reading faster", "The file is closed automatically, even if an error occurs", "It is the only way to read JSON", "It encrypts the file"],
            "answer": 1,
            "explain": "`with` uses a context manager that guarantees cleanup (closing the file) no matter how the block exits.",
        },
        "project": "Upgrade your contact book so contacts are **saved to a JSON file** and survive restarts. Validate input (e.g. phone numbers) and never crash on bad input.",
        "resources": [
            ("Automate the Boring Stuff with Python (free online book)", "https://automatetheboringstuff.com/"),
            ("Python tutorial - Errors and Exceptions", "https://docs.python.org/3/tutorial/errors.html"),
            ("Python tutorial - Virtual environments and packages", "https://docs.python.org/3/tutorial/venv.html"),
        ],
    },
    {
        "tab": "4️⃣ OOP & Testing",
        "title": "Level 4 - Objects, testing and clean code",
        "intro": "Organise bigger programs with classes, prove your code works with tests, and write code other people enjoy reading.",
        "goals": [
            "Define classes with `__init__`, methods and attributes",
            "Use inheritance and know when composition is better",
            "Use dunder methods (`__str__`, `__repr__`, `__eq__`) and `@dataclass`",
            "Write unit tests with `pytest`",
            "Follow PEP 8 and use a formatter/linter (e.g. `black`, `ruff`)",
            "Use regular expressions for pattern matching",
        ],
        "code": 'from dataclasses import dataclass\n\n@dataclass\nclass BankAccount:\n    owner: str\n    balance: float = 0.0\n\n    def deposit(self, amount: float) -> None:\n        if amount <= 0:\n            raise ValueError("Deposit must be positive")\n        self.balance += amount\n\n# test_bank.py  ->  run with: pytest\nimport pytest\n\ndef test_deposit():\n    acc = BankAccount("Ada")\n    acc.deposit(50)\n    assert acc.balance == 50\n\ndef test_negative_deposit():\n    with pytest.raises(ValueError):\n        BankAccount("Ada").deposit(-5)',
        "quiz": {
            "question": "What does the `@dataclass` decorator generate for you?",
            "options": ["A database table", "`__init__`, `__repr__` and `__eq__` methods", "Automatic unit tests", "Type checking at runtime"],
            "answer": 1,
            "explain": "Dataclasses auto-generate boilerplate methods based on the annotated fields.",
        },
        "project": "**Library management system** - classes for `Book`, `Member` and `Library` (borrow, return, overdue checks) with a `pytest` test suite covering the main rules.",
        "resources": [
            ("Python tutorial - Classes", "https://docs.python.org/3/tutorial/classes.html"),
            ("pytest - Get started", "https://docs.pytest.org/en/stable/getting-started.html"),
            ("PEP 8 - Style Guide for Python Code", "https://peps.python.org/pep-0008/"),
            ("Regular Expression HOWTO", "https://docs.python.org/3/howto/regex.html"),
        ],
    },
    {
        "tab": "5️⃣ Pythonic",
        "title": "Level 5 - Advanced and Pythonic Python",
        "intro": "This is what separates people who *know* Python from people who are *fluent* in it.",
        "goals": [
            "Understand iterators and write generators with `yield`",
            "Write and use decorators",
            "Write context managers (class-based and `contextlib`)",
            "Add type hints and check them with `mypy`",
            "Use `*args`, `**kwargs`, `lambda`, `map`/`filter`, `itertools` and `functools`",
            "Know the basics of concurrency: `threading`, `multiprocessing` and `asyncio`",
        ],
        "code": 'import time\nfrom functools import wraps\n\ndef timer(func):\n    @wraps(func)\n    def wrapper(*args, **kwargs):\n        start = time.perf_counter()\n        result = func(*args, **kwargs)\n        print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")\n        return result\n    return wrapper\n\ndef read_large_file(path):\n    with open(path) as f:\n        for line in f:          # lazy: one line in memory at a time\n            yield line.strip()\n\n@timer\ndef count_errors(path):\n    return sum(1 for line in read_large_file(path) if "ERROR" in line)',
        "quiz": {
            "question": "Why use a generator instead of returning a list when processing a 20 GB log file?",
            "options": ["Generators are always faster", "Generators produce items lazily, so memory use stays small", "Lists cannot hold strings", "Generators run in parallel"],
            "answer": 1,
            "explain": "Generators yield one item at a time instead of building the whole collection in memory.",
        },
        "project": "**Async web checker** - given a list of URLs, check them concurrently (e.g. `asyncio` + `aiohttp` or `httpx`), report status codes and response times, with a `@timer` decorator and full type hints passing `mypy`.",
        "resources": [
            ("Python HOWTO - Functional Programming (iterators & generators)", "https://docs.python.org/3/howto/functional.html"),
            ("typing - Support for type hints", "https://docs.python.org/3/library/typing.html"),
            ("asyncio documentation", "https://docs.python.org/3/library/asyncio.html"),
            ("Real Python - in-depth tutorials", "https://realpython.com/"),
        ],
    },
    {
        "tab": "6️⃣ Hero",
        "title": "Level 6 - Hero: build, ship, contribute",
        "intro": "Heroes ship. Apply everything by building real projects, packaging them and contributing to open source - then specialise.",
        "goals": [
            "Build and publish at least one complete project on GitHub with a good README",
            "Package a project with `pyproject.toml` so others can `pip install` it",
            "Set up automated tests on every push (e.g. GitHub Actions)",
            "Make your first open-source contribution (docs fixes count!)",
            "Solve algorithmic problems regularly (Advent of Code, LeetCode)",
            "Choose a specialisation: data / ML, web, automation, or apps",
        ],
        "code": '# pyproject.toml\n[project]\nname = "python-journey-tools"\nversion = "0.1.0"\nrequires-python = ">=3.9"\ndependencies = ["requests"]\n\n[build-system]\nrequires = ["setuptools>=61"]\nbuild-backend = "setuptools.build_meta"\n\n# then:\n# $ python -m build\n# $ pip install dist/*.whl',
        "quiz": {
            "question": "Which of these best shows employers you can write Python?",
            "options": ["A list of finished online courses", "Well-tested projects on GitHub with clear READMEs", "Knowing every built-in function by heart", "Fast typing speed"],
            "answer": 1,
            "explain": "Working, tested, documented projects are the strongest evidence of real skill.",
        },
        "project": "**Capstone** - pick a problem *you* actually have and solve it: a data dashboard, a CLI tool, a bot or a web app. Requirements: tests, type hints, a README, packaging, CI, and a demo (a Streamlit app is a great option - see the Streamlit page!).",
        "resources": [
            ("Python Packaging User Guide - Packaging projects", "https://packaging.python.org/en/latest/tutorials/packaging-projects/"),
            ("First Contributions - make your first open-source PR", "https://github.com/firstcontributions/first-contributions"),
            ("Advent of Code", "https://adventofcode.com/"),
            ("LeetCode", "https://leetcode.com/"),
        ],
    },
]


def checklist_key(level_idx, goal_idx):
    return f"py101_goal_{level_idx}_{goal_idx}"


def level_progress(level_idx):
    goals = LEVELS[level_idx]["goals"]
    done = sum(st.session_state.get(checklist_key(level_idx, i), False) for i in range(len(goals)))
    return done, len(goals)


def render_quiz(level_idx, quiz):
    st.markdown(f"**{quiz['question']}**")
    choice = st.radio(
        "Choose an answer",
        quiz["options"],
        index=None,
        key=f"py101_quiz_{level_idx}",
        label_visibility="collapsed",
    )
    if choice is not None:
        if quiz["options"].index(choice) == quiz["answer"]:
            st.success(f"Correct! {quiz['explain']}")
        else:
            st.error("Not quite - try again!")


def render_level(level_idx, level):
    st.subheader(level["title"])
    st.write(level["intro"])

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("##### 🎯 You will be able to")
        for goal in level["goals"]:
            st.markdown(f"- {goal}")
    with col2:
        st.markdown("##### 📚 Learn from")
        for name, url in level["resources"]:
            st.markdown(f"- [{name}]({url})")

    st.markdown("##### 💻 Example")
    st.code(level["code"], language="toml" if level["code"].startswith("# pyproject") else "python")

    if level_idx == 0:
        st.markdown("##### 🎥 Git it Right!")
        st.write("Version control lets you track every change you make, from the very first line. "
                 "Dr Max Wilson, from the University of Nottingham, gives us an overview:")
        st.info("**Cool fact**: This whole project has been version controlled with Git on GitHub! \n Visit https://github.com/ineelhere/curated")
        vcol1, vcol2 = st.columns(2)
        with vcol1:
            embed_yt_video("https://www.youtube.com/watch?v=92sycL8ij-U")
        with vcol2:
            embed_yt_video("https://www.youtube.com/watch?v=bSA91XTzeuA")
        st.write("Now, let's understand some more about `git` from Harvard University's CS50W")
        embed_yt_video("https://www.youtube.com/watch?v=NcoBAfJ6l2Q")

    with st.expander("🧠 Quick check", expanded=False):
        render_quiz(level_idx, level["quiz"])

    st.markdown("##### 🛠️ Mini project")
    st.info(level["project"])

    st.markdown("##### ✅ Level checklist")
    for goal_idx, goal in enumerate(level["goals"]):
        st.checkbox(goal, key=checklist_key(level_idx, goal_idx))
    done, total = level_progress(level_idx)
    if done == total:
        st.success("Level complete! 🎉 Commit your mini project to GitHub and move on to the next tab.")
    else:
        st.caption(f"{done}/{total} done")


# ---------------------------------------------------------------------------
# Overall progress
# ---------------------------------------------------------------------------
progress_slot = st.container()

tabs = st.tabs([level["tab"] for level in LEVELS])
for idx, (tab, level) in enumerate(zip(tabs, LEVELS)):
    with tab:
        render_level(idx, level)

with progress_slot:
    totals = [level_progress(i) for i in range(len(LEVELS))]
    done_all = sum(d for d, _ in totals)
    total_all = sum(t for _, t in totals)
    completed_levels = sum(1 for d, t in totals if d == t)
    st.progress(done_all / total_all, text=f"Your journey: {done_all}/{total_all} skills checked · {completed_levels}/{len(LEVELS)} levels complete")
    st.caption("Progress is kept for this browser session only - keep your own notes in your `python-journey` repo.")

# ---------------------------------------------------------------------------
# Main course companion
# ---------------------------------------------------------------------------
st.markdown("""
___
### 🎓 Course companion: Harvard CS50P
Harvard University's `CS50’s Introduction to Programming with Python` is one of the best free resources on the internet and
maps neatly onto the roadmap above:

| Roadmap level | CS50P lectures |
|---|---|
| Level 1 - Basics | Functions & Variables, Conditionals, Loops |
| Level 2 - Data & Functions | Loops (lists & dicts), Libraries |
| Level 3 - Real-world | Exceptions, Libraries, File I/O |
| Level 4 - OOP & Testing | Unit Tests, Regular Expressions, Object-Oriented Programming |
| Level 5 - Pythonic | Et Cetera |

Useful links:
* Python documentation (v3.X) - https://docs.python.org/3/
* Official CS50P website (with problem sets - do them!) - https://cs50.harvard.edu/python/
* About Prof David J. Malan - https://cs.harvard.edu/malan/

Go ahead and binge watch the videos! 😉
""")

yt_content_stored("cs50p")

st.markdown("""
___
### 🚀 What next?
Finished Level 6? Pick a path and keep going:
""")
col1, col2, col3 = st.columns(3)
with col1:
    goto_page("Machine Learning 🦾", "Machine Learning 101")
with col2:
    goto_page("Statistics 📊", "Statistics 101")
with col3:
    goto_page("Streamlit apps 🎈", "Streamlit")

footer()
