# Test Cases

All test cases below were executed against `savings_growth.py` using `python3 savings_growth.py`.

| Test Case | Inputs (`first`, `second`, `month`) | Expected Behavior / Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| Standard case (`n = 7`) | `1`, `1`, `7` | Sequence `[1, 1, 2, 3, 5, 8, 13]`, nth value `13`, calls `25`, updates `5`, agree `True` | Sequence `[1, 1, 2, 3, 5, 8, 13]`, Recursive `13`, Iterative `13`, Calls `25`, Updates `5`, Agree `True` | Pass |
| First month (`n = 1`) | `1`, `1`, `1` | Sequence `[1]`, nth value `1`, calls `1`, updates `0`, agree `True` | Sequence `[1]`, Recursive `1`, Iterative `1`, Calls `1`, Updates `0`, Agree `True` | Pass |
| Second month (`n = 2`) | `1`, `1`, `2` | Sequence `[1, 1]`, nth value `1`, calls `1`, updates `0`, agree `True` | Sequence `[1, 1]`, Recursive `1`, Iterative `1`, Calls `1`, Updates `0`, Agree `True` | Pass |
| Zero month (`n = 0`) | `1`, `1`, `0` | `Invalid month number` | `Invalid month number` | Pass |
| Negative month (`n = -3`) | `1`, `1`, `-3` | `Invalid month number. Enter a positive integer.` | `Invalid month number. Enter a positive integer.` | Pass |
| Non-integer input (`abc`) | `1`, `1`, `abc` | `Invalid month number. Enter a positive integer.` | `Invalid month number. Enter a positive integer.` | Pass |
