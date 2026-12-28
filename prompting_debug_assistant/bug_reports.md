# Bug Reports

## Bug Report – bug1.py
- **Summary**: The function returns one item too many.
- **Root Cause**: An extra `- 1` in the start index.
- **Resolution**: AI suggestion: `start = len(items) - n`. No manual edits.
- **Lesson Learned**: Test boundary values such as n = 0 and n = len.

## Bug Report – bug2.py
- **Summary**: Crash on an empty list.
- **Root Cause**: Division by `len(students)` without checking for zero.
- **Resolution**: AI suggestion: early `return 0`. No manual edits.
- **Lesson Learned**: Decide what empty input means before writing the formula.

## Bug Report – bug3.js
- **Summary**: The total is a concatenated string.
- **Root Cause**: String values added with `+=`.
- **Resolution**: AI suggestion: `Number(prices[i])`. No manual edits.
- **Lesson Learned**: Convert external input to the right type before using it.

## Bug Report – bug4.js
- **Summary**: The file fails to parse.
- **Root Cause**: Missing closing brace of the `for` loop.
- **Resolution**: AI suggestion: add the brace. No manual edits.
- **Lesson Learned**: A syntax error may be reported far from where it happens.

## Bug Report – bug5.c
- **Summary**: Out-of-bounds read and wrong maximum for negative values.
- **Root Cause**: `i <= len` and `max = 0`.
- **Resolution**: AI suggestion: start from `values[0]` and use `i < len`. No manual edits.
- **Lesson Learned**: One symptom can hide two bugs; run C code with a sanitizer.
