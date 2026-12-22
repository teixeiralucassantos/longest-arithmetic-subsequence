"""Finding the length of the longest arithmetic subsequence of a
list of numbers - a subsequence whose consecutive elements all
share the same difference - built from scratch via dynamic
programming keyed on (index, common difference) pairs."""

from __future__ import annotations

__all__ = ["longest_arithmetic_subsequence_length"]


def longest_arithmetic_subsequence_length(numbers: list[int]) -> int:
    """Returns the length of the longest arithmetic subsequence
    that can be formed by deleting zero or more elements from
    `numbers` (without changing the order of what remains), where
    consecutive elements of the subsequence must differ by the
    same constant amount throughout.

    A dictionary is kept per index: `table[i]` maps a common
    difference `d` to the length of the longest arithmetic
    subsequence ending at index `i` with that particular
    difference. For every pair of indices `(j, i)` with `j < i`,
    the difference `d = numbers[i] - numbers[j]` is computed, and
    `table[i][d]` is extended from `table[j][d]` (if a
    subsequence with that same difference already ends at `j`) or
    started fresh at length `2` (the pair `numbers[j], numbers[i]`
    itself, the shortest possible arithmetic subsequence with that
    difference) - whichever gives a longer result. Using a
    dictionary rather than a full 2D array keyed by every possible
    difference value keeps the approach memory-efficient regardless
    of how large the input values are.
    """
    if len(numbers) < 2:
        return len(numbers)

    table: list[dict[int, int]] = [dict() for _ in numbers]
    longest_length = 2

    for i in range(len(numbers)):
        for j in range(i):
            difference = numbers[i] - numbers[j]
            table[i][difference] = table[j].get(difference, 1) + 1
            longest_length = max(longest_length, table[i][difference])

    return longest_length
