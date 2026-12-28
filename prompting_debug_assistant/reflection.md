# Reflection on AI-Assisted Debugging

## Introduction
This project used five small buggy programs in Python, JavaScript and C. An AI assistant was asked to explain each problem and propose a fix, and every fix was then run against test cases. The snippets were small and purpose-built, so the exercise shows the debugging workflow better than it measures how good the AI is on unfamiliar code.

## AI Strengths
The easiest bugs were the ones that produced a clear message or a clearly wrong value. `ZeroDivisionError` in bug2 named the exact line, and the output `010257` in bug3 immediately showed that strings were being joined instead of added. The AI was also useful for comparing alternatives. For bug3 it tested `parseInt` against `Number()` and showed that `parseInt` silently drops decimals.

## AI Weaknesses
No suggested fix failed its tests, but that should not be read as proof of reliability. The programs were short and self-contained. Some alternatives that looked reasonable were wrong: `items[-n:]` in bug1 returns the whole list when n is zero. Such a mistake is easy to accept if only the common case is tested. The hardest snippet was bug5, because it contained two problems. Fixing only the loop bound removed the memory error, yet the program still printed 0 instead of -3.

## Human Role
The intended behavior has to come from a person. Whether the average of an empty list should be 0, `None` or an error is a product decision, not something the code can answer. A developer also has to choose the edge cases, check that the tests really express the requirement, and understand a fix before accepting it. In a large codebase, where the cause may be far from the symptom, as the missing brace in bug4 hints, this context matters even more.

## Trust and Speed
The level of trust should depend on evidence. A diagnosis that matches the stack trace and passes boundary tests can be accepted with reasonable confidence. A confident explanation without a test should be treated as a hypothesis. For these bugs, writing the tests took more effort than getting the explanations, so AI shortened diagnosis far more than verification.

## Conclusion
AI made the loop of explaining, fixing and testing faster for small bugs. The most valuable habit was not trusting the explanation by itself: every suggestion was executed, including the rejected ones. A good prompt includes the code, the stack trace or actual output, and the expected result. AI works well as a fast second reviewer, while responsibility for correctness stays with the developer.
