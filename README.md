# Savings Growth and Fibonacci Comparison

A Python microproject for **Algorithmic Thinking with Python** at **MEA Engineering College** (Team Project).

## Project Overview

This project models monthly savings growth using a Fibonacci-like recurrence relation, where each month's savings is the sum of the previous two months' savings starting from two user-defined initial values. It implements both a **recursive** approach and an **iterative dynamic programming** approach, verifies that both produce the same result, and compares their performance by counting recursive function calls and iterative updates.

## Problem Statement

Given two initial savings values for Month 1 (`first`) and Month 2 (`second`), and a positive integer `n` representing the month number:
1. Compute the savings value at month `n` using recursion.
2. Compute the complete savings sequence up to month `n` using an iterative list-based (dynamic programming) approach.
3. Count the total number of recursive function calls and the total number of iterative updates.
4. Verify that both methods agree on the `n`-th value and handle invalid month inputs cleanly.

## Objectives

- Understand and apply basic Python constructs: functions, recursion, lists, loops, conditionals, and input/output.
- Compare the computational work of naive recursion against iterative dynamic programming.
- Observe how overlapping subproblems cause exponential growth in recursive function calls compared to linear updates in iteration.

## Algorithms Used

### 1. Recursive Approach (`recursive_growth`)

- **Base cases:**
  - If `n == 1`, return `(first, 1)`.
  - If `n == 2`, return `(second, 1)`.
- **Recursive step:**
  - Compute `value1, calls1 = recursive_growth(first, second, n - 1)`
  - Compute `value2, calls2 = recursive_growth(first, second, n - 2)`
  - Return `(value1 + value2, calls1 + calls2 + 1)`.

### 2. Iterative Dynamic Programming Approach (`iterative_growth`)

- Initialize `sequence = [first]`.
- If `n >= 2`, append `second` to `sequence`.
- Initialize `updates = 0`.
- For `i` from `2` to `n - 1`:
  - Compute `next_value = sequence[i - 1] + sequence[i - 2]`.
  - Append `next_value` to `sequence`.
  - Increment `updates` by `1`.
- Return `(sequence, updates)`.

## How Recursion Works

In the recursive method, finding the value for month `n` breaks the problem into two smaller subproblems: month `n - 1` and month `n - 2`. Each of these calls breaks down further until reaching the base cases (`n == 1` or `n == 2`). Because the same subproblems (such as month 3 or month 4) are solved repeatedly, the number of function calls grows rapidly as `n` increases.

## How Iterative Dynamic Programming Works

In the iterative method, we store already-computed monthly values in a Python list (`sequence`). Starting from the first two months, each subsequent month is computed once by adding the previous two stored values. No subproblem is ever recomputed, so the number of updates is only `n - 2` for `n >= 2` (and `0` for `n = 1` or `n = 2`).

## Sample Execution

```text
SAVINGS GROWTH AND FIBONACCI COMPARISON
Enter first value: 1
Enter second value: 1
Enter month number: 7

--- RESULTS ---
Sequence: [1, 1, 2, 3, 5, 8, 13]
Recursive nth value: 13
Iterative nth value: 13

--- PERFORMANCE COMPARISON ---
Recursive function calls: 25
Iterative updates: 5

Both methods agree: True
```

## Performance Comparison

| Month (`n`) | Initial Values | `n`-th Value | Recursive Function Calls | Iterative Updates |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 1, 1 | 1 | 1 | 0 |
| 2 | 1, 1 | 1 | 1 | 0 |
| 7 | 1, 1 | 13 | 25 | 5 |

For `n = 7`, recursion requires **25** function calls whereas the iterative approach performs only **5** updates while producing the exact same result (`13`) and the full sequence.

## How to Run the Program

1. Ensure Python 3 is installed on your system.
2. Open a terminal in the project directory.
3. Run:

```bash
python3 savings_growth.py
```

4. Enter the first value, second value, and month number when prompted.

## Repository Structure

```text
savings-growth/
├── .gitignore
├── README.md
├── savings_growth.py
└── report/
    ├── algorithm.md
    ├── problem_statement.md
    └── test_cases.md
```
