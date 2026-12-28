# Fix Validation

Python and Node.js tests ran on Windows; C tests ran with gcc under WSL (with AddressSanitizer).

## Bug 1 – bug1_fixed.py
- **Input**: [1,2,3,4,5] with n = 3, 5, 1, 0
- **Expected Output**: [3,4,5], [1,2,3,4,5], [5], []
- **Actual Output**: [3,4,5], [1,2,3,4,5], [5], [] ✅

## Bug 2 – bug2_fixed.py
- **Input**: scores [80,90], [], [70]
- **Expected Output**: 85.0, 0, 70.0
- **Actual Output**: 85.0, 0, 70.0 ✅

## Bug 3 – bug3_fixed.js
- **Input**: ["10","25","7"], [], ["9.99","0.01"]
- **Expected Output**: 42, 0, 10
- **Actual Output**: 42, 0, 10 ✅

## Bug 4 – bug4_fixed.js
- **Input**: [1,2,3,4,5,6], [], [1,3], [-2,0]
- **Expected Output**: [2,4,6], [], [], [-2,0]
- **Actual Output**: [2,4,6], [], [], [-2,0] ✅

## Bug 5 – bug5_fixed.c
- **Input**: {-8,-3,-11,-5}, {4,9,2}, {7}
- **Expected Output**: -3, 9, 7
- **Actual Output**: -3, 9, 7 ✅ (no AddressSanitizer errors)

No manual changes beyond the AI's suggested fixes were needed.
