import numpy as np


class DNA:

    def __init__(self, psi_function, size=300):
        self.psi_function = psi_function
        x = np.arange(size)
        print(x)
        self.psi_values = self.psi_function(x)
        self.psi_banana = self.normalize(self.PDF(self.psi_values))

    def PDF(self, psi_value):
        return np.abs(psi_value) ** 2

    def normalize(self, probability_density):
        return probability_density / np.sum(probability_density)

    def so_random(self):
        print(self.psi_banana.shape)
        return np.random.choice(np.linspace(0, 1, len(self.psi_banana)), p=self.psi_banana)

    def choice(self, choices):
        return choices[int(np.floor(len(choices) * self.so_random()))]

    def combine(self, partner, fetus_size=10):
        fetus = [self.psi_function(x) + partner.psi_function(x) for x in range(fetus_size)]
