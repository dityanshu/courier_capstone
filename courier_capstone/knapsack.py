"""knapsack.py - Phase 2b: choose the best set of parcels for ONE delivery trip.

Algorithm: 0/1 KNAPSACK (Dynamic Programming)
  capacity = van load limit (kg), item weight = parcel weight,
  item value = parcel priority.  Goal: maximise total priority within capacity.
  dp[i][w] = best value using the first i parcels with capacity w
  Time O(n*W), Space O(n*W)  (full table kept so we can trace back the chosen set
  and print it as evidence).
"""


def knapsack(parcels, capacity):
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wt, val = parcels[i - 1].weight, parcels[i - 1].priority
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]                      # skip parcel i
            if wt <= w:                                   # or take parcel i
                dp[i][w] = max(dp[i][w], dp[i - 1][w - wt] + val)

    # trace back to find which parcels were selected
    chosen, w = [], capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(parcels[i - 1])
            w -= parcels[i - 1].weight
    chosen.reverse()
    return dp[n][capacity], chosen, dp


def print_dp_table(dp, parcels, capacity, max_cols=None):
    """Pretty-print the DP table (rows = parcels, cols = capacity)."""
    cols = capacity + 1 if max_cols is None else min(capacity + 1, max_cols)
    print("      cap | " + " ".join(f"{w:>3}" for w in range(cols)))
    print("   " + "-" * (9 + 4 * cols))
    for i in range(len(dp)):
        label = "none" if i == 0 else f"P{parcels[i-1].pid}"
        print(f"  {label:>8} | " + " ".join(f"{dp[i][w]:>3}" for w in range(cols)))
