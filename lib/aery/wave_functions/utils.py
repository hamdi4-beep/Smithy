import operator
from functools import reduce

import numpy as np


def combine_wave_functions(wave_functions, math_operator=None):
    """
    Return an anonymous function that is the combination of
    the wave functions passed in

    If math_operator is specified, use that math operator
    to combine the functions

    Otherwise, choose a random operator
    """

    def psi_func(x):

        values = [wave_function(x) for wave_function in wave_functions]
        if math_operator:
            # Apply math_operator to values
            psi = reduce(math_operator, values)
        elif np.random.random() < .5:
            # Multiply the values
            psi = reduce(operator.mul, values)
        else:
            # Sum the values
            psi = reduce(operator.add, values)
        return psi

    return lambda x: psi_func(x)
