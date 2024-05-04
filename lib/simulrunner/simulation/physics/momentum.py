import numpy as np

from lib.simulrunner.simulation.physics.position import NDimensionalCoordinates


class Momentum:
    def __init__(self, mass, velocity, c=299792458):
        """
        Initialize the Momentum object with mass and velocity.
        
        Parameters:
        mass : float
            Mass of the object (in kilograms).
        velocity : list or np.array
            Velocity of the object (in meters per second) as a list or an array.
        c : float
            Speed of light in vacuum (in meters per second).
        """
        self.mass = mass
        self.velocity = NDimensionalCoordinates(velocity)
        self.c = c  # Speed of light

    def __repr__(self):
        return f"Momentum(mass={self.mass}, velocity={self.velocity})"

    @property
    def gamma(self):
        """
        Calculate the Lorentz factor gamma.
        """
        v = np.linalg.norm(self.velocity.coordinates)
        return 1 / np.sqrt(1 - (v / self.c) ** 2)

    @property
    def relativistic_momentum_vector(self):
        """
        Calculate the relativistic momentum vector.
        """
        return self.mass * self.velocity.coordinates * self.gamma

    def update_velocity(self, force, dt):
        """
        Update velocity based on the applied force and time interval, considering relativistic effects.
        
        Parameters:
        force : np.array
            Force vector applied to the object.
        dt : float
            Time interval over which the force is applied.
        """
        # Calculate relativistic acceleration
        force_magnitude = np.linalg.norm(force)
        acceleration = force_magnitude / (self.mass * self.gamma)
        force_direction = force / force_magnitude if force_magnitude != 0 else np.zeros_like(force)
        delta_v = acceleration * dt * force_direction

        # Update velocity vector considering relativistic velocity addition
        v = self.velocity.coordinates
        u = delta_v
        c2 = self.c ** 2
        w = (v + u + np.cross(np.cross(v, u, axis=0), v, axis=0) / c2) / (1 + np.dot(v, u) / c2)

        # Check if speed exceeds light speed, adjust if necessary
        if np.linalg.norm(w) >= self.c:
            w = w / np.linalg.norm(w) * (self.c - 1e-10)  # Limit to slightly below c

        self.velocity = NDimensionalCoordinates(w)
