# Four projects to test your understanding

[Roadmap](README.md) · Use fictional records throughout. Keep parsing, calculations and display separate so each part can be tested independently.

## Project 1

### Grade analyzer · after segment 5

Read comma-separated integer marks from 0 through 100. Report the count, minimum, maximum, mean and number passing at 60. Give a useful reason for each rejected token. Ignore rejected values in the calculation.

- Try `0, 60, 90, 101, x`. Expect 3 valid marks, minimum 0, maximum 90, mean 50.00, one pass at 60 and another at 90.
- Try an empty line and a line of invalid marks. Show “No valid marks” without dividing by zero.
- Change the threshold to 90 using a keyword argument. Only the pass count should change.

Help — [Formatting](https://docs.python.org/3/tutorial/inputoutput.html) · [Statistics](https://docs.python.org/3/library/statistics.html)

## Project 2

### Student records · after segment 10

Turn your validator into a reusable module. Support adding, finding and updating students in a UTF-8 JSON file. Keep IDs as strings so leading zeros survive. Write to a temporary file before replacing a valid file.

```json
[{"id": "007", "name": "রিমা", "marks": [60, 90]}]
```

- Reload the file and confirm that ID 007 has a mean of 75 and the same name.
- Reject a duplicate ID and an invalid update. Confirm the previous record is unchanged.
- Test a missing file separately from a corrupt file. Never silently overwrite malformed JSON.
- Run `python3 -m unittest discover` with tests in the project root or an importable tests package.

Help — [JSON](https://docs.python.org/3/library/json.html) · [Temporary files](https://docs.python.org/3/library/tempfile.html) · [Mocking](https://docs.python.org/3/library/unittest.mock.html)

## Project 3

### Log pipeline · after segment 15

Parse each line into a level and a message. Accept INFO, WARN and ERROR, skip blank lines and count malformed lines separately. Implement a list version and a generator version.

```text
INFO start
WARN slow
ERROR timeout
broken
ERROR retry
```

Expect INFO 1, WARN 1, ERROR 2 and one malformed line. Repeat the input 100,000 times in a file before timing. Run both versions against that file, verify identical totals and record median elapsed time over five runs plus peak Python allocations. Restart allocation tracing for each run. Explain whether the bottleneck is I/O or CPU work before adding concurrency.

Help — [Allocation tracing](https://docs.python.org/3/library/tracemalloc.html) · [Profiling](https://docs.python.org/3/library/profile.html) · [Timing](https://docs.python.org/3/library/time.html#time.perf_counter)

## Project 4

### Campus course planner · after segment 20

Start with [courses.csv](courses.csv). Each row represents one weekly meeting. Store the course and section together as the section key. Parse times into minutes since midnight and reject any meeting whose end is at or before its start.

1. Import rows into SQLite with parameterized queries. Reject duplicates and invalid rows with line numbers.
2. Compare meetings on the same weekday. Two half-open intervals overlap when `start_a < end_b and start_b < end_a`. Draw a timeline to check the equality case.
3. Save a named selection in a transaction. If adding a course creates a clash, keep the previous selection intact.
4. Export a UTF-8 schedule ordered by weekday and start time. Include day, time, code, section and room. Package the command and document a clean installation.

| Test with the sample | Expected result |
|---|---|
| CSE115 and MAT120 | Sunday clash from 09:30 to 10:00 |
| CSE115 and ENG102 | Allowed, one ends exactly when the next begins |
| CSE115 and PHY107 | Allowed, different weekdays |
| ENG102 and MAT120 | Sunday clash from 10:00 to 10:30 |
| Save CSE115, ENG102 and PHY107, then restart | Three meetings survive and export in chronological order |

Deliver a README with a sample command, automated tests for all five rows above, an exported report and a short explanation of your schema. Optional extensions include a FastAPI endpoint, a timetable chart and a continuous integration run.

Help — [SQLite](https://docs.python.org/3/library/sqlite3.html) · [Command-line tools](https://docs.python.org/3/howto/argparse.html) · [Automated Python tests](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)
