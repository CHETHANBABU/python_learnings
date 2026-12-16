# Python Learnings

This repository contains Python practice programs organized by topic. The
examples demonstrate Python basics, control flow, functions, file handling,
JSON, and object-oriented programming.

## Requirements

- Python 3.10 or newer (the `match` statement is used in some examples)
- A terminal or command prompt

Check the installation with:

```powershell
python --version
```

## Run from the repository root

Several scripts import sibling modules or read/write files by relative path.
Run scripts from their own folder so that local imports and file paths work
correctly.

```powershell
cd basics
python basic.py

cd ..\school
python main.py
```

To return to the repository root:

```powershell
cd ..
```

## Basics folder

Run each example with `python <file-name>.py` while inside `basics`.

| File | Purpose / example |
|---|---|
| `basic.py` | Prints variables and demonstrates basic types, strings, type conversion, and f-strings. |
| `operator_practices.py` | Arithmetic, comparison, logical, membership, and identity operators. |
| `calculator.py` | String/list operations and basic numeric calculations. |
| `control_statement.py` | `if`, `match`, `while`, loops, list/dictionary copying, and prime-number logic. |
| `loops.py` | Dictionary iteration and `range()` examples. |
| `tuple.py` | Tuple unpacking, swapping, Fibonacci tuples, and `print()` formatting options. |
| `fibonacci.py` | Prints and joins Fibonacci numbers in a small list-based example. |
| `fibo.py` | Defines `fib(n)` and prints a Fibonacci series. It also accepts an argument when run directly: `python fibo.py 100`. |
| `fibo_2.py` | Defines `fib2(n)` and returns a Fibonacci series as a list; it is normally imported. |
| `main.py` | Imports and demonstrates `fib()` and `fib2()` from `fibo.py` and `fibo_2.py`. Run with `python main.py`. |
| `function1.py` | Function arguments, return values, docstrings, default arguments, and interactive input. |
| `function2.py` | Positional, keyword, `*args`, and `**kwargs` function arguments. |
| `fancier.py` | F-strings, `format()`, `%` formatting, alignment, padding, and printing options. |
| `color.py` | Enum values and `match`-case selection. Run and enter `red`, `green`, or `blue`. |
| `json_doc.py` | Converts a Python dictionary to compact and formatted JSON text. |
| `file.py` | Writes, appends, reads, and lists lines in `notes.txt`, plus a missing-file example. Run from `basics`. |
| `notes.txt` | Text file used and modified by `file.py`. |
| `assignment1_task1.py` | Finds the largest of three numbers using conditions and a loop; prompts for input. |
| `assignment1_task2.py` | Reads marks and prints `Pass` or `Fail` using 40 as the pass mark. |
| `assignment1_task3.py` | Reads age and checks the 18-year voting eligibility rule. |

Examples:

```powershell
cd basics
python control_statement.py
python fibo.py 100
python assignment1_task1.py
python file.py
```

`file.py` overwrites `notes.txt` first and then appends example lines, so it
changes the file each time it is run.

## School folder

Run the school examples from inside `school` because they import
`models` as a local package.

| File | Purpose / example |
|---|---|
| `main.py` | Creates `Person`, `Student`, and `Teacher` objects and demonstrates inheritance, polymorphism, and `isinstance`/`issubclass`. |
| `by_arg_1.py` | Reads student name, age, and grade from three positional command-line arguments. |
| `by_arg_2.py` | Reads student name, age, and grade from one comma-separated argument. |
| `by_arg_3.py` | Uses `argparse` subcommands to create a person, student, or teacher. |
| `by_arg_4.py` | Interactive model demo that can also accept role/name/age/extra values as arguments. |
| `models/person.py` | Base `Person` class with public, protected, and private-style attributes. |
| `models/student.py` | `Student` subclass with grade and mark/average features. |
| `models/teacher.py` | `Teacher` subclass with a subject. |
| `models/__init__.py` | Exports `Person`, `Student`, and `Teacher` for `from models import ...`. |

Examples:

```powershell
cd school
python main.py

# three separate student arguments
python by_arg_1.py Asha 15 10

# comma-separated student argument
python by_arg_2.py Asha,15,10

# argparse subcommands
python by_arg_3.py person Asha 40
python by_arg_3.py student Asha 15 10 --marks Maths=90 Science=80
python by_arg_3.py teacher Rao 38 Maths

# interactive mode, or provide values as arguments
python by_arg_4.py
python by_arg_4.py student Asha 15 10
```
