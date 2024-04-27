import itertools
import random


def random_permutation_generator(iterable):
    pool = tuple(iterable)
    n = len(pool)

    for _ in range(n):
        indices = list(range(n))
        random.shuffle(indices)

        yield tuple(pool[i] for i in indices)


def random_permutations(iterable, number_permutations):
    return itertools.islice(random_permutation_generator(iterable), number_permutations)
