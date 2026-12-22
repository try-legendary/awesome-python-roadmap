# 1 · Foundations

[Roadmap](README.md) · [Checkpoint](PROJECTS.md#project-1)

## 1. Names and objects

Topic | Free lesson | Try it yourself
---|---|---
1.1 | [Run a script](https://docs.python.org/3/tutorial/interpreter.html) | Run a file and then paste its last expression into the REPL. Which prints a value?
1.2 | [Layout and naming](https://peps.python.org/pep-0008/) | Repair a mixed-indent block and rename a Java-style method.
1.3 | [Aliases](https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects) | Draw the arrows after b = a, then after b = [].
1.4 | [Identity and types](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types) | Compare two separate empty lists with == and is. Test None separately.

## 2. Numbers, strings and input

Topic | Free lesson | Try it yourself
---|---|---
2.1 | [Floating point](https://docs.python.org/3/tutorial/floatingpoint.html) | Explain why 0.1 + 0.2 differs from 0.3. Try math.isclose.
2.2 | [Operators](https://docs.python.org/3/reference/expressions.html#operator-precedence) | Predict -7 // 3 and -7 % 3, then reconstruct -7.
2.3 | [Truth and short circuits](https://docs.python.org/3/library/stdtypes.html#truth-value-testing) | Guard division by zero with and. What value does an empty list or 5 return?
2.4 | [String slicing](https://docs.python.org/3/tutorial/introduction.html#text) | Turn " cse115 " into "CSE-115" with strip, slices and an f-string.
2.5 | [Input and formatting](https://docs.python.org/3/tutorial/inputoutput.html) | Read two fares as text, reject invalid values and print the total to two decimals.

## 3. Control flow

Topic | Free lesson | Try it yourself
---|---|---
3.1 | [Branches](https://docs.python.org/3/tutorial/controlflow.html#if-statements) | Classify a mark at 59, 60 and 61 with a pass cutoff of 60.
3.2 | [Loops and ranges](https://docs.python.org/3/tutorial/controlflow.html#the-range-function) | Print every even number from 2 through 10 inclusive.
3.3 | [Loop else](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements) | Find the first negative mark. Use loop else for the all-valid case.
3.4 | [Iteration patterns](https://docs.python.org/3/tutorial/datastructures.html#looping-techniques) | Pair students with marks using zip(strict=True). Number rows from 1.
3.5 | [Pattern matching](https://docs.python.org/3/tutorial/controlflow.html#match-statements) | Match a two-item command such as ["add", 3]. Reject negative counts with a guard.

## 4. Collections

Topic | Free lesson | Try it yourself
---|---|---
4.1 | [Lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists) | Sort a copy of a score list and prove the original order survived.
4.2 | [Tuple unpacking](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences) | Unpack first, middle and last stops from a five-stop route.
4.3 | [Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) | Count course requests, including an unseen code.
4.4 | [Sets](https://docs.python.org/3/tutorial/datastructures.html#sets) | Find shared courses and courses taken by just one of two students.
4.5 | [Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions) | Flatten two sections into a list of passing marks.
4.6 | [Copy depth](https://docs.python.org/3/library/copy.html) | Mutate one inner list after a shallow copy. Repeat with deepcopy and draw both graphs.

## 5. Functions

Topic | Free lesson | Try it yourself
---|---|---
5.1 | [Parameters and returns](https://docs.python.org/3/tutorial/controlflow.html#defining-functions) | Write a documented mean function. Decide how empty input behaves.
5.2 | [Calling conventions](https://docs.python.org/3/tutorial/controlflow.html#special-parameters) | Make marks positional-only and the pass threshold keyword-only. Try a bad call.
5.3 | [Argument unpacking](https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists) | Call a function with a tuple of scores and a dictionary of options.
5.4 | [Mutable defaults](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values) | Call a function with a list default twice. Fix the shared state using None.
5.5 | [Callbacks and sorting](https://docs.python.org/3/howto/sorting.html) | Sort tied marks by name. Then write a recursive sum with an empty base case.

**Ready to build?** [Grade analyzer](PROJECTS.md#project-1) · [Next stage →](02-programs.md)
