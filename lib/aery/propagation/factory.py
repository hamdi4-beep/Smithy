import uuid

import numpy as np
from matplotlib import pyplot as plt
from scipy.special import airy

from lib.aery.brainiac.braincell import Braincell
from lib.aery.propagation.propagation import WavePropagation
from lib.aery.wave_functions.factory import WaveFunctionFactory
from lib.aery.wave_functions.object import WaveFunction
from lib.tools.cli import dprint


class PropagationFactory:
    """
    A factory that vends out WavePropagation objects
    from which wave_functions are derived.
    Powered by Aery's Braincell
    """

    def __init__(self, number=10, **kwargs):
        self.number = number
        self.brain = Braincell(WaveFunction(airy))  # Assuming Braincell and WaveFunction are correctly implemented
        self.operator = kwargs.get('operator', 'add')  # Default operator is 'add'
        self.wave_function_factory = WaveFunctionFactory()

    def __getitem__(self, index):
        """
        Enables iteration and vending of WavePropagation objects.
        """
        if index >= self.number:
            raise StopIteration

        wave_function = self.wave_function_factory[index]
        if wave_function is None:
            raise ValueError("Failed to retrieve a valid wave function from the factory.")

        dprint(f"Wave Function: {wave_function}")  # Debugging output
        return WavePropagation(
            wave_function=wave_function,
            name=str(uuid.uuid4())
        )

    def __iter__(self):
        """
        Makes this factory iterable, allowing for looping over wave propagations directly.
        """
        return (self[i] for i in range(self.number))


if __name__ == "__main__":
    wave_propagation_factory = PropagationFactory()

    for propagation in wave_propagation_factory:
        # Define the x_coordinate range of the wave function
        x = np.linspace(-10, 10, 1000)
        psi = propagation.wave_function

        # Plot the wave function
        plt.plot(x, psi(x))
        plt.xlabel('x_coordinate')
        plt.ylabel('psi(x_coordinate)')
        plt.title('Complex Wave Function')
        plt.show()
