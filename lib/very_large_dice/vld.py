"""
Very Large Dice
"""
from lib.tools.standard import *

relative_project_temp_path()


class PossessedDice:
    def __init__(self, brain, big_number):
        self.sides = 2 ** np.ceil(np.log2(big_number))
        self.brain = brain

    def roll(self):
        return self.brain.randint(1, int(self.sides))
