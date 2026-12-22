# 2 · Building programs

[Roadmap](README.md) · [Checkpoint](PROJECTS.md#project-2)

## 6. Errors and debugging

Topic | Free lesson | Try it yourself
---|---|---
6.1 | [Error categories](https://docs.python.org/3/tutorial/errors.html) | Create a syntax error, a crash and a wrong answer. Which one needs a test to detect?
6.2 | [Tracebacks](https://docs.python.org/3/tutorial/errors.html#exceptions) | Pass "oops" into int through two nested calls. Locate the failing line and its caller.
6.3 | [Exception handling](https://docs.python.org/3/tutorial/errors.html#handling-exceptions) | Raise InvalidMark for 101 and catch it only at the input boundary.
6.4 | [Debugger](https://docs.python.org/3/library/pdb.html) | Use breakpoint() to inspect a running total before the first incorrect update.

## 7. Files and formats

Topic | Free lesson | Try it yourself
---|---|---
7.1 | [Paths](https://docs.python.org/3/library/pathlib.html) | List CSV files recursively in a temporary folder, in sorted order.
7.2 | [File modes](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files) | Append a record, close the file and read it back using with.
7.3 | [Unicode and bytes](https://docs.python.org/3/howto/unicode.html) | Round-trip ঢাকা through UTF-8. Compare character and byte counts.
7.4 | [CSV and JSON](https://docs.python.org/3/library/csv.html) | Convert quoted CSV names to JSON. Check a name containing a comma.
7.5 | [Streaming](https://docs.python.org/3/tutorial/inputoutput.html#methods-of-file-objects) | Count nonempty lines using a file iterator without calling readlines().

## 8. Modules and environments

Topic | Free lesson | Try it yourself
---|---|---
8.1 | [Imports and entry points](https://docs.python.org/3/tutorial/modules.html) | Move input behind a main guard so importing the module prints nothing.
8.2 | [Package structure](https://docs.python.org/3/tutorial/modules.html#packages) | Split a package into parsing and reporting modules without circular imports.
8.3 | [Virtual environments](https://docs.python.org/3/tutorial/venv.html) | Create a clean environment, install pytest and record the installed versions.
8.4 | [Standard library tour](https://docs.python.org/3/tutorial/stdlib.html) | Use Counter to tally visits and statistics to calculate mean wait time.

## 9. Object-oriented Python

Topic | Free lesson | Try it yourself
---|---|---
9.1 | [Instances](https://docs.python.org/3/tutorial/classes.html#class-objects) | Show why putting an empty list on a class shares it across students.
9.2 | [Methods and properties](https://docs.python.org/3/howto/descriptor.html#properties) | Expose a read-only average and add a classmethod that builds a record from text.
9.3 | [Inheritance and composition](https://docs.python.org/3/tutorial/classes.html#inheritance) | Compose a schedule from courses. Inspect the MRO of a subclass.
9.4 | [Duck typing and ABCs](https://docs.python.org/3/library/abc.html) | Make console and file exporters implement the same write method.
9.5 | [Data classes](https://docs.python.org/3/library/dataclasses.html) | Model an immutable course with a code, credits and an enum for its day.

## 10. Tests and quality

Topic | Free lesson | Try it yourself
---|---|---
10.1 | [Test cases](https://docs.python.org/3/library/unittest.html) | Cover an ordinary mark, both boundaries and one invalid value.
10.2 | [Fixtures and parameterization](https://docs.pytest.org/en/stable/how-to/parametrize.html) | Use tmp_path for a file test and parameterize invalid marks.
10.3 | [Readable code](https://peps.python.org/pep-0257/) | Extract a validator from a long input loop. Document its exception.
10.4 | [Logging](https://docs.python.org/3/howto/logging.html) | Log a malformed row number without exposing the student name. Add a regression test.

**Ready to build?** [Student records](PROJECTS.md#project-2) · [Next stage →](03-advanced.md)

### Keep these nearby

- **7.4** · [JSON](https://docs.python.org/3/library/json.html) for nested records and malformed input
- **8.4** · [Math](https://docs.python.org/3/library/math.html) · [Random samples](https://docs.python.org/3/library/random.html) · [Dates and times](https://docs.python.org/3/library/datetime.html) · [Time zones](https://docs.python.org/3/library/zoneinfo.html)
- **9.2–9.5** · [Class and static methods](https://docs.python.org/3/library/functions.html#classmethod) · [Enums](https://docs.python.org/3/howto/enum.html)
- **10.2** · [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html) · [Mock examples](https://docs.python.org/3/library/unittest.mock-examples.html)
