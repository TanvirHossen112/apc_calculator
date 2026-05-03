# OOP Calculator

A Python calculator with a graphical user interface, built using object-oriented
programming. It supports basic arithmetic and advanced operations
(square root, power, exponential, natural log, trigonometric functions).

---

## How to run

From the project root folder:

```bash
python Main.py
```

That single command starts everything: a brief console demo runs first,
then the Tkinter GUI opens.

---

## Required packages

The project uses **only the Python standard library**, so no `pip install`
step is required. Specifically:

| Package    | Why it is used                                  |
| ---------- | ----------------------------------------------- |
| `tkinter`  | Graphical user interface                        |
| `math`     | sqrt, exp, log, sin/cos/tan                     |
| `functools.reduce` | Chain history results                   |
| `abc`      | Abstract base class for `Operation`             |
| `typing`   | Type hints                                      |

> `tkinter` ships with the standard CPython installer on Windows and macOS.
> On most Linux distributions install it once with
> `sudo apt install python3-tk` (Debian/Ubuntu) or the equivalent.

Tested with **Python 3.9+**.

---

## Project structure

```
calculator_project/
├── Main.py                      # single entry point
├── calculator.py                # Calculator engine (uses map/filter/reduce/list-comp)
├── operations/
│   ├── __init__.py
│   ├── base_operation.py        # abstract base class
│   ├── basic_operations.py      # +, -, ×, ÷    (inherit from BasicOperation)
│   └── advanced_operations.py   # √, ^, e^, ln, sin, cos, tan
├── ui/
│   ├── __init__.py
│   └── calculator_ui.py         # Tkinter front-end
└── README.md
```

---

## How each grading criterion is satisfied

### 1. List comprehension, `map`, `filter`, `reduce`
All four appear in `calculator.py`:

| Tool              | Where                                                 |
| ----------------- | ----------------------------------------------------- |
| List comprehension | `op_instances = [cls() for cls in op_classes]` (in `Calculator.__init__`) |
| `map`              | Parsing user inputs → floats inside `calculate()`     |
| `filter`           | `successful_history()` keeps only finite results      |
| `reduce`           | `chain_results()` sums every history result           |

### 2. Multiple instantiation of at least one class type
- `Main.py` creates two `Calculator` instances (`Demo-A`, `Demo-B`) before
  launching the GUI.
- The GUI's **"New Calculator"** button spawns an additional `Calculator`
  inside a new window at runtime.

### 3. Inheritance of base classes
A two-level inheritance hierarchy is used:

```
Operation (abstract, ABC)
├── BasicOperation
│   ├── Addition
│   ├── Subtraction
│   ├── Multiplication
│   └── Division
└── AdvancedOperation
    ├── SquareRoot
    ├── Power
    ├── Exponential
    ├── Logarithm
    ├── Sine
    ├── Cosine
    └── Tangent
```

This lets the `Calculator` engine treat every operation polymorphically
through the common `execute()` method.

### 4. Single-command run
`python Main.py` starts the application. No extra setup, no extra files.

### 5. Documented packages
See the **Required packages** section above. Everything is in the standard
library, so no `requirements.txt` is necessary; one is included anyway as
an empty marker file for completeness.

### 6. Code documentation
Every module, class, and public method has a docstring. Inline comments
mark exactly where each functional tool is used.

---

## Features in the GUI

- 11 operations selectable from a dropdown (with name shown next to symbol).
- Single-operand operations automatically hide the second input field.
- Live result display.
- Scrollable history list of all successful computations.
- Running sum-of-results footer (computed via `reduce`).
- Buttons: **Calculate**, **Clear**, **Clear History**, **New Calculator**.
- Friendly error dialogs for divide-by-zero, sqrt of negative, log of
  non-positive, undefined tangent, and invalid numeric input.

---

## Author

University project – Python OOP module.
