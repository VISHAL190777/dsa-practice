# 🧠 DSA Patterns Notes

## 🔹 1. Brute Force Pattern

**Idea:** Try all possible combinations using loops.

**Used in:**

* Two Sum (initial solution)
* Kids With Candies
* Smaller Numbers Than Current

**How to पहचान (identify):**

* “Check every pair”
* Nested loops

**Time Complexity:** O(n²)

---

## 🔹 2. Digit Extraction Pattern

**Idea:** Break a number into digits using `% 10` and `// 10`

**Used in:**

* Palindrome Number
* Add Digits
* Count Digits That Divide a Number
* Even Number of Digits

**Template:**

```python
while num > 0:
    digit = num % 10
    num //= 10
```

---

## 🔹 3. Counting Pattern

**Idea:** Count something based on a condition

**Used in:**

* Count Odd Numbers
* Even Digit Count
* Smaller Numbers Than Current

**Template:**

```python
count = 0
for x in nums:
    if condition:
        count += 1
```

---

## 🔹 4. Simulation Pattern

**Idea:** Follow the problem step-by-step

**Used in:**

* Fizz Buzz
* Add Strings

---

## 🔹 5. Comparison Pattern

**Idea:** Compare elements with each other

**Used in:**

* Kids With Candies
* Smaller Numbers Than Current

---

# 🚀 Next Patterns to Learn

## 🔸 Hashing (IMPORTANT)

**Idea:** Store values in dictionary for fast lookup

**Example:**

* Two Sum (optimized)

---

## 🔸 Two Pointers

**Idea:** Use two indices instead of nested loops

**Example:**

* Palindrome (string)

---

## 🔸 Prefix Sum

**Idea:** Store cumulative sums

---

# 🔥 Key Learning

* First solve → Brute Force ✅
* Then improve → Optimized solution 🚀

---

# 📌 My Goal

👉 Move from O(n²) → O(n) solutions
👉 Start using dictionary (hashmap)
👉 Recognize patterns quickly

---
