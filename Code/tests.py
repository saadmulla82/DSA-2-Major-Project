"""Validation: 12 hand-checkable cases + invalid inputs + 2000 random cross-checks."""
import random
from algorithms import exhaustive, prefix_sums, kadane

ALGOS = [("Exhaustive", exhaustive), ("Prefix sums", prefix_sums), ("Kadane", kadane)]

# (name, input, expected (sum, start, end))
CASES = [
    ("1  Textbook example",       [-2, 1, -3, 4, -1, 2, 1, -5, 4], (6, 3, 6)),
    ("2  Single element",         [7],                              (7, 0, 0)),
    ("3  Single negative",        [-5],                             (-5, 0, 0)),
    ("4  All positive",           [1, 2, 3, 4],                     (10, 0, 3)),
    ("5  All negative",           [-8, -3, -6, -2, -5],             (-2, 3, 3)),
    ("6  All zeros",              [0, 0, 0],                        (0, 0, 0)),
    ("7  Tie (earliest wins)",    [100, -100, 100],                 (100, 0, 0)),
    ("8  Best at the start",      [5, -10, 2, 1],                   (5, 0, 0)),
    ("9  Best at the end",        [-3, -1, 4, 5],                   (9, 2, 3)),
    ("10 Reset in the middle",    [2, -5, 4],                       (4, 2, 2)),
    ("11 Whole array is best",    [3, -1, 5, -1, 2],                (8, 0, 4)),
    ("12 Two equal separate peaks", [4, -10, 4],                    (4, 0, 0)),
]

failed = 0
print(f"{'Case':30s} {'Expected':16s} Exhaustive  Prefix  Kadane")
for name, arr, expected in CASES:
    marks = []
    for _, f in ALGOS:
        ok = f(arr) == expected
        failed += not ok
        marks.append("PASS" if ok else "FAIL")
    print(f"{name:30s} {str(expected):16s} {marks[0]:10s}  {marks[1]:6s}  {marks[2]}")

# Invalid input handling
print("\nInvalid input handling:")
for label, bad in [("empty list", []), ("not a list", "abc"), ("float inside", [1, 2.5]), ("None", None)]:
    for name, f in ALGOS:
        try:
            f(bad)
            print(f"  {label:12s} {name:12s} FAIL (no error)"); failed += 1
        except (ValueError, TypeError):
            pass
    print(f"  {label:12s} -> all three raise an error: PASS")

# Random cross-check: all three must agree, including indices (tie rule)
random.seed(42)
for _ in range(2000):
    n = random.randint(1, 12)
    arr = [random.randint(-6, 6) for _ in range(n)]   # small range -> many ties
    r = [f(arr) for _, f in ALGOS]
    if not (r[0] == r[1] == r[2]):
        failed += 1
        print("MISMATCH", arr, r)
print("\n2000 random arrays (many ties): all three identical" if failed == 0 else "\nSome checks failed")
print("ALL TESTS PASSED" if failed == 0 else f"{failed} FAILED")