# 4 · Applied Python

[Roadmap](README.md) · [Checkpoint](PROJECTS.md#project-4)

## 16. Databases

Topic | Free lesson | Try it yourself
---|---|---
16.1 | [SQL and joins](https://sqlbolt.com/) | Join courses to enrollments and count students, including courses with zero enrollments.
16.2 | [SQLite in Python](https://docs.python.org/3/library/sqlite3.html) | Insert a name containing an apostrophe using a placeholder. Fetch it back.
16.3 | [Transactions](https://docs.python.org/3/library/sqlite3.html#transaction-control) | Force a duplicate key in the second of two inserts and verify rollback.
16.4 | [Indexes and schema design](https://www.sqlite.org/queryplanner.html) | Separate courses from enrollments. Compare EXPLAIN QUERY PLAN before and after an index.

## 17. Web APIs

Topic | Free lesson | Try it yourself
---|---|---
17.1 | [HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) | Label the method, path, headers and status of a sample request and response.
17.2 | [API clients](https://requests.readthedocs.io/en/latest/user/quickstart/) | Use a timeout and query parameters. Simulate two pages and stop when there is no next link.
17.3 | [Validated routes](https://fastapi.tiangolo.com/tutorial/sql-databases/) | Add a course endpoint with a validated body and a database-backed lookup.
17.4 | [Integration tests](https://fastapi.tiangolo.com/tutorial/testing/) | Test a missing course and an invalid body. Mock a timeout without using a live server.

## 18. Automation and command lines

Topic | Free lesson | Try it yourself
---|---|---
18.1 | [Files and archives](https://docs.python.org/3/library/shutil.html) | Preview a batch rename in a temporary directory. Refuse collisions before changing anything.
18.2 | [Regular expressions](https://docs.python.org/3/howto/regex.html) | Normalize CSE 115 and cse-115 to CSE115. Reject CSE11.
18.3 | [CLI design](https://docs.python.org/3/howto/argparse.html) | Add a --dry-run flag and verify an invalid argument produces a nonzero exit code.
18.4 | [Subprocesses](https://docs.python.org/3/library/subprocess.html) | Run a child Python process with an argument list. Capture stderr and handle a failed exit.

## 19. Data analysis

Topic | Free lesson | Try it yourself
---|---|---
19.1 | [NumPy arrays](https://numpy.org/doc/stable/user/absolute_beginners.html) | Subtract a column mean from a 3 by 2 array. Predict the broadcast shape first.
19.2 | [pandas tables](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html) | Join attendance to sections. Count missing rows before calculating group means.
19.3 | [Matplotlib](https://matplotlib.org/stable/plot_types/index.html) | Plot enrollment by course and a histogram of marks. Label units and axes.
19.4 | [Analysis workflow](https://wesmckinney.com/book/data-cleaning) | Clean a small CSV with duplicates and missing values. Report how many records each step removed.

## 20. Packaging and capstone

Topic | Free lesson | Try it yourself
---|---|---
20.1 | [Source layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) | Separate the package under src from its tests. Check imports outside the project directory.
20.2 | [Project metadata](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) | Define a planner command in project.scripts and try it after installation.
20.3 | [Release checks](https://packaging.python.org/en/latest/tutorials/packaging-projects/) | Build a wheel and install it in a fresh environment. Run tests there before tagging a version.
20.4 | [Campus course planner](PROJECTS.md) | Import the sample timetable, identify the conflicting pair and export a valid schedule.

**Ready to build?** [Campus course planner](PROJECTS.md#project-4) · [Back to the roadmap](README.md)
