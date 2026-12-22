# longest-arithmetic-subsequence

Finding the length of the longest arithmetic subsequence of a
list of numbers - a subsequence whose consecutive elements all
share the same difference - built entirely from scratch via
dynamic programming keyed on `(index, common difference)` pairs.

## Decisions worth knowing

- **A dictionary is kept per index, mapping a common difference
  to the length of the longest arithmetic subsequence ending at
  that index with that difference** - rather than a full 2D array
  indexed by every possible difference value, which would waste
  memory on differences that never actually occur in the input.
- **For every pair of indices `(j, i)` with `j < i`, the
  difference `d = numbers[i] - numbers[j]` is computed, and
  `table[i][d]` is extended from `table[j][d]`** if a subsequence
  with that same difference already ends at `j` - since appending
  `numbers[i]` onto that existing run preserves the constant
  difference - **or started fresh at length `2`** (just the pair
  `numbers[j], numbers[i]` itself) when no such run exists yet.
- **Every pair of indices is considered, not just adjacent ones**
  - this is what makes it a *subsequence* search (free to skip
  elements) rather than a *subarray* search (which would only
  need to compare adjacent elements).

## Usage

```python
from longest_arithmetic_subsequence import longest_arithmetic_subsequence_length

longest_arithmetic_subsequence_length([20, 1, 15, 3, 10, 5, 8])  # 4  (e.g. 20, 15, 10, 5)
longest_arithmetic_subsequence_length([3, 6, 9, 12])             # 4  (the whole list)
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a noisy-sensor-reading
scenario, an already-arithmetic list, degenerate cases (empty,
single element, two elements), and 150 random lists matched
against a brute-force reference that checks every possible
subsequence of size 3 or more directly for a constant difference.

- `test_many_random_lists_match_an_exhaustive_combination_search`
  is the strongest available correctness check - confirming the
  dictionary-based DP finds exactly the same length as exhaustively
  checking every subsequence, across many random lists.

## Known limitations

- Runs in O(n^2) time and, in the worst case, O(n^2) space (one
  dictionary entry per distinct difference seen at each index);
  for lists with many duplicate values or a narrow value range,
  actual memory usage is typically much lower than that worst case.
- Only returns the *length* of the longest arithmetic
  subsequence, not the subsequence itself; a caller wanting the
  actual sequence would need to additionally track, for each table
  entry, which earlier index it was extended from.
