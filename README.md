# Awesome Python Roadmap

**For programmers coming from C or Java** · 20 segments · 90 short exercises · 4 projects

Already know loops and classes? Start with the short puzzle below. Then follow the numbered lessons or jump to the first topic you cannot explain. Each row pairs a free reading with something you can run, break or measure.

[Start at 1.1](01-foundations.md) · [Project briefs](PROJECTS.md) · [Practice quiz](quiz.py) · [Track progress](PROGRESS.md)

**New to Python?** Follow the [five Foundations lectures](01-foundations.md), run the [auto-checked labs](foundations/LABS.md) and try the [two mocks and final exam](foundations/EXAMS.md).

## Where to start

Stage | What you will learn | What you will build
---|---|---
[01 · Foundations](01-foundations.md) | 1–5 · Names and objects, numbers, control flow, collections, functions | [Grade analyzer](PROJECTS.md#project-1)
[02 · Building programs](02-programs.md) | 6–10 · Debugging, files, packages, classes, tests | [Student records](PROJECTS.md#project-2)
[03 · Advanced Python](03-advanced.md) | 11–15 · Iteration, decorators, protocols, algorithms, concurrency | [Log pipeline](PROJECTS.md#project-3)
[04 · Applied Python](04-applied.md) | 16–20 · SQLite, APIs, automation, data analysis, packaging | [Campus course planner](PROJECTS.md#project-4)

## A two-minute experiment

Predict both lines before running this in [Python Tutor](https://pythontutor.com/visualize.html). Step through the assignment and draw an arrow from each name to its object.

```python
courses = [["CSE115"]]
backup = courses.copy()
courses[0].append("MAT120")
print(backup)
print(courses is backup, courses[0] is backup[0])
```

<details>
<summary>Check your prediction</summary>

The first line prints <code>[['CSE115', 'MAT120']]</code>. The second prints <code>False True</code>. The outer lists are separate, but the same inner list sits in both. Replace <code>courses.copy()</code> with <code>copy.deepcopy(courses)</code> after importing <code>copy</code>. Which result changes?

</details>

## Pick one companion

Use the numbered pages above as your route. Pick one of these when you want a different explanation or more practice. The learning material is free. Some sites offer optional paid certificates, print editions or account-based progress tracking.

Resource | Format | When to use it
---|---|---
[Harvard CS50P](https://cs50.harvard.edu/python/) | Video and problem sets | Follow weeks 0–2 for syntax, 5 for tests and 8 for classes.
[Think Python](https://allendowney.github.io/ThinkPython/) | Book and notebooks | Work through diagrams and exercises on recursion, objects and references.
[Python for Everybody](https://www.py4e.com/lessons) | Lectures and text | Revisit files, web services and databases at a slower pace.
[The Python Tutorial](https://docs.python.org/3/tutorial/) | Guided reference | Skim familiar syntax and focus on Python-specific behavior.
[Exercism Python](https://exercism.org/tracks/python) | Practice track | Solve one short problem after a segment. A free account saves your work.
[Automate the Boring Stuff](https://automatetheboringstuff.com/) | Practical book | Use the free online chapters for files, patterns and automation.
[CS50 SQL](https://cs50.harvard.edu/sql/) | Video and exercises | Study querying, relating and designing before the planner.
[Python for Data Analysis](https://wesmckinney.com/book/) | Online book | Keep chapters 5–9 open during the data stage.

## Practice locally

Use [Python 3.11 or newer](https://www.python.org/downloads/) for the exercises, including async timeouts. The quiz uses only the standard library.

```sh
git clone https://github.com/try-legendary/awesome-python-roadmap.git
cd awesome-python-roadmap
python3 quiz.py
```

On Windows, try `py quiz.py`. You can also download the repository from **Code → Download ZIP**. For later labs, create a virtual environment with `python3 -m venv .venv` and install only the packages used by that lesson. The Python docs have a version selector if an example uses a newer feature.

**Study loop** — Read one row, predict a result, run your attempt, then change one input. Save an example that surprised you in your own copy of the [tracker](PROGRESS.md).

## Improve the guide

Open an issue for a broken link or send a pull request with the subsection number, a direct free resource and an exercise someone can verify. Mention any signup requirement. Link to the author’s original publication and keep private student records out of examples.
