import warnings

import numpy as np

warnings.filterwarnings("error")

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
        displacement = (body2['position'] - body1['position'])
        distance = np.linalg.norm(displacement.to_numpy())
        if distance == 0:
            return np.zeros(3)  # Avoid division by zero
        force_magnitude = self.G * body1['mass'] * body2['mass'] / distance ** 2
        force_direction = (body2['position'] - body1['position']) / distance
        return force_direction * force_magnitude


class ElectromagneticForce(Force):
    k = 8.9875517873681764e9  # Coulomb's constant in N·m²/C²

    def calculate(self, body1, body2):
        displ = (body2['position'] - body1['position'])
        distance = np.linalg.norm(displ.to_numpy())
        if distance == 0:
            return np.zeros(3)  # Avoid division by zero to prevent infinite forces
        force_magnitude = self.k * body1['charge'] * body2['charge'] / distance ** 2
        force_direction = (body2['position'] - body1['position']) / distance
        return force_direction * force_magnitude


class BoundaryElectromagneticForce(Force):
    """
    Create a force at the boundary to bounce particles towards the center
    """

    def calculate(self, body):
        # Implement logic for boundary interactions
        boundary_charge = 100  # Example strong charge at boundary
        forces = []
        for dim in range(3):  # Assuming 3D space
            if body['position'][dim] < 1 or body['position'][dim] > 99:  # Assuming boundary at 1 and 99 units
                direction = np.zeros(3)
                direction[dim] = -np.sign(body['position'][dim] - 50)  # Push back towards center
                force_magnitude = self.k * body['charge'] * boundary_charge / (1 ** 2)  # Simplified calculation
                forces.append(direction * force_magnitude)
        return sum(forces)


class StrongNuclearForce(Force):
    """
    Strong nuclear force which is extremely strong at short ranges but decreases rapidly beyond 1 femtometer.
    """

    def __init__(self, strength_constant):
        self.s = strength_constant  # This is a constant to control the strength of the force

    def calculate(self, body1, body2):
        displacement = (body2['position'] - body1['position'])
        distance = np.linalg.norm(displacement.to_numpy())
        if distance == 0:
            return np.zeros(3)  # Avoid division by zero and infinite forces at zero distance
        elif distance > 3e-15:
            return np.zeros(3)  # No strong force influence beyond about 3 femtometers
        force_magnitude = self.s * (1 / distance) * np.exp(
            -distance / 1e-15)  # Strong force equation: inversely proportional and exponentially decaying
        force_direction = displacement / distance
        return force_direction * force_magnitude


class HigherStrongerFasterForce(Force):
    """
    This force grows exponentially stronger with increasing distance, but falls off to zero
    as the distance approaches zero, as mediated by a wave function `psi`.
    The force magnitude is capped at +/- the speed of light squared to prevent unbounded forces.
    """
    c = 299792458
    def __init__(self, strength_constant, psi):
        self.s = strength_constant  # Base strength of the force
        self.psi = psi  # Wave function that defines the behavior of the force near zero distance
        self.c_squared = self.c ** 2  # Speed of light squared (in meters per second squared)

    def calculate(self, body1, body2):
        displacement = (body2['position'] - body1['position'])
        distance = np.linalg.norm(displacement.to_numpy())
        if distance == 0:
            return np.zeros(3)  # Avoid division by zero and infinite forces at zero distance

        # Calculate force magnitude using an exponential function moderated by a wave function `psi`
        # The force magnitude is limited by the negative and positive speed of light squared.
        try:
            force_magnitude = self.s * np.exp(distance) * self.psi(distance)
        except RuntimeWarning as re:
            force_magnitude = self.c_squared
        force_direction = displacement / distance if distance != 0 else np.zeros(3)

        return force_direction * force_magnitude


class SpringForce(Force):
    def __init__(self, spring_constant: float = None, rest_length: float = None):
        self.k = spring_constant  # Spring constant
        self.L = rest_length  # Rest length of the spring

    def calculate(self, body1, body2):
        body_position_diference = (body2['position'] - body1['position'])
        distance = np.linalg.norm(body_position_diference.to_numpy())
        force_magnitude = -self.k * (distance - self.L)  # Hooke's Law: F = -growth_rate(x - curve_saturation_point)
        force_direction = body_position_diference / distance if distance != 0 else np.zeros(3)
        return force_direction * force_magnitude


class DampingForce(Force):
    def __init__(self, damping_coefficient):
        self.c = damping_coefficient  # Damping coefficient

    def calculate(self, body):
        # Damping force is proportional to velocity and opposes the direction of motion
        return body['velocity'] * -self.c
