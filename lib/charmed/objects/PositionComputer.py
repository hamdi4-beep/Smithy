"""
Classes for computing postion in NDimensionalSpace

These classes cannot be refactored out into individual files
due to a circular dependency between them.

This circular dependency is intentional, as it allows them
to be added and subtracted from each other.
"""
from lib.fractalizer.simulation.space import NDimensionalCoordinates


class PositionComputer:
    def __init__(self, node, delta_computer, initial_position: NDimensionalCoordinates):
        self.node = node
        self.delta_computer = delta_computer
        self.state = initial_position  # initialize state based on the initial position
        self.last_position = initial_position

    @property
    def position(self):
        delta = self.delta_computer(self.state)
        position = self.last_position - delta  # needs to implement subtraction between NDimensionalCoordinates in order to perform this operation
        self.last_position = position
        self.state = position
        return position

    def __add__(self, other):
        if isinstance(other, DeltaComputer):
            return other + self  # Implement addition logic in DeltaComputer
        elif isinstance(other, PositionComputer):
            # Create new PositionComputer with newly calculated position
            new_position = self.position + other.position  # Needs + operator in NDimensionalCoordinates
            new_position_computer = PositionComputer(self.node, self.delta_computer, new_position)
            return new_position_computer
        else:
            raise TypeError('Unsupported operand type')

    def __sub__(self, other):
        if isinstance(other, DeltaComputer):
            return other - self  # Implement subtraction logic in DeltaComputer
        elif isinstance(other, PositionComputer):
            new_position = self.position - other.position  # Needs - operator in NDimensionalCoordinates
            new_position_computer = PositionComputer(self.node, self.delta_computer, new_position)
            return new_position_computer
        else:
            raise TypeError('Unsupported operand type')

    def __mul__(self, other):
        raise NotImplementedError('Multiplication will be supported later')

    def __truediv__(self, other):
        raise NotImplementedError('Division will be supported later')

    # Implement other mathematical methods as needed


class DeltaComputer:
    def __init__(self):
        self.effects = []

    def add_effect(self, effect):
        self.effects.append(effect)

    def apply_effects(self, node1, node2, positions):
        for effect in self.effects:
            positions = effect(node1, node2, positions)
        return positions
