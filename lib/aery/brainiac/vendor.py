import os
import random
import string
from collections import Counter

import dill
from matplotlib import pyplot as plt

from lib.tools.constants import brains_dir


class BrainVendor:
    def __init__(self, brains_dir):
        self.brains_dir = brains_dir
        self.brains = self._load_brains()

    def __len__(self):
        return len(self.brains)

    def _load_brains(self):
        brains = []
        if not os.path.exists(self.brains_dir):
            print('No brains found')
            return brains
        for file in os.listdir(self.brains_dir):
            filepath = os.path.join(self.brains_dir, file)
            if os.path.isdir(filepath):
                continue
            with open(filepath, 'rb') as f:
                try:
                    brains.append(dill.load(f))
                except Exception as e:
                    RuntimeWarning(f"Couldn't load dill file: {filepath}")
        return brains

    def get_brain(self, index):
        if index < 0 or index >= len(self.brains):
            raise IndexError("Braincell index out of range")
        return self.brains[index]

    def __getitem__(self, index):
        return self.get_brain(index)


if __name__ == "__main__":
    brain_factory = BrainVendor(brains_dir=brains_dir)
    alphabet = string.ascii_uppercase
    samples_per_brain = 1000

    for brain in brain_factory:
        frequencies = Counter()
        for _ in range(samples_per_brain):
            chosen_char = brain.choice(alphabet)
            frequencies[chosen_char] += 1

        plt.bar(frequencies.keys(), frequencies.values())
        plt.xlabel('Alphabet Letter')
        plt.ylabel('Frequency')
        plt.title('Braincell choice frequency')
        plt.show()

    for _ in range(len(brain_factory)):
        frequencies = Counter()
        for _ in range(samples_per_brain):
            chosen_char = random.choice(alphabet)
            frequencies[chosen_char] += 1

        plt.bar(frequencies.keys(), frequencies.values())
        plt.xlabel('Alphabet Letter')
        plt.ylabel('Frequency')
        plt.title('Random Choice frequency')
        plt.show()