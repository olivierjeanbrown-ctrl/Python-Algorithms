# pattern-practice

Algorithmic problem-solving exercises in Python. 

## Problems

| File | Pattern | Difficulty |
|---|---|---|
| `Vessel ID Repeats.py` | Hash Set 
| `Voltage Readings.py` | Converging Two Pointers 
| `Daily Net Earnings.py` | Dynamic Programming (Kadane's Algorithm) 
| `System Logs Substrings.py` | Sliding Window 
| `Grouping Product Codes.py` | Hash Map Grouping
| `Interval Indices.py` | Converging Two Pointers

## Patterns Covered

**Hash Set** — detect existence or duplicates in O(1) time by storing seen values as you iterate.

**Hash Map Grouping** — group items by a canonical key derived from their content. Useful when order is irrelevant and identity is defined by composition.

**Sliding Window** — maintain a contiguous window between two same-direction pointers. Expand right, contract left when a condition is violated. Used for longest or shortest substring or subarray problems.

**Kadane's Algorithm** — single-pass dynamic programming. At each element, decide whether to extend the current running sum or start fresh. Tracks the best value seen throughout.

**Converging Two Pointers** — one pointer at each end of a sorted array moving toward each other. Move based on whether the current combined value is too high or too low. Requires sorted input.

All solutions written in Python 3.
