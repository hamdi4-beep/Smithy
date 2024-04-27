import numpy as np

from lib.aery.wave_functions.object import WaveFunction
from lib.aery.wave_functions.utils import combine_wave_functions


class WaveFunctionFactory:
    """
    A factory that vends out wave functions
    powered by Aerys's Brain
    """

    def __init__(self, number=10, personality="random", **kwargs):
        self.number = number
        self.dna = DNA(WaveFunction(airy))
        self.operator = kwargs.get('operator')

    def __getitem__(self, index):
        """
        Enables iteration
        """
        # player_name = self.player_names[index]
        if index >= self.number:  # stop vending out results after 10 calls
            raise StopIteration

        wave_functions = self.get_wave_functions()
        new_psi_function = combine_wave_functions(wave_functions, math_operator=self.operator)
        return new_psi_function

    def get_wave_functions(self):
        number_of_functions = self.dna.choice(list(range(2, 5)))
        functions = [np.sin, np.cos]  # , np.tan, np.sinh, np.cosh, np.tanh]
        chosen_functions = []
        for i in range(number_of_functions):
            chosen_functions.append(self.dna.choice(functions))

        wave_functions = [WaveFunction(func) for func in chosen_functions]
        return wave_functions
