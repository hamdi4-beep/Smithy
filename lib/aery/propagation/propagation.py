"""
As of 4-27-24, I (Jordyn) don't know what this code is for.

I understand what it does, but not what it's needed for
"""
import numpy as np
import spacy
from scipy.special import airy

from lib.aery.brainiac.braincell import Braincell
from lib.aery.wave_functions.object import WaveFunction


class WavePropagation:
    """
    Class for Choatic behaviour, based on Aerys
    """

    def __init__(self, name="Aerys",
                 chaos=np.random.random(),
                 h_bar=1.0,
                 m=1.0,
                 V0=10.0,
                 L=1.0,
                 x0=1.0 / 4,
                 sigma=0.1,
                 k0=10.0,
                 E=10.0,
                 wave_function=airy
                 ):
        """
        Initialize with default parameters, adjust the parameters as needed
        """
        if wave_function is None:
            raise ValueError("WaveFunction cannot be None")
        # Define the constants
        self.name = name
        self.chaos = chaos
        self.h_bar = h_bar  # Reduced Planck constant
        self.m = m  # Mass of the particle
        self.V0 = V0  # Potential energy of the barrier
        self.L = L  # Length of the box
        self.x0 = self.L * x0  # Initial position of the particle
        self.sigma = sigma  # Width of the initial wave packet
        self.k0 = k0  # Wave number of the initial wave packet
        self.E = E  # Energy of the particle
        self.wave_function = wave_function
        self.brain = Braincell(WaveFunction(wave_function))

        # Set up the grid
        N = 300  # Number of grid points
        x = np.linspace(0, self.L, N)
        self.base_vector = spacy.load("en_core_web_sm")(self.name).vector  # Load English model and vectorize the name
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
        _, Ai, _, _ = self.wave_function(x / self.L)
        return Ai * self.chaos

    def V(self, x):
        """
        Define the potential function
        """
        return self.V0 * (x < self.L / 2)

    def TDSE(self, psi, t):
        """
        Define the time-dependent part of the Schrödinger equation
        """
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
        time_evolution = np.exp(h_bar_E) * self.V(self.base_vector)[1:-1] * \
                         self.psi(self.base_vector)[1:-1] / self.h_bar

        return kinetic_energy + time_evolution

    def propagate(self, time):
        """
        Evolve the wavefunction in time
        """
        # Evolve the wave function in time
        t = time * self.dt
        tdse_value = self.TDSE(self.psi, t)
        self.psi_values[time, 1:-1] = self.psi(self.base_vector)[1:-1] + tdse_value * self.dt
