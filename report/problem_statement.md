# Problem Statement

## Course Details
- **Course:** Algorithmic Thinking with Python
- **Institution:** MEA Engineering College
- **Project:** Savings Growth and Fibonacci Comparison (Team Project)

## Background

A savings plan can be modeled using a generalized Fibonacci sequence where the savings in Month 1 (`first`) and Month 2 (`second`) are chosen by the user, and every subsequent month's savings is the sum of the previous two months:

$$S(1) = \text{first}, \quad S(2) = \text{second}, \quad S(n) = S(n - 1) + S(n - 2) \text{ for } n \ge 3$$

## Problem Definition

Write a Python program using basic programming constructs (functions, recursion, lists, loops, conditionals, and standard input/output) that:

1. Accepts two initial integer values (`first` and `second`) and a month number (`month`).
2. Validates that the month input is a positive integer.
3. Calculates the `n`-th month's value using a recursive function while counting the total number of recursive calls.
4. Calculates the complete sequence up to month `n` using an iterative dynamic programming approach while counting the number of updates performed.
5. Displays the full sequence, both `n`-th values, the performance counts, and whether both methods agree.
