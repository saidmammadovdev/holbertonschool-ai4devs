# AI Debug Log

Prompt used for every snippet, followed by the code and its output:
"This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

## Bug 1 – bug1.py
**Output given**: `[2, 3, 4, 5]` for n=3 and `[5]` for n=5.
**AI Diagnosis**: `start = len(items) - n - 1` begins one element too early. When n == len(items), start is -1, which Python reads as "the last element".
**Suggested Fix**: `start = len(items) - n`.
**Alternative Fixes Tested**: `return items[-n:]`. Rejected: for n = 0 it returns the whole list, because -0 == 0.
**Result**: The first fix works, including n = 0 and n = len(items).

## Bug 2 – bug2.py
**Stack trace given**: `ZeroDivisionError: division by zero` in `average_score`, on `return total / len(students)`.
**AI Diagnosis**: An empty list has length 0, so the division fails.
**Suggested Fix**: Return 0 early with `if not students:`.
**Alternative Fixes Tested**: None.
**Result**: Fix works.

## Bug 3 – bug3.js
**Output given**: `010257`.
**AI Diagnosis**: The prices are strings, so `+=` concatenates them onto 0 instead of adding.
**Suggested Fix**: `total += Number(prices[i]);`
**Alternative Fixes Tested**: `parseInt(prices[i], 10)`. Rejected: it drops decimals ("9.99" + "0.01" gives 9, not 10).
**Result**: `Number()` works.

## Bug 4 – bug4.js
**Stack trace given**: `SyntaxError: Unexpected end of input`.
**AI Diagnosis**: The closing brace of the `for` loop is missing, so the function is never closed. The error points to the end of the file, not to the real location.
**Suggested Fix**: Add `}` before `return result;`.
**Alternative Fixes Tested**: None.
**Result**: Fix works.

## Bug 5 – bug5.c
**Output given**: AddressSanitizer `stack-buffer-overflow`, READ of size 4 in `max_value`.
**AI Diagnosis**: `i <= len` reads `values[len]`, which is outside the array. Also, `max = 0` is larger than every value in an all-negative array.
**Suggested Fix**: `max = values[0]` and loop `for (i = 1; i < len; i++)`.
**Alternative Fixes Tested**: Changing only `<=` to `<`. Rejected: it still prints 0 instead of -3.
**Result**: The full fix works. It assumes len >= 1.
