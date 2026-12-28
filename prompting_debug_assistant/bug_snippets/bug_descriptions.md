## Bug 1 – bug1.py

**Intended Behavior**: Return the last n items of a list.  
**Issue Type**: Off-by-one error.  
**Notes**: Returns n + 1 items; wrong result when n == len(items).

---

## Bug 2 – bug2.py

**Intended Behavior**: Return the average score of a list of students, or 0 for an empty list.  
**Issue Type**: Runtime exception.  
**Notes**: Crashes with ZeroDivisionError on an empty list.

---

## Bug 3 – bug3.js

**Intended Behavior**: Return the numeric sum of prices given as strings.  
**Issue Type**: Misuse of data types.  
**Notes**: Returns the string "010257" instead of 42.

---

## Bug 4 – bug4.js

**Intended Behavior**: Return the even numbers of an array.  
**Issue Type**: Syntax error.  
**Notes**: The file does not parse.

---

## Bug 5 – bug5.c

**Intended Behavior**: Return the largest value of a non-empty integer array.  
**Issue Type**: Loop bound error and wrong initial value.  
**Notes**: Reads past the array and returns 0 when all values are negative.
