# 3 · Advanced Python

[Roadmap](README.md) · [Checkpoint](PROJECTS.md#project-3)

## 11. Iterators and generators

Topic | Free lesson | Try it yourself
---|---|---
11.1 | [Iteration protocol](https://docs.python.org/3/tutorial/classes.html#iterators) | Call next three times on a two-item iterator and identify the exception.
11.2 | [Reusable iterables](https://docs.python.org/3/library/stdtypes.html#iterator-types) | Build a countdown class. Decide whether a second loop should restart it.
11.3 | [Generators](https://docs.python.org/3/tutorial/classes.html#generators) | Yield valid marks one by one. Delegate a second stream with yield from.
11.4 | [Lazy pipelines](https://docs.python.org/3/library/itertools.html) | Take the first five matches from an infinite counter with islice.

## 12. Closures and decorators

Topic | Free lesson | Try it yourself
---|---|---
12.1 | [Captured names](https://docs.python.org/3/faq/programming.html#why-do-lambdas-defined-in-a-loop-with-different-values-all-return-the-same-result) | Fix three callbacks that all return the final loop value. Build a nonlocal counter.
12.2 | [Decorators](https://docs.python.org/3/library/functools.html#functools.wraps) | Count calls without losing the original function name. Reverse two decorators and trace the order.
12.3 | [Partial application and caching](https://docs.python.org/3/library/functools.html) | Compare cache_info before and after a repeated call. Bind a default with partial.
12.4 | [Context managers](https://docs.python.org/3/library/contextlib.html) | Write a context manager with try/finally. Verify cleanup after a deliberate exception.

## 13. Data model and typing

Topic | Free lesson | Try it yourself
---|---|---
13.1 | [Special methods](https://docs.python.org/3/reference/datamodel.html#special-method-names) | Give a schedule a readable repr, indexing and len. Explain why mutable keys are unsafe.
13.2 | [Descriptors](https://docs.python.org/3/howto/descriptor.html) | Trace a property lookup and compare it with an instance dictionary entry.
13.3 | [Class creation](https://docs.python.org/3/reference/datamodel.html#customizing-class-creation) | Print the order of __new__ and __init__. Try assigning a field outside __slots__.
13.4 | [Annotations](https://docs.python.org/3/library/typing.html) | Annotate a lookup that may return None. Test a missing key.
13.5 | [Protocols and generics](https://mypy.readthedocs.io/en/stable/protocols.html) | Define an exporter Protocol. Check a conforming class and a class with the wrong signature.

## 14. Algorithms and performance

Topic | Free lesson | Try it yourself
---|---|---
14.1 | [Complexity](https://wiki.python.org/moin/TimeComplexity) | Estimate membership work for a list and set as the input doubles. Include construction time.
14.2 | [Queues and heaps](https://docs.python.org/3/library/collections.html#collections.deque) | Use deque for a FIFO line and heapq for a priority line. Compare removal order.
14.3 | [Search and traversal](https://www.redblobgames.com/pathfinding/a-star/introduction.html) | Find the fewest bus transfers with breadth-first search. Test a cycle and a disconnected stop.
14.4 | [Measurement](https://docs.python.org/3/library/timeit.html) | Benchmark two equivalent searches on the same data. Profile the slower one.
14.5 | [Object lifetime and bytecode](https://docs.python.org/3/library/dis.html) | Disassemble a tiny function. Delete one alias and verify the other still works.

## 15. Concurrency

Topic | Free lesson | Try it yourself
---|---|---
15.1 | [Choosing a model](https://docs.python.org/3/library/concurrency.html) | Classify downloading files and pure-Python number crunching. Measure latency separately from throughput.
15.2 | [Threads and locks](https://docs.python.org/3/library/threading.html) | Protect a shared counter with a lock and compare it with a queue-based design.
15.3 | [Process pools](https://docs.python.org/3/library/concurrent.futures.html#processpoolexecutor) | Run a top-level function under a main guard. Include startup time in your comparison.
15.4 | [Coroutines and tasks](https://docs.python.org/3/library/asyncio-task.html) | Compare sequential awaits with concurrent sleep tasks using a monotonic clock.
15.5 | [Cancellation](https://docs.python.org/3/library/asyncio-task.html#timeouts) | Time out a slow task and prove its finally block ran.

**Ready to build?** [Log pipeline](PROJECTS.md#project-3) · [Next stage →](04-applied.md)

### Further reading for the denser topics

- **13.3–13.5** · [Metaclasses](https://docs.python.org/3/reference/datamodel.html#metaclasses) · [Generic types](https://mypy.readthedocs.io/en/stable/generics.html) · [TypedDict](https://mypy.readthedocs.io/en/stable/typed_dict.html)
- **14.2–14.3** · [Heaps](https://docs.python.org/3/library/heapq.html) · [MIT 6.006 lecture videos](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/video_galleries/lecture-videos/) for trees, graph search and dynamic programming
- **14.4–14.5** · [Memory allocation tracing](https://docs.python.org/3/library/tracemalloc.html) · [Garbage collection](https://docs.python.org/3/library/gc.html)
- **15.2–15.4** · [Thread-safe queues](https://docs.python.org/3/library/queue.html) · [Asyncio walkthrough](https://docs.python.org/3/howto/a-conceptual-overview-of-asyncio.html)
