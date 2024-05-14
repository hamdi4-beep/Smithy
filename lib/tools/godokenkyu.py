"""
Godokenkyu: Study of Combinations
"""
import itertools

import scipy.special

from lib.tools.standard import *


class Godo:
    """
    Abstract class for combination objects.
    Iterable input is processed and combinations are generated through subclasses.
    Utilizes a cache to store and retrieve previously calculated results.
    """

    def __init__(self, iterable):
        self.iterable = iterable
        self.cache = {}  # Cache to store results

    def selection(self, index):
        """Generate a random selection - should be overridden by subclasses."""
        raise NotImplementedError("This method should be overridden by subclasses")

    def random_selection(self):
        return self.selection(chaos_helper.randint(0, len(self)))

    def __getitem__(self, index):
        # Checks the cache or computes and stores in cache before returning combination at index.
        if index < 0 or index >= len(self):
            raise IndexError("Index out of range")
        if index not in self.cache:
            self.cache[index] = self.selection(index)
        return self.cache[index]

    def __len__(self):
        # Length of the combination set, computed using _calculate_length() method
        return self._calculate_length()

    def _calculate_length(self):
        """Calculate length - should be overridden by subclasses to define specific length calculation."""
        raise NotImplementedError("This method should be implemented by subclasses")

    def __iter__(self):
        # Iterates the combinations created until exhausted.
        for index in range(len(self)):
            yield self[index]


class PowerSet(Godo):
    """
    Computes the Power Set of an iterable - all possible combinations including empty and full set
    Inherits the Godo abstract class and implements its abstract methods.
    """

    def selection(self, index):
        return (x for i, x in enumerate(self.iterable) if index & (1 << i))

    def _calculate_length(self):
        return 2 ** len(self.iterable)


class Combinations(Godo):
    """
    Computes all r-length combinations possible from the iterable.
    Inherits the Godo abstract class and implements its abstract methods.
    """

    def __init__(self, iterable, r):
        super().__init__(iterable)
        self.r = r

    def selection(self, index):
        return next(itertools.islice(itertools.combinations(self.iterable, self.r), index, None))

    def _calculate_length(self):
        return int(scipy.special.comb(len(self.iterable), self.r, exact=True))


class Permutations(Godo):
    """
    Computes all possible r-length permutations of the iterable.
    Inherits the Godo abstract class and implements its abstract methods.
    """

    def __init__(self, iterable, r=None):
        super().__init__(iterable)
        self.r = r if r is not None else len(self.iterable)

    def selection(self, index):
        return next(itertools.islice(itertools.permutations(self.iterable, self.r), index, None))

    def _calculate_length(self):
        n = len(self.iterable)
        r = self.r
        return int(scipy.special.perm(n, r, exact=True))

class CartesianProduct(Godo):
    """
    Computes the Cartesian product of input iterables.
    Inherits the Godo abstract class and implements its abstract methods.
    """

    def __init__(self, *iterables):
        super().__init__(iterables)

    def selection(self, index):
        return next(itertools.islice(itertools.product(*self.iterable), index, None))

    def _calculate_length(self):
        return int(np.prod([len(it) for it in self.iterable]))  # Change scipy.special.prod() to numpy.prod()


class KPermutations(Godo):
    """
    Computes growth_rate-permutations for the iterable.
    Inherits the Godo abstract class and implements its abstract methods.
    """

    def __init__(self, iterable, k):
        super().__init__(iterable)
        self.k = k

    def selection(self, index):
        return next(itertools.islice(itertools.permutations(self.iterable, self.k), index, None))

    def _calculate_length(self):
        return int(scipy.special.perm(len(self.iterable), self.k, exact=True))

if __name__ == "__main__":
    print("Testing Godokenkyu")
    print("Tests disabled")
    # Non-Working test code, requires lib.aery.aerys.chaos
    # which doesn't seem to exist
    # a_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    # b_list = ["a", "b", "c", "d"]
    #
    # a_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    # b_list = ["a", "b", "c", "d"]
    #
    # # Test PowerSet
    # print("\nTesting PowerSet:")
    # powerset = PowerSet(a_list[:3])  # Let's test with the first 3 elements
    # num_powersets = chaos.randint(1, len(powerset))
    # for i in chaos.range(powerset, num_powersets):
    #     print(f"PowerSet Index {i}: ", list(powerset[i]))
    #
    # # Test PowerSet
    # print("\nTesting PowerSet:")
    # powerset = PowerSet(a_list[:3])  # Tests with the first 3 elements
    # num_powersets = chaos.randint(1, len(powerset))
    # for i in chaos.range(powerset, num_powersets):
    #     print(f"PowerSet Index {i}: ", list(powerset[i]))
    #
    # # Test Combinations
    # print("\nTesting Combinations:")
    # combinations = Combinations(a_list, 3)
    # num_combinations = chaos.randint(1, len(combinations))
    # for i in chaos.range(combinations, num_combinations):
    #     print(f"Combinations Index {i}: ", list(combinations[i]))
    #
    # # Test Permutations
    # print("\nTesting Permutations:")
    # permutations = Permutations(a_list[:3])  # Tests with the first 3 elements
    # num_permutations = chaos.randint(1, len(permutations))
    # for i in chaos.range(permutations, num_permutations):
    #     print(f"Permutations Index {i}: ", list(permutations[i]))
    #
    # # Test Cartesian product
    # print("\nTesting CartesianProduct:")
    # cartesian_product = CartesianProduct(a_list[:3], b_list)  # first 3 elements of a_list and b_list
    # num_cartesian_product = chaos.randint(1, len(cartesian_product))
    # for i in chaos.range(cartesian_product, num_cartesian_product):
    #     print(f"CartesianProduct Index {i}: ", list(cartesian_product[i]))
    #
    # # Test K-PERMUTATIONS
    # print("\nTesting K-Permutations:")
    # k_permutations = KPermutations(b_list, 2)  # all 2-length permutations from b_list
    # num_k_permutations = chaos.randint(1, len(k_permutations))
    # for i in chaos.range(k_permutations, num_k_permutations):
    #     print(f"K-Permutations Index {i}: ", list(k_permutations[i]))
