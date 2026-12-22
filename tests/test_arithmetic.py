import random
from itertools import combinations

from longest_arithmetic_subsequence import longest_arithmetic_subsequence_length


def _brute_force(numbers):
    n = len(numbers)
    if n < 2:
        return n

    best = 2
    for size in range(3, n + 1):
        for combo in combinations(numbers, size):
            differences = {combo[i + 1] - combo[i] for i in range(len(combo) - 1)}
            if len(differences) == 1:
                best = max(best, size)

    return best


class TestLongestArithmeticSubsequenceLength:
    def test_the_whole_list_is_already_arithmetic(self):
        assert longest_arithmetic_subsequence_length([3, 6, 9, 12]) == 4

    def test_a_subsequence_must_be_extracted(self):
        assert longest_arithmetic_subsequence_length([9, 4, 7, 2, 10]) == 3

    def test_a_longer_example_requiring_a_non_trivial_subsequence(self):
        assert longest_arithmetic_subsequence_length([20, 1, 15, 3, 10, 5, 8]) == 4

    def test_an_empty_list(self):
        assert longest_arithmetic_subsequence_length([]) == 0

    def test_a_single_element(self):
        assert longest_arithmetic_subsequence_length([5]) == 1

    def test_two_elements_are_trivially_arithmetic(self):
        assert longest_arithmetic_subsequence_length([1, 2]) == 2


class TestRandomStressAgainstBruteForceCombinations:
    def test_many_random_lists_match_an_exhaustive_combination_search(self):
        """The core correctness property: the (index, difference)
        dynamic programming table must match a brute-force
        reference that checks every possible subsequence of size
        3 or more directly for a constant difference, across many
        random lists (kept small since the brute-force reference
        is itself exponential)."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(0, 8)
            numbers = [rng.randint(0, 10) for _ in range(n)]
            assert longest_arithmetic_subsequence_length(numbers) == _brute_force(
                numbers
            )
