import operator

import numpy as np
from scipy.special import airy

from lib.aery.wave_functions.utils import combine_wave_functions
from lib.tools.uncategorized import is_iterable


class WaveFunction:

    def __init__(self, func=None, **kwargs):
        self.A = self.chaos_number
        self.k1 = self.chaos_number * np.pi / self.chaos_number
        self.k2 = self.chaos_number * np.pi / self.chaos_number
        self.k3 = self.chaos_number * np.pi / self.chaos_number
        self.phi1 = np.pi / self.chaos_number
        self.phi2 = np.pi / self.chaos_number
        self.phi3 = np.pi / self.chaos_number
        self.w1 = self.chaos_number
        self.w2 = self.chaos_number
        self.w3 = self.chaos_number
        self.mapping = {
            np.sin: self.func1,
            np.cos: self.func1,
            np.cosh: self.func2,
            np.sinh: self.func2,
            np.tan: self.func1,
            np.tanh: self.func2,
            airy: self.airy,

        }
        self.func = self.mapping.get(func)
        if func:
            self.wave_function = func
        elif kwargs.get('wave_functions'):
            self.func = combine_wave_functions(wave_functions=kwargs['wave_functions'], math_operator=operator.add)
            self.mapping[func] = self.func
        else:
            raise ValueError('No wave_functions specified')

    def func1(self, x):
        if is_iterable(x):
            x = np.array([int(x) for x in x])
        return self.A * self.wave_function(self.k * x + self.phi)

    def func2(self, x):
        if is_iterable(x):
            x = np.array([int(x) for x in x])
        return self.A * self.wave_function(self.w * x)

    def airy(self, x, L=1.0):
        _, Ai, _, _ = airy(x / L)
        return Ai

    def __repr__(self):
        return f'{self.__class__.__name__}.{self.wave_function.__name__}'

    def __call__(self, x=0, *args, **kwargs):
        return self.A * self.func(*args, x=x, **kwargs)

    @property
    def k(self):
        return np.random.choice([self.k1, self.k2, self.k3])

    @property
    def w(self):
        return np.random.choice([self.w1, self.w2, self.w3])

    @property
    def phi(self):
        return np.random.choice([self.phi1, self.phi2, self.phi3])

    @property
    def chaos_number(self, max_number=10):
        return np.random.randint(1, max_number)


class StableWaveFunction:
    def __init__(self, func=None, **kwargs):
        # Set possible values
        self.A = self.chaos_number
        self.k1 = self.chaos_number * np.pi / self.chaos_number
        self.k2 = self.chaos_number * np.pi / self.chaos_number
        self.k3 = self.chaos_number * np.pi / self.chaos_number
        self.phi1 = np.pi / self.chaos_number
        self.phi2 = np.pi / self.chaos_number
        self.phi3 = np.pi / self.chaos_number
        self.w1 = self.chaos_number
        self.w2 = self.chaos_number
        self.w3 = self.chaos_number
        # Choose specific values
        self.k = np.random.choice([self.k1, self.k2, self.k3])
        self.w = np.random.choice([self.w1, self.w2, self.w3])
        self.phi = np.random.choice([self.phi1, self.phi2, self.phi3])

        # Map functions
        self.mapping = mapping = {
            np.sin: self.func1,
            np.cos: self.func1,
            np.cosh: self.func2,
            np.sinh: self.func2,
            np.tan: self.func1,
            np.tanh: self.func2,

        }
        self.func = self.mapping.get(func)
        if func:
            self.wave_function = func

        if not self.func:
            self.func = combine_wave_functions(wave_functions=kwargs['wave_functions'], math_operator=operator.add)
            self.mapping[func] = self.func

    def func1(self, x):
        return self.A * self.wave_function(self.k * x + self.phi)

    def func2(self, x):
        return self.A * self.wave_function(self.w * x)

    def __repr__(self):
        return f'{self.__class__.__name__}.{self.wave_function.__name__}'

    def __call__(self, x=0, *args, **kwargs):
        return self.A * self.func(*args, x=x, **kwargs)

    @property
    def chaos_number(self, max_number=10):
        return np.random.randint(1, max_number)
