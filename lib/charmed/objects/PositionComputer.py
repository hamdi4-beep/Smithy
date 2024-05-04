"""
Classes for computing postion in NDimensionalSpace

These classes cannot be refactored out into individual files
due to a circular dependency between them.

This circular dependency is intentional, as it allows them
to be added and subtracted from each other.
"""
from lib.fractalizer.simulation.space import NDimensionalCoordinates
from lib.tools.standard import *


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

    def add_effects(self, *effects):
        for effect in effects:
            self.effects.append(effect)

    def __call__(self, state):
        if not self.effects:
            # print('No effects to apply')
            return state
        num_samples = chaos_helper.randint(0, len(self.effects))
        for effect in chaos_helper.samples(self.effects, num_samples=num_samples):
            state = effect(state)

        return state

    def to_position(self, coordinate_or_position):
        if isinstance(coordinate_or_position, NDimensionalCoordinates):
            return PositionComputer(coordinate_or_position, self)
        elif isinstance(coordinate_or_position, PositionComputer):
            return self + coordinate_or_position
        else:
            raise TypeError('Unsupported operand type')

    def __add__(self, other):
        if isinstance(other, DeltaComputer):
            new_delta = DeltaComputer()
            new_delta.effects = self.effects + other.effects  # Merge effects of both deltas
            # We may also need some logic to avoid duplicates or limit the size of the effect list
            return new_delta
        elif isinstance(other, PositionComputer):
            new_position = PositionComputer(other.node,
                                            self)  # Create new position computer with additional delta effects
            return new_position
        else:
            raise TypeError('Unsupported operand type')

    def __sub__(self, other):
        # Similar to the __add__ method, it subtracts the effect list.
        if isinstance(other, DeltaComputer):
            new_delta = DeltaComputer()
            new_delta.effects = list(
                set(self.effects) - set(other.effects))  # Subtract the effects of the other DeltaComputer from self
            return new_delta
        else:
            raise TypeError('Unsupported operand type')

    def __mul__(self, other):
        raise NotImplementedError('Multiplication will be supported later')

    def __truediv__(self, other):
        raise NotImplementedError('Division will be supported later')

    # Implement other mathematical methods as needed
