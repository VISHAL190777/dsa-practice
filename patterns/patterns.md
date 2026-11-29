# DSA Patterns Notes

These notes summarize patterns I have used while solving beginner-level problems.

## 1. Brute Force

**Idea:** Try all possible candidates until the answer is found.

**Examples:** Two Sum (initial approach), Kids With Candies, Smaller Numbers Than Current.

**How to identify it:**
- The problem asks you to check every pair or combination.
- A straightforward solution uses nested loops.

**Typical complexity:** O(n²) for checking every pair.

## 2. Digit Extraction

**Idea:** Take digits from a number using remainder and integer division.

```python
while num > 0:
    digit = num % 10
    num //= 10
```

**Examples:** Palindrome Number, Add Digits, Count Digits That Divide a Number, Even Number of Digits.

## 3. Counting

**Idea:** Increase a counter whenever a condition is true.

```python
count = 0
for value in values:
    if condition:
        count += 1
```

**Examples:** Count Odd Numbers, Even Digit Count, Smaller Numbers Than Current.

## 4. Simulation

**Idea:** Follow the instructions in the problem step by step.

**Examples:** Fizz Buzz, Add Strings.

## 5. Comparison

**Idea:** Compare values to find which is larger, smaller, or equal.

**Examples:** Kids With Candies, Smaller Numbers Than Current.

---

## Patterns to Learn Next

### Hashing
Store values in a dictionary so that they can be looked up quickly. The optimized Two Sum solution is a useful example.

### Two Pointers
Use two indices to process a sequence, often moving them toward each other or in the same direction.

### Prefix Sum
Store running totals so that range-sum questions can be answered efficiently.

## Learning reminders

- Start with a solution you understand.
- Test it with small examples and edge cases.
- Explain why it works.
- Analyze time and space complexity.
- Then look for a more efficient approach.

## Current goals

- Learn when a dictionary can replace repeated searching.
- Recognize common problem patterns.
- Improve solutions when the constraints require it.
