from lib.fractalizer.simulation.space import NDimensionalCoordinates
from lib.tools.standard import *


class Force:
    def __init__(self, weight=0.5):
        self.weight = weight

    def call(self, node1, node2, positions):
        raise NotImplementedError

    def __call__(self, node1, node2, positions):
        return self.call(node1, node2, positions)


class Chaos(Force):
    def call(self, node1, node2, positions):
        # Modify the positions of both objects
        stringified_postitions = str(positions)
        chaos_helper.read_text(stringified_postitions)
        new_pos = NDimensionalCoordinates(
            *[chaos_helper.wave_function((positions[node1] - positions[node2]).position[:]) for x in range(6)])
        positions[node2] = new_pos
        return positions
