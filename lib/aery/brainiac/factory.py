import random
import string
from collections import Counter

import matplotlib.pyplot as plt

from lib.aery.brainiac.braincell import Braincell
from lib.aery.wave_functions.factory import WaveFunctionFactory


class BrainFactory:
    def __init__(self, number_of_brains=10, wave_function_factory=None, sizes=None, names=None):
        if names is not None and names is not None and len(names) != number_of_brains:
            raise ValueError('Number of brains must equal the number of brains, for the moment')
        self.number_of_brains = number_of_brains
        self.sizes = sizes if sizes and len(sizes) == number_of_brains else [300] * number_of_brains
        self.wave_function_factory = wave_function_factory if wave_function_factory else WaveFunctionFactory(number=number_of_brains)
        self.brains = self._create_brains()

    def _create_brains(self):
        brains = []
        for size, wave_function in zip(self.sizes, self.wave_function_factory):
            brains.append(Braincell(wave_function, size=size))
        return brains

    def get_brain(self, index):
        if index < 0 or index >= self.number_of_brains:
            raise IndexError("Braincell index out of range")
        return self.brains[index]

    def __getitem__(self, index):
        return self.get_brain(index)

    def __len__(self):
        return self.number_of_brains


if __name__ == "__main__":
    brain_factory = BrainFactory(number_of_brains=5)
    alphabet = string.ascii_uppercase

    # Use Counter instead of a dictionary for storing frequencies
    samples_per_brain = 1000

    for brain in brain_factory:
        frequencies = Counter()
        for _ in range(samples_per_brain):
            chosen_char = brain.choice(alphabet)
            frequencies[chosen_char] += 1

        # Plot the histogram after all brains have made their choices
        plt.bar(frequencies.keys(), frequencies.values())
        plt.xlabel('Alphabet Letter')
        plt.ylabel('Frequency')
        plt.title('Braincell choice frequency')
        plt.show()

    # Do the sampling with random.choice and plot results

    for _ in brain_factory:
        frequencies = Counter()
        for _ in range(samples_per_brain):
            chosen_char = random.choice(alphabet)
            frequencies[chosen_char] += 1

        # Plot the histogram after all brains have made their choices
        plt.bar(frequencies.keys(), frequencies.values())
        plt.xlabel('Alphabet Letter')
        plt.ylabel('Frequency')
        plt.title('Random Choice frequency')
        plt.show()
