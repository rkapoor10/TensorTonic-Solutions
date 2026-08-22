import numpy as np
from collections import Counter

def mean_median_mode(x):
    """
    Compute mean, median, and mode.
    """
    # Write code here
    x = np.asarray(x)

    mean = float(np.mean(x))
    median = float(np.median(x))

    counts = Counter(x)
    maxFreq = max(counts.values())

    candidates = []
    for val, freq in counts.items():
        if freq == maxFreq:
            candidates.append(val)

# 2. Pick the smallest candidate as the tie-breaker and convert to float
    mode = float(min(candidates))

    return mean, median, mode
    pass