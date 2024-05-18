import numpy as np
import spacy
from matplotlib import pyplot as plt
from scipy.special import airy

from lib.aery.brainiac.braincell import Braincell
from lib.aery.wave_functions.object import WaveFunction
from lib.aery.wave_functions.utils import combine_wave_functions


class Aerys:
    nlp = spacy.load("en_core_web_md")
    def __init__(self, name="Aerys"):
        # Define the constants
        self.name = name
        self.chaos = np.random.random()
        self.h_bar = 1.0  # Reduced Planck constant
        self.m = 1.0  # Mass of the particle
        self.V0 = 10.0  # Potential energy of the barrier
        self.L = 1.0  # Length of the box
        self.x0 = self.L / 4.0  # Initial position of the particle
        self.sigma = 0.1  # Width of the initial wave packet
        self.k0 = 10.0  # Wave number of the initial wave packet
        self.E = 10.0  # Energy of the particle
        self.brain = Braincell(WaveFunction(airy))

        # Set up the grid
        N = 300  # Number of grid points
        x = np.linspace(0, self.L, N)
        self.base_vector = self.nlp(self.name).vector
        self.dx = x[1] - x[0]
        self.dt = 0.01  # Time step

        # Set up the time evolution
        max_time = 10
        num_steps = int(max_time / self.dt)
        self.psi_values = np.zeros((num_steps, N), dtype=complex)
        self.psi_values[0, :] = self.psi(x)

        # Setup choice surface
        self.psi_banana = self.psi(self.base_vector)
        self.normalized_pdf = self.brain.psi_banana

    def psi(self, x):
        _, Ai, _, _ = airy(x / self.L)
        return Ai * self.chaos

    # Define the potential function
    def V(self, x):
        return self.V0 * (x < self.L / 2)

    # Define the time-dependent part of the Schrödinger equation
    def TDSE(self, psi, t):
        # Define named constants
        h_bar_squared = self.h_bar ** 2
        two_m = 2 * self.m
        dx_squared = self.dx ** 2
        h_bar_E = -1j * self.E * t / self.h_bar

        # Calculate the time-dependent part of the Schrödinger equation
        psi_left = psi(self.base_vector)[:-2]
        psi_middle = psi(self.base_vector)[1:-1]
        psi_right = psi(self.base_vector)[2:]

        kinetic_energy = - h_bar_squared / (two_m * dx_squared) * (psi_right - 2 * psi_middle + psi_left)
        time_evolution = np.exp(h_bar_E) * self.V(self.base_vector)[1:-1] * self.psi(self.base_vector)[
                                                                            1:-1] / self.h_bar

        return kinetic_energy + time_evolution

    def propagate(self, time):
        # Ensure time does not exceed the size of psi_values array
        time = time % self.psi_values.shape[0]
        # Evolve the wavefunction in time
        t = time * self.dt
        TDSE_value = self.TDSE(self.psi, t)
        # print(TDSE_value)
        # Calculate new wave function values
        psi_base_values = self.psi(self.base_vector)[1:-1]
        new_psi_values = psi_base_values + TDSE_value * self.dt

        # Update wave function values in our array for the given time
        self.psi_values[time, 1:-1] = new_psi_values


class AeryFactory:
    """
    A factory that vends out wave functions
    powered by Aerys's Braincell
    """

    def __init__(self, number=10, personality="random", **kwargs):
        self.number = number
        self.brain = Aerys()
        for i in range(1000):
            self.brain.propagate(i)

        number_of_functions = self.brain.brain.choice(list(range(2, 5)))
        functions = [np.sin, np.cos]  # , np.tan, np.sinh, np.cosh, np.tanh]
        chosen_functions = []
        for i in range(number_of_functions):
            chosen_functions.append(self.brain.brain.choice(functions))

        self.wave_functions = [WaveFunction(func) for func in chosen_functions]

        wave_functions = kwargs.get('wave_functions')
        if wave_functions:
            self.wave_functions = wave_functions

        self.operator = kwargs.get('operator')

    def __getitem__(self, index):
        """
        Enables iteration
        """
        # player_name = self.player_names[index]
        if index >= self.number:  # stop vending out results after 10 calls
            raise StopIteration

        new_wave_function = combine_wave_functions(self.wave_functions, math_operator=self.operator)
        return new_wave_function

aerys = Aerys()


if __name__ == "__main__":
    wave_functions = []
    # load the spacy corpus

    for psi in AeryFactory():
        # Define the x_coordinate range of the wave function
        x = np.linspace(-10, 10, 1000)

        # Plot the wave function
        plt.plot(x, psi(x))
        plt.xlabel('x_coordinate')
        plt.ylabel('psi(x_coordinate)')
        plt.title('Complex Wave Function')
        plt.show()

        wave_functions.append(psi)
