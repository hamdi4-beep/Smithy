import numpy as np
import spacy
from matplotlib import pyplot as plt
from scipy.special import airy

from lib.aery.brainiac.braincell import Braincell
from lib.aery.wave_functions.object import WaveFunction
from lib.aery.wave_functions.utils import combine_wave_functions
from lib.kaizen.decorators.kaizenify import kaizenify


class WaveFunctionFactory:
    """
    A factory that vends out wave functions
    powered by Aerys's Braincell
    """

    @kaizenify
    def __init__(self, number=100, max_complexity=10, **kwargs):
        self.number = number
        self.brain = Braincell(WaveFunction(airy))
        self.operator = kwargs.get('operator')

    def __getitem__(self, index):
        """
        Enables iteration
        """
        # player_name = self.player_names[index]
        if index >= self.number:  # stop vending out results after 10 calls
            raise StopIteration

        wave_functions = self.get_wave_functions()
        new_wave_function = combine_wave_functions(wave_functions, math_operator=self.operator)
        return new_wave_function

    def get_wave_functions(self):
        number_of_functions = self.brain.choice(list(range(2, 10)))
        functions = [np.sin, np.cos]  # , np.tan, np.sinh, np.cosh, np.tanh]
        chosen_functions = []
        for i in range(number_of_functions):
            chosen_functions.append(self.brain.choice(functions))

        wave_functions = [WaveFunction(func) for func in chosen_functions]
        return wave_functions


if __name__ == "__main__":
    wave_functions = []

    # load the spacy corpus
    nlp = spacy.load("en_core_web_md")

    wave_function_factory = WaveFunctionFactory()

    for psi in wave_function_factory:
        # Define the x_coordinate range of the wave function
        x = np.linspace(-10, 10, 1000)

        # Plot the wave function
        plt.plot(x, psi(x))
        plt.xlabel('x_coordinate')
        plt.ylabel('psi(x_coordinate)')
        plt.title('Complex Wave Function')
        plt.show()

        wave_functions.append(psi)
