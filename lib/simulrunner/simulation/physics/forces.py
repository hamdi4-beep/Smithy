import numpy as np


# Base class for forces
class Force:
    def calculate(self, body1, body2):
        """
        Calculate the force vector exerted by body2 on body1.
        This method should be overridden by specific force implementations.
        """
        raise NotImplementedError("This method should be overridden by subclasses")


# Example subclass for gravitational force
class GravitationalForce(Force):
    G = 6.67430e-11  # Gravitational constant

    def calculate(self, body1, body2):
        body_position_diference = (body2['position'] - body1['position'])
        distance = np.linalg.norm(body_position_diference.to_numpy())
        if distance == 0:
            return np.zeros(3)  # Avoid division by zero
        force_magnitude = self.G * body1['mass'] * body2['mass'] / distance ** 2
        force_direction = (body2['position'] - body1['position']) / distance
        return force_direction * force_magnitude


class ElectromagneticForce(Force):
    k = 8.9875517873681764e9  # Coulomb's constant in N·m²/C²

    def calculate(self, body1, body2):
        body_position_diference = (body2['position'] - body1['position'])
        distance = np.linalg.norm(body_position_diference.to_numpy())
        if distance == 0:
            return np.zeros(3)  # Avoid division by zero to prevent infinite forces
        force_magnitude = self.k * body1['charge'] * body2['charge'] / distance ** 2
        force_direction = (body2['position'] - body1['position']) / distance
        return force_direction * force_magnitude


class SpringForce(Force):
    def __init__(self, spring_constant: float = None, rest_length: float = None):
        self.k = spring_constant  # Spring constant
        self.L = rest_length  # Rest length of the spring

    def calculate(self, body1, body2):
        body_position_diference = (body2['position'] - body1['position'])
        distance = np.linalg.norm(body_position_diference.to_numpy())
        force_magnitude = -self.k * (distance - self.L)  # Hooke's Law: F = -k(x - L)
        force_direction = body_position_diference / distance if distance != 0 else np.zeros(3)
        return force_direction * force_magnitude


class DampingForce(Force):
    def __init__(self, damping_coefficient):
        self.c = damping_coefficient  # Damping coefficient

    def calculate(self, body):
        # Damping force is proportional to velocity and opposes the direction of motion
        return body['velocity'] * -self.c
