import numpy as np

from lib.aery.wave_functions import combine_wave_functions


class Brain:

    def __init__(self, psi_function, size=300):
        self.psi_function = psi_function
        x = np.arange(size)
        self.psi_values = self.psi_function(x)
        self.psi_banana = self.normalize(self.PDF(self.psi_values))

    def evaluate(self, x):
        self.psi_banana = self.normalize(self.PDF(self.psi_function(x)))

    def PDF(self, psi_value):
        return np.abs(psi_value) ** 2

    def normalize(self, probability_density):
        return probability_density / np.sum(probability_density)

    def so_random(self):
        return np.random.choice(np.linspace(0, 1, len(self.psi_banana)), p=self.psi_banana)

    def choice(self, choices):
        index = int(np.floor(len(choices) * self.so_random())) - 1
        return choices[index]

    def randint(self, start, end):
        return self.choice(list(range(start, end)))

    def combine(self, partner, fetus_size=10):
        wave_function = combine_wave_functions((self.psi_function, partner.psi_function))
        return DNA(wave_function)
