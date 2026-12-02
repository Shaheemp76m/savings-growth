# Algorithms

## 1. Recursive Algorithm (`recursive_growth`)

1. Input `first`, `second`, and `n`.
2. If `n == 1`, return `(first, 1)`.
3. Else if `n == 2`, return `(second, 1)`.
4. Else:
   - Recursively compute `value1, calls1 = recursive_growth(first, second, n - 1)`.
   - Recursively compute `value2, calls2 = recursive_growth(first, second, n - 2)`.
   - Set `value = value1 + value2`.
   - Set `calls = calls1 + calls2 + 1`.
   - Return `(value, calls)`.

### Complexity Note
Each call for `n >= 3` branches into two recursive calls, recalculating overlapping subproblems multiple times.

## 2. Iterative Dynamic Programming Algorithm (`iterative_growth`)

1. Input `first`, `second`, and `n`.
2. Create list `sequence = [first]`.
3. If `n >= 2`, append `second` to `sequence`.
4. Initialize `updates = 0`.
5. Loop `i` from `2` to `n - 1`:
   - Compute `next_value = sequence[i - 1] + sequence[i - 2]`.
   - Append `next_value` to `sequence`.
   - Increment `updates` by `1`.
6. Return `(sequence, updates)`.

### Complexity Note
Each month from `3` to `n` is computed exactly once using previously stored list elements, resulting in `n - 2` updates for `n >= 2` and `0` updates for `n <= 2`.

## 3. Input Validation

1. Read `month` as a string using `input()`.
2. Check `month.isdigit()`.
   - If false (e.g., negative numbers like `"-3"` or text like `"abc"`), print `"Invalid month number. Enter a positive integer."`.
   - If true, convert `n = int(month)`.
   - If `n <= 0` (e.g., `0`), print `"Invalid month number"`.
   - Otherwise, run both algorithms and display the results and comparison.
