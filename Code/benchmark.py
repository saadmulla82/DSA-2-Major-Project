"""Benchmark: runtime vs input size n. Saves results.csv and runtime_graph.png."""
import csv, random, time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from algorithms import exhaustive, prefix_sums, kadane

random.seed(1)
# Each algorithm gets sizes that are practical for it (O(n^3) explodes fast).
SIZES = {
    "Exhaustive O(n^3)":   (exhaustive,  [10, 20, 40, 80, 120, 160, 200]),
    "Prefix sums O(n^2)":  (prefix_sums, [10, 50, 100, 200, 500, 1000, 2000, 3000]),
    "Kadane O(n)":         (kadane,      [10, 100, 1000, 10_000, 100_000, 1_000_000]),
}

def time_it(f, arr, repeats):
    best = float("inf")
    for _ in range(repeats):                 # keep the fastest run (least noise)
        t = time.perf_counter(); f(arr); best = min(best, time.perf_counter() - t)
    return best * 1000                       # milliseconds

rows = []
for label, (f, sizes) in SIZES.items():
    for n in sizes:
        arr = [random.randint(-100, 100) for _ in range(n)]
        ms = time_it(f, arr, 3 if n >= 1000 or "n^3" in label else 5)
        rows.append((label, n, ms))
        print(f"{label:20s} n={n:>8,}  {ms:12.4f} ms")

with open("results.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["algorithm", "n", "time_ms"]); w.writerows(rows)

fig, ax = plt.subplots(1, 2, figsize=(13, 5))
for label in SIZES:
    pts = [(n, ms) for l, n, ms in rows if l == label]
    for a in ax:
        a.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", label=label)
ax[0].set_title("Runtime vs input size (linear axes)")
ax[1].set_title("Runtime vs input size (log-log axes)")
ax[1].set_xscale("log"); ax[1].set_yscale("log")
for a in ax:
    a.set_xlabel("n (number of days)"); a.set_ylabel("time (ms)"); a.grid(alpha=.3); a.legend()
ax[0].set_xlim(0, 3200)                      # linear plot: zoom to where curves are comparable
plt.tight_layout(); plt.savefig("runtime_graph.png", dpi=150)
print("\nSaved results.csv and runtime_graph.png")