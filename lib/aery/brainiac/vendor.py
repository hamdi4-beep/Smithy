import os
import dill
import string
import matplotlib.pyplot as plt
from collections import Counter
from lib.tools.standard import *


class BrainVendor:
    def __init__(self, brains_dir):
        self.brains_dir = brains_dir
        self.brains = self._load_brains()

    def __len__(self):
        return len(self.brains)
    def _load_brains(self):
        brains = []
        if not os.path.exists(self.brains_dir):
            return brains
        for file in os.listdir(self.brains_dir):
            with open(os.path.join(self.brains_dir, file), 'rb') as f:
                brains.append(dill.load(f))
        return brains

    def get_brain(self, index):
        if index < 0 or index >= len(self.brains):
            raise IndexError("Brain index out of range")
        return self.brains[index]

    def __getitem__(self, index):
        return self.get_brain(index)


if __name__ == "__main__":
    change_to_project_root()
    brains_dir = 'tmp/brains'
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
        plt.title('Brain choice frequency')
        plt.show()

    for _ in range(len(brain_factory)):
        frequencies = Counter()
        for _ in range(samples_per_brain):
            chosen_char = chaos.choice(alphabet)
            frequencies[chosen_char] += 1

        plt.bar(frequencies.keys(), frequencies.values())
        plt.xlabel('Alphabet Letter')
        plt.ylabel('Frequency')
        plt.title('Random Choice frequency')
        plt.show()